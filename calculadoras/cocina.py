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
    {
        "slug": "arroz-agua-proporcion",
        "titulo": "Calculadora de agua para el arroz",
        "titulo_seo": "Cuánta agua o caldo lleva el arroz según el tipo: blanco, basmati, integral, paella",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta agua o caldo necesita el arroz según el tipo (largo, basmati, jazmín, integral, bomba, meloso o caldoso) y cuánto tarda en hacerse.",
        "palabras": ["cuanta agua lleva el arroz", "proporcion agua arroz", "agua para arroz basmati", "caldo para paella", "arroz integral agua", "medida arroz agua"],
        "intro": "Elige el tipo de arroz y pon cuánto vas a cocinar, en gramos o en vasos. Te decimos cuánta agua o caldo poner y el tiempo aproximado.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de arroz y plato", "tipo": "opciones", "valor": "largo",
             "opciones": [("largo", "Blanco de grano largo, en cazuela"), ("basmati", "Basmati"), ("jazmin", "Jazmín"), ("integral", "Integral"),
                          ("paella", "Redondo en paella (seco)"), ("bomba", "Bomba en paella (seco)"), ("risotto", "Risotto (arborio o carnaroli)"),
                          ("meloso", "Meloso"), ("caldoso", "Caldoso")]},
            {"id": "uni", "etiqueta": "Cómo mides el arroz", "tipo": "opciones", "valor": "g", "opciones": [("g", "En gramos"), ("vaso", "En vasos o tazas")]},
            {"id": "c", "etiqueta": "Gramos de arroz", "valor": 300, "paso": "any", "min": 0,
             "segun": {"uni": {"g": "Gramos de arroz", "vaso": "Vasos o tazas de arroz"}}},
            {"id": "vaso", "etiqueta": "Capacidad del vaso", "valor": 250, "paso": "any", "min": 0, "unidad": "ml"},
        ],
        "calculo": r"""
var T = {largo: [2, "18 minutos y 5 de reposo"], basmati: [1.5, "12 minutos y 10 de reposo, tapado"], jazmin: [1.25, "12 minutos y 10 de reposo, tapado"],
  integral: [2.5, "35 a 40 minutos"], paella: [2.5, "17 a 18 minutos y 5 de reposo"], bomba: [3, "18 a 20 minutos y 5 de reposo"],
  risotto: [3, "16 a 18 minutos, añadiendo el caldo poco a poco"], meloso: [3.5, "16 a 18 minutos"], caldoso: [4, "16 a 18 minutos"]};
var t = T[v.tipo];
if (!(v.c > 0) || !(v.vaso > 0)) return "Pon la cantidad de arroz y la capacidad del vaso.";
var ml = v.uni === "g" ? v.c / 0.85 : v.c * v.vaso;
var g = ml * 0.85, agua = ml * t[0];
return [["Agua o caldo (ml)", Math.round(agua), "int"],
        ["Agua o caldo (vasos)", agua / v.vaso, "num"],
        ["Proporción en volumen", "1 de arroz por " + String(t[0]).replace(".", ",") + " de líquido", "texto"],
        ["Arroz (gramos aproximados)", Math.round(g), "int"],
        ["Raciones de plato principal (unos 80 g)", g / 80, "num"],
        ["Tiempo de cocción", t[1], "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La proporción tradicional se mide en volumen: un vaso de arroz por tantos vasos de líquido. Si pones el arroz en gramos, lo pasamos a volumen con una densidad aproximada de 0,85 g/ml (un vaso de 250 ml lleva unos 210 g de arroz).</p>
<code class="formula">líquido = volumen de arroz · proporción del tipo de arroz</code>
<h2>Proporciones que usamos</h2>
<ul>
<li>Grano largo en cazuela: 1 por 2.</li>
<li>Basmati: 1 por 1,5. Jazmín: 1 por 1,25 (son arroces que absorben poco y se pasan enseguida).</li>
<li>Integral: 1 por 2,5, porque la cáscara tarda más en ablandarse.</li>
<li>Paella con arroz redondo: 1 por 2,5; con bomba, 1 por 3, porque absorbe más caldo sin abrirse.</li>
<li>Risotto: 1 por 3. Meloso: 1 por 3,5. Caldoso: 1 por 4.</li>
</ul>
<h2>Ejemplo</h2>
<p>300 g de arroz largo son unos 350 ml de arroz, así que necesitas unos <strong>700 ml de agua</strong>. Da para unas 3 o 4 raciones.</p>
<p>Son orientaciones: el fuego, el tamaño de la olla y la marca del arroz cambian un poco el resultado. En una paella ancha se evapora más que en una cazuela tapada; ten un poco de caldo caliente a mano.</p>
""",
        "faq": [
            ("¿Hay que lavar el arroz?", "El basmati y el jazmín quedan más sueltos si se lavan hasta que el agua salga casi clara. El de paella o risotto no se lava, porque el almidón ayuda a ligar el caldo."),
            ("¿El caldo de la paella se pone todo de golpe?", "Sí, en la paella se añade todo el caldo hirviendo antes del arroz y no se remueve. En el risotto, en cambio, se añade poco a poco y se remueve."),
            ("¿Y si uso olla arrocera?", "Las arroceras suelen necesitar algo menos de agua, porque casi no se evapora. Sigue la marca del recipiente o resta un 10-15 %."),
        ],
        "relacionadas": ["cantidad-pasta-arroz-por-persona", "gramos-tazas-cocina", "escalar-receta"],
    },
    {
        "slug": "gelatina-hojas-polvo",
        "titulo": "Calculadora de gelatina: hojas, polvo y agar-agar",
        "titulo_seo": "Cuántas hojas de gelatina por litro y cómo pasarlas a gelatina en polvo o agar-agar",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántas hojas de gelatina, gramos de gelatina en polvo o de agar-agar necesitas para un líquido según la textura, o convierte entre ellas.",
        "palabras": ["hojas de gelatina por litro", "gelatina en polvo equivalencia hojas", "agar agar equivalencia gelatina", "cuantas hojas de gelatina", "sustituir gelatina por agar agar", "gramos gelatina neutra"],
        "intro": "Elige si quieres saber cuánta gelatina poner a un líquido o convertir unas hojas que pide la receta a gelatina en polvo o agar-agar.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "dosis", "opciones": [("dosis", "Cuánta gelatina poner a un líquido"), ("hojas", "Convertir hojas de gelatina")]},
            {"id": "l", "etiqueta": "Líquido de la receta", "valor": 0.5, "paso": "any", "min": 0, "unidad": "litros",
             "segun": {"modo": {"dosis": "Líquido de la receta", "hojas": None}}},
            {"id": "tex", "etiqueta": "Textura", "tipo": "opciones", "valor": "18",
             "opciones": [("12", "Suave, sin desmoldar (panna cotta, mousse)"), ("18", "Firme, para desmoldar"), ("30", "Muy firme, para cortar en dados o gominolas")],
             "segun": {"modo": {"dosis": "Textura", "hojas": None}}},
            {"id": "n", "etiqueta": "Hojas de gelatina que pide la receta", "valor": 6, "paso": "any", "min": 0,
             "segun": {"modo": {"dosis": None, "hojas": "Hojas de gelatina que pide la receta"}}},
            {"id": "ph", "etiqueta": "Peso de cada hoja", "valor": 2, "paso": "any", "min": 0, "unidad": "g", "ayuda": "Las más comunes en España pesan 2 g; míralo en el envase."},
        ],
        "calculo": r"""
if (!(v.ph > 0)) return "Pon el peso de cada hoja.";
var g;
if (v.modo === "dosis") { if (!(v.l > 0)) return "Pon los litros de líquido."; g = v.l * Number(v.tex); }
else { if (!(v.n > 0)) return "Pon el número de hojas."; g = v.n * v.ph; }
var res = [["Hojas de gelatina", g / v.ph, "num"],
           ["Gelatina en polvo neutra (g)", g, "num"],
           ["Agar-agar en polvo (g)", g / 8, "num"],
           ["Cucharaditas rasas de agar-agar (unos 2 g cada una)", g / 8 / 2, "num"]];
if (v.modo === "hojas") res.push(["Líquido que cuaja firme con esa gelatina (litros)", g / 18, "num"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La gelatina en hojas y la gelatina en polvo neutra cuajan más o menos lo mismo a igualdad de peso, así que basta con saber cuánto pesa cada hoja. El agar-agar es mucho más potente: como orientación, 1 g de agar-agar cuaja lo mismo que unos 8 g de gelatina.</p>
<code class="formula">gelatina (g) = litros · dosis por litro &nbsp;&nbsp; hojas = gelatina / peso de la hoja &nbsp;&nbsp; agar-agar = gelatina / 8</code>
<h2>Dosis por litro que usamos</h2>
<ul>
<li>Suave: 12 g por litro (6 hojas de 2 g).</li>
<li>Firme para desmoldar: 18 g por litro (9 hojas).</li>
<li>Muy firme: 30 g por litro (15 hojas).</li>
</ul>
<h2>Ejemplo</h2>
<p>Para medio litro de nata que quieres desmoldar: 9 g de gelatina, es decir, <strong>4,5 hojas de 2 g</strong>, o algo más de 1 g de agar-agar.</p>
<h2>Cómo se usa cada una</h2>
<p>Las hojas se hidratan 5-10 minutos en agua fría, se escurren y se disuelven en el líquido caliente sin que llegue a hervir. El agar-agar, en cambio, tiene que hervir 1 o 2 minutos para activarse y cuaja al enfriarse, incluso a temperatura ambiente. Su textura es más quebradiza que la de la gelatina.</p>
""",
        "faq": [
            ("¿Por qué no me cuaja la gelatina con piña o kiwi?", "La piña, el kiwi, la papaya y el mango frescos tienen enzimas que deshacen la gelatina. Usa la fruta cocida o en almíbar, o agar-agar, que no se ve afectado."),
            ("¿El agar-agar es vegano?", "Sí, sale de algas. La gelatina normal se hace con colágeno de origen animal."),
            ("¿Un sobre de gelatina en polvo cuántas hojas son?", "Depende del peso del sobre: divide los gramos del sobre entre el peso de cada hoja. Un sobre de 10 g equivale a unas 5 hojas de 2 g."),
        ],
        "relacionadas": ["escalar-receta", "azucar-almibar", "gramos-tazas-cocina"],
    },
    {
        "slug": "cantidad-paella-personas",
        "titulo": "Calculadora de paella por personas",
        "titulo_seo": "Cantidades de paella para X personas: arroz, caldo, ingredientes y tamaño de la paellera",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto arroz, caldo e ingredientes necesitas para una paella valenciana o de marisco según las personas, y qué tamaño de paellera usar.",
        "palabras": ["paella para 10 personas cantidades", "cuanto arroz paella por persona", "tamaño paellera personas", "ingredientes paella valenciana", "paella de marisco cantidades", "caldo para paella"],
        "intro": "Pon cuántas personas comen, el tipo de paella y el arroz que vas a usar. Te damos la lista de la compra y la paellera que necesitas.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
            {"id": "tipo", "etiqueta": "Tipo de paella", "tipo": "opciones", "valor": "val", "opciones": [("val", "Valenciana (pollo y conejo)"), ("mar", "De marisco")]},
            {"id": "arroz", "etiqueta": "Arroz", "tipo": "opciones", "valor": "2.9", "opciones": [("2.9", "Redondo normal"), ("3.5", "Bomba")]},
            {"id": "gp", "etiqueta": "Arroz por persona", "valor": 100, "paso": "any", "min": 0, "unidad": "g", "ayuda": "100 g si es el plato principal; 70-80 g si hay entrantes."},
        ],
        "calculo": r"""
if (!(v.p > 0) || !(v.gp > 0)) return "Pon las personas y el arroz por persona.";
var p = v.p, a = p * v.gp, caldo = a * Number(v.arroz) / 1000;
var P = [[30, 2], [34, 3], [38, 4], [42, 5], [46, 6], [50, 8], [55, 10], [60, 12], [65, 15], [70, 18], [80, 25], [90, 32], [100, 40]];
var d = "más de 100 cm (o dos paellas)";
for (var i = 0; i < P.length; i++) if (P[i][1] >= p) { d = P[i][0] + " cm"; break; }
var r = [["Arroz (g)", Math.round(a), "int"], ["Caldo o agua (litros)", caldo, "num"], ["Paellera recomendada (diámetro)", d, "texto"]];
if (v.tipo === "val") r.push(["Pollo (g)", Math.round(p * 150), "int"], ["Conejo (g)", Math.round(p * 100), "int"],
  ["Judía verde plana (g)", Math.round(p * 50), "int"], ["Garrofó (g)", Math.round(p * 30), "int"]);
else r.push(["Gambas o langostinos (g)", Math.round(p * 100), "int"], ["Sepia o calamar (g)", Math.round(p * 75), "int"],
  ["Mejillones (g)", Math.round(p * 100), "int"], ["Almejas (g)", Math.round(p * 50), "int"]);
r.push(["Tomate rallado (g)", Math.round(p * 25), "int"], ["Aceite de oliva (ml)", Math.round(p * 20), "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Partimos de los gramos de arroz por persona. El caldo depende del arroz: unos 2,9 ml por gramo con arroz redondo normal y unos 3,5 ml con bomba, que absorbe más. Equivale a la proporción clásica de 1 vaso de arroz por 2,5 o 3 vasos de caldo.</p>
<code class="formula">arroz = personas · gramos por persona &nbsp;&nbsp; caldo = arroz · ml por gramo</code>
<h2>Ingredientes por persona que usamos</h2>
<ul>
<li>Valenciana: 150 g de pollo, 100 g de conejo, 50 g de judía verde plana, 30 g de garrofó, 25 g de tomate y 20 ml de aceite, más sal, pimentón y azafrán.</li>
<li>Marisco: 100 g de gambas, 75 g de sepia o calamar, 100 g de mejillones y 50 g de almejas, con caldo de pescado.</li>
</ul>
<h2>El tamaño de la paellera</h2>
<p>La gracia de la paella es que el arroz quede en una capa fina. Por eso la paellera crece con las personas: unos 38 cm para 4, 46 cm para 6, 55 cm para 10 y 70 cm para 18. Si la paellera es más pequeña, el arroz queda alto y se hace mal; si es mucho más grande, el caldo se evapora demasiado rápido.</p>
<h2>Ejemplo</h2>
<p>Para 6 personas con arroz redondo: 600 g de arroz, unos <strong>1,7 litros de caldo</strong> y una paellera de 46 cm.</p>
""",
        "faq": [
            ("¿Cuánto arroz se pone por persona en una paella?", "Lo habitual es entre 80 y 100 g por persona. Con 100 g sale una ración generosa de plato único."),
            ("¿Qué pasa si se me acaba el caldo antes de tiempo?", "Añade un poco de caldo caliente por los bordes, sin remover. Por eso conviene tener algo más del que sale en la calculadora."),
            ("¿El fuego influye?", "Mucho. Un fuego que no cubre toda la paellera hace que el centro se cueza antes; en paelleras grandes hace falta un quemador ancho o leña bien repartida."),
        ],
        "relacionadas": ["arroz-agua-proporcion", "escalar-receta", "calorias-receta"],
    },
    {
        "slug": "freidora-de-aire",
        "titulo": "Conversor de horno a freidora de aire",
        "titulo_seo": "Pasar temperatura y tiempo del horno a la freidora de aire",
        "categoria": "cocina-y-recetas",
        "descripcion": "Convierte la temperatura y el tiempo de una receta de horno a la freidora de aire, con el momento de dar la vuelta o agitar la cesta.",
        "palabras": ["horno a freidora de aire", "convertir receta freidora de aire", "temperatura freidora de aire", "tiempo freidora de aire", "airfryer conversion", "freidora sin aceite tiempos"],
        "intro": "Pon la temperatura y el tiempo que indica la receta para el horno, y si es un horno normal o con ventilador.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura del horno en la receta", "valor": 200, "paso": "any", "min": 0, "unidad": "°C"},
            {"id": "min", "etiqueta": "Tiempo en el horno", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "h", "etiqueta": "La receta es para un horno", "tipo": "opciones", "valor": "conv", "opciones": [("conv", "Convencional (arriba y abajo)"), ("vent", "Con ventilador o aire")]},
            {"id": "max", "etiqueta": "Temperatura máxima de tu freidora", "valor": 200, "paso": "any", "min": 0, "unidad": "°C"},
        ],
        "calculo": r"""
if (!(v.t > 0) || !(v.min > 0)) return "Pon la temperatura y el tiempo del horno.";
var baja = v.h === "conv" ? 20 : 10;
var tf = Math.round((v.t - baja) / 5) * 5, aviso = "No";
if (v.max > 0 && tf > v.max) { tf = v.max; aviso = "Sí: usa la máxima y vigila el final"; }
var mf = v.min * 0.8;
return [["Temperatura en la freidora (°C)", tf, "int"],
        ["Tiempo en la freidora (min)", Math.round(mf), "int"],
        ["Revisa, agita o da la vuelta a los (min)", Math.round(mf / 2), "int"],
        ["Empieza a comprobar a los (min)", Math.round(mf * 0.8), "int"],
        ["¿Supera la temperatura máxima?", aviso, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La freidora de aire es como un horno de ventilador muy pequeño: el aire caliente circula más rápido y más cerca de la comida, así que cocina antes. La regla práctica que se usa es:</p>
<code class="formula">temperatura = temperatura del horno − 20 °C (o − 10 °C si la receta ya es para horno con ventilador) &nbsp;&nbsp; tiempo = tiempo del horno · 0,8</code>
<p>Redondeamos la temperatura a múltiplos de 5 °C, que es como suelen ir los mandos.</p>
<h2>Ejemplo</h2>
<p>Unas patatas que van 30 minutos a 200 °C en horno convencional: <strong>180 °C durante unos 24 minutos</strong>, agitando la cesta a los 12.</p>
<h2>Consejos</h2>
<ul>
<li>No llenes la cesta: si los trozos se tapan unos a otros, tardan más y quedan menos crujientes.</li>
<li>Las piezas grandes (un pollo entero, un asado) pueden necesitar casi el mismo tiempo que en el horno; usa un termómetro.</li>
<li>Es una orientación: cada modelo calienta distinto. Comprueba la comida unos minutos antes del final la primera vez.</li>
</ul>
""",
        "faq": [
            ("¿Hay que precalentar la freidora de aire?", "No siempre, pero 3-5 minutos de precalentado ayudan a que las cosas queden crujientes y a que los tiempos se parezcan más a los de la receta."),
            ("¿Puedo usar papel de horno en la freidora?", "Sí, siempre que tenga comida encima. Si está suelto, el aire lo levanta y puede tocar la resistencia."),
            ("¿Y si mi freidora no llega a la temperatura?", "Usa la máxima y alarga un poco el tiempo, vigilando el punto."),
        ],
        "relacionadas": ["temperatura-horno-gas", "microondas-potencia", "coste-cocinar-induccion-gas"],
    },
    {
        "slug": "coccion-legumbres",
        "titulo": "Calculadora de remojo y cocción de legumbres",
        "titulo_seo": "Tiempo de remojo y cocción de garbanzos, lentejas y alubias en olla normal o exprés",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto remojo y cuánto tiempo de cocción necesitan garbanzos, lentejas, alubias o habas en olla normal o exprés, y cuánta legumbre poner por persona.",
        "palabras": ["tiempo coccion garbanzos", "garbanzos olla expres tiempo", "remojo alubias horas", "lentejas tiempo coccion", "cuanta legumbre por persona", "alubias olla rapida"],
        "intro": "Elige la legumbre, la olla y cuántas personas comen. Te decimos cuántas horas de remojo, cuánto tiempo de cocción y cuánta legumbre seca poner.",
        "campos": [
            {"id": "leg", "etiqueta": "Legumbre", "tipo": "opciones", "valor": "garbanzo",
             "opciones": [("garbanzo", "Garbanzos"), ("pardina", "Lentejas pardinas"), ("rubia", "Lentejas rubias"), ("roja", "Lentejas rojas peladas"),
                          ("blanca", "Alubias blancas"), ("pinta", "Alubias pintas o rojas"), ("judion", "Judiones"), ("haba", "Habas secas"), ("guisante", "Guisantes secos partidos")]},
            {"id": "olla", "etiqueta": "Olla", "tipo": "opciones", "valor": "normal", "opciones": [("normal", "Olla normal"), ("expres", "Olla exprés o rápida")]},
            {"id": "p", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "gp", "etiqueta": "Legumbre seca por persona", "valor": 80, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
var L = {garbanzo: [12, 150, 20, 2.5], pardina: [0, 35, 10, 2.5], rubia: [0, 50, 15, 2.5], roja: [0, 15, 5, 2.2],
  blanca: [12, 90, 25, 2.6], pinta: [12, 90, 25, 2.6], judion: [24, 150, 35, 2.6], haba: [24, 120, 30, 2.4], guisante: [0, 45, 12, 2.4]};
var x = L[v.leg];
if (!(v.p > 0) || !(v.gp > 0)) return "Pon las personas y la legumbre por persona.";
var seco = v.p * v.gp, t = v.olla === "normal" ? x[1] : x[2];
return [["Horas de remojo", x[0] ? x[0] + " horas" : "No necesita", "texto"],
        ["Tiempo de cocción (min)", t, "int"],
        ["Tiempo de cocción", Math.floor(t / 60) + " h " + (t % 60) + " min", "texto"],
        ["Legumbre seca (g)", Math.round(seco), "int"],
        ["Legumbre cocida que sale (g, aprox.)", Math.round(seco * x[3]), "int"],
        ["Agua para el remojo (litros)", x[0] ? seco * 3 / 1000 : 0, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada legumbre tiene un tiempo de remojo y de cocción orientativo. En la olla exprés el agua hierve a unos 115-120 °C por la presión, así que el tiempo se reduce a la quinta o la sexta parte. El tiempo de la exprés se cuenta desde que sube la válvula.</p>
<h2>Tiempos que usamos</h2>
<ul>
<li>Garbanzos: 12 h de remojo; 2 h 30 min en olla normal y 20 min en exprés.</li>
<li>Alubias blancas, pintas o rojas: 12 h de remojo; 1 h 30 min y 25 min.</li>
<li>Judiones: 24 h de remojo; 2 h 30 min y 35 min. Habas secas: 24 h; 2 h y 30 min.</li>
<li>Lentejas pardinas: sin remojo; 35 min y 10 min. Rubias: 50 y 15 min. Rojas peladas: 15 y 5 min.</li>
<li>Guisantes secos partidos: sin remojo; 45 y 12 min.</li>
</ul>
<h2>Cuánta legumbre poner</h2>
<p>De plato principal se calculan unos 70-80 g de legumbre seca por persona. Al cocerse absorben agua y pesan unas dos veces y media más, así que 320 g de garbanzos secos dan unos 800 g cocidos.</p>
<p>Los tiempos varían según la variedad, lo vieja que sea la legumbre y la dureza del agua. Pruébalas antes de apagar el fuego.</p>
""",
        "faq": [
            ("¿Los garbanzos se echan con el agua fría o caliente?", "La tradición es echar los garbanzos con el agua ya hirviendo y las alubias con el agua fría. Lo importante es no cortar la cocción con agua fría a mitad: si hace falta, añade agua caliente."),
            ("¿Qué pasa si me olvido de ponerlas en remojo?", "Puedes hacer un remojo rápido: hervirlas 2 minutos, apagar y dejarlas tapadas una hora. Después cuécelas normalmente; tardarán algo más."),
            ("¿Por qué no se ablandan?", "Las legumbres viejas o el agua muy dura tardan mucho más. La sal y los ingredientes ácidos, como el tomate, también endurecen la piel si se echan al principio."),
        ],
        "relacionadas": ["escalar-receta", "cantidad-pasta-arroz-por-persona", "calorias-receta"],
    },
    {
        "slug": "tiempo-coccion-carne",
        "titulo": "Calculadora de tiempo de horno para asados según el peso",
        "titulo_seo": "Tiempo de horno de un asado según el peso y el punto de la carne",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto tiempo hornear un asado de ternera, cordero, cerdo, pollo o pavo según su peso, el punto que quieres y la temperatura del horno.",
        "palabras": ["tiempo de horno carne", "tiempo asado por kilo", "cuanto tiempo pollo al horno", "minutos por kilo asado", "tiempo pierna de cordero horno", "tiempo pavo horno", "roast beef tiempo"],
        "intro": "Pesa la pieza ya preparada (con hueso si lo tiene) y elige el punto. El tiempo es orientativo: la forma de saber si está hecha es medir la temperatura del centro con un termómetro.",
        "campos": [
            {"id": "carne", "etiqueta": "Pieza", "tipo": "opciones", "valor": "vacuno",
             "opciones": [("vacuno", "Ternera o vaca (asado, roast beef)"), ("cordero", "Cordero (pierna o paletilla)"), ("cerdo", "Cerdo (lomo, paletilla o costillar)"), ("pollo", "Pollo entero"), ("pavo", "Pavo entero")]},
            {"id": "kg", "etiqueta": "Peso de la pieza", "valor": 1.5, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "punto", "etiqueta": "Punto", "tipo": "opciones", "valor": "punto",
             "opciones": [("poco", "Poco hecha"), ("punto", "Al punto"), ("hecho", "Hecha")],
             "ayuda": "En pollo y pavo no cambia nada: siempre se hacen del todo."},
            {"id": "temp", "etiqueta": "Temperatura del horno", "tipo": "opciones", "valor": "180",
             "opciones": [("160", "160 °C"), ("180", "180 °C"), ("200", "200 °C"), ("220", "220 °C")]},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Pon el peso de la pieza en kilos.";
if (v.kg > 15) return "Para piezas de más de 15 kg este cálculo no sirve: consulta una receta específica.";
var t = {vacuno: {poco: 40, punto: 50, hecho: 60}, cordero: {poco: 45, punto: 55, hecho: 70},
         cerdo: {poco: 55, punto: 65, hecho: 75}, pollo: 45, pavo: 40};
var ti = {vacuno: {poco: 52, punto: 58, hecho: 68}, cordero: {poco: 55, punto: 60, hecho: 68},
          cerdo: {poco: 63, punto: 66, hecho: 71}, pollo: 74, pavo: 74};
var aves = v.carne === "pollo" || v.carne === "pavo";
var mkg = aves ? t[v.carne] : t[v.carne][v.punto];
var tint = aves ? ti[v.carne] : ti[v.carne][v.punto];
var f = {"160": 1.2, "180": 1, "200": 0.85, "220": 0.75}[v.temp];
var base = aves ? 20 : 10;
var min = Math.round((mkg * v.kg + base) * f);
var rep = Math.min(30, Math.round(10 + 5 * v.kg));
return [["Tiempo de horno", Math.floor(min / 60) + " h " + (min % 60) + " min", "texto"],
        ["Tiempo de horno (min)", min, "int"],
        ["Temperatura del centro al sacarla (°C)", tint, "int"],
        ["Reposo antes de cortar (min)", rep, "int"],
        ["Minutos por kilo usados (a 180 °C)", mkg, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usa una referencia de minutos por kilo a 180 °C para cada pieza y punto, más unos minutos fijos para que el horno y la pieza cojan temperatura (10 en carnes y 20 en aves). Luego se ajusta a la temperatura del horno:</p>
<code class="formula">tiempo = (minutos por kilo · kg + minutos fijos) · factor del horno</code>
<p>Los factores son 1,2 a 160 °C, 1 a 180 °C, 0,85 a 200 °C y 0,75 a 220 °C. Las referencias a 180 °C son: ternera 40, 50 o 60 min/kg (poco hecha, al punto, hecha); cordero 45, 55 o 70; cerdo 55, 65 o 75; pollo 45 y pavo 40.</p>
<h2>Ejemplo</h2>
<p>Un roast beef de 1,5 kg al punto a 180 °C: 50 · 1,5 + 10 = <strong>85 minutos</strong> (1 h 25 min), y unos 18 minutos de reposo.</p>
<h2>Cómo leer el resultado</h2>
<p>Una pieza alargada se hace antes que una gruesa del mismo peso, y cada horno es distinto. Empieza a medir con un termómetro de sonda un cuarto de hora antes del tiempo calculado. Para la seguridad alimentaria, el Departamento de Agricultura de EE. UU. (USDA-FSIS) recomienda al menos 63 °C en el centro de las piezas enteras de vacuno, cordero y cerdo con 3 minutos de reposo, y 74 °C en las aves.</p>
""",
        "faq": [
            ("¿Cuánto tiempo necesita un pollo de 2 kilos?", "A 180 °C, unos 45 minutos por kilo más 20: alrededor de 1 h 50 min. Está hecho cuando el muslo marca 74 °C o más y el jugo sale transparente."),
            ("¿Por qué hay que dejar reposar la carne?", "Porque el calor sigue entrando hacia el centro unos minutos y los jugos se reparten. Si la cortas nada más sacarla, pierde más líquido y queda más seca."),
            ("¿Se tapa el asado con papel de aluminio?", "Si se dora demasiado antes de estar hecho, sí: tápalo la última parte. Así se hace por dentro sin quemarse por fuera."),
        ],
        "relacionadas": ["temperatura-interna-carne", "tiempo-coccion-pavo", "temperatura-horno-gas", "freidora-de-aire"],
    },
    {
        "slug": "temperatura-interna-carne",
        "titulo": "Temperatura interior de la carne según el punto",
        "titulo_seo": "Temperatura interna de la carne: poco hecha, al punto y hecha",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula a qué temperatura debe llegar el centro de la carne o el pescado según el punto que quieres, cuándo sacarla del fuego y la mínima segura.",
        "palabras": ["temperatura interna carne", "temperatura carne al punto", "temperatura solomillo poco hecho", "termometro cocina carne", "temperatura pollo hecho", "temperatura cerdo seguro", "temperatura hamburguesa"],
        "intro": "Mide en la parte más gruesa de la pieza, sin tocar el hueso. Elige el tamaño para saber cuántos grados subirá todavía mientras reposa.",
        "campos": [
            {"id": "carne", "etiqueta": "Alimento", "tipo": "opciones", "valor": "vacuno",
             "opciones": [("vacuno", "Ternera o vaca (filete, solomillo, asado)"), ("cordero", "Cordero"), ("cerdo", "Cerdo (lomo, solomillo, chuleta)"),
                          ("picada", "Carne picada (hamburguesa, albóndigas)"), ("ave", "Pollo, pavo u otra ave"), ("pescado", "Pescado")]},
            {"id": "punto", "etiqueta": "Punto", "tipo": "opciones", "valor": "punto",
             "opciones": [("azul", "Vuelta y vuelta (azul)"), ("poco", "Poco hecha"), ("menos", "Al punto menos"), ("punto", "Al punto"), ("hecho", "Hecha"), ("muy", "Muy hecha")],
             "ayuda": "En carne picada y aves no se elige: siempre se hacen del todo."},
            {"id": "tam", "etiqueta": "Tamaño de la pieza", "tipo": "opciones", "valor": "mediana",
             "opciones": [("filete", "Filete o chuleta"), ("mediana", "Pieza de 1 a 2 kg"), ("grande", "Pieza grande (más de 2 kg)")]},
        ],
        "calculo": r"""
var T = {vacuno: [48, 52, 56, 60, 65, 71], cordero: [48, 52, 56, 60, 65, 71], cerdo: [63, 63, 63, 66, 70, 74],
         picada: [71, 71, 71, 71, 71, 74], ave: [74, 74, 74, 74, 74, 80], pescado: [50, 50, 52, 55, 60, 63]};
var i = ["azul", "poco", "menos", "punto", "hecho", "muy"].indexOf(v.punto);
var obj = T[v.carne][i], seg = {vacuno: 63, cordero: 63, cerdo: 63, picada: 71, ave: 74, pescado: 63}[v.carne];
var sube = {filete: 1, mediana: 3, grande: 5}[v.tam];
if (v.carne === "picada" || v.carne === "ave") sube = Math.min(sube, 2);
var r = [["Temperatura final del centro (°C)", obj, "int"], ["Sácala del fuego a (°C)", obj - sube, "int"],
         ["Grados que sube en el reposo (aprox.)", sube, "int"], ["Mínima recomendada por seguridad (°C)", seg, "int"]];
if (obj < seg && v.carne === "pescado") r.push(["Aviso", "Para eliminar el anisakis, la AESAN pide llegar a 60 °C durante al menos un minuto en toda la pieza; si lo quieres menos hecho, congélalo antes en casa al menos 5 días a −15 °C o menos, o cómpralo ya congelado. Evítalo poco hecho en embarazadas, niños, mayores y personas con las defensas bajas.", "texto"]);
else if (obj < seg) r.push(["Aviso", "Este punto queda por debajo de la temperatura segura del USDA. Evítalo en embarazadas, niños, mayores y personas con las defensas bajas, y usa piezas enteras y frescas, nunca picadas.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Temperaturas del centro según el punto</h2>
<p>Valores orientativos para ternera y cordero: vuelta y vuelta 48 °C, poco hecha 52 °C, al punto menos 56 °C, al punto 60 °C, hecha 65 °C y muy hecha 71 °C. En el cerdo se toma como mínimo 63 °C (jugoso), al punto 66 °C y hecho 70 °C. En el pescado, 50-55 °C lo deja jugoso y 60-63 °C, hecho del todo. Contra el anisakis, la AESAN recomienda llegar a 60 °C durante al menos un minuto en todo el pescado o, si se va a comer crudo o poco hecho, congelarlo antes en casa al menos 5 días a −15 °C o menos.</p>
<h2>Temperaturas seguras</h2>
<p>Según la tabla de temperaturas mínimas del Servicio de Inocuidad de los Alimentos del USDA (FSIS), las piezas enteras de vacuno, cordero y cerdo y el pescado deben llegar a <strong>63 °C</strong> en el centro, con 3 minutos de reposo en las carnes; la carne picada, a <strong>71 °C</strong>; y las aves, a <strong>74 °C</strong>. En las piezas enteras las bacterias están sobre todo en la superficie, que sí se cocina, por eso se toleran puntos más bajos; en la carne picada están repartidas por dentro.</p>
<h2>Cuándo sacarla</h2>
<p>La carne sigue subiendo de temperatura después de sacarla: 1 °C en un filete, unos 3 °C en una pieza mediana y 5 °C o más en un asado grande. Por eso se saca unos grados antes:</p>
<code class="formula">sacar a = temperatura final − grados que sube en el reposo</code>
<h2>Ejemplo</h2>
<p>Un solomillo de ternera de 1,2 kg al punto: temperatura final de 60 °C, así que se saca del horno a <strong>57 °C</strong> y se deja reposar.</p>
""",
        "faq": [
            ("¿A qué temperatura está hecho el pollo?", "A 74 °C en la parte más gruesa de la pechuga y del muslo. Los muslos quedan más tiernos si llegan a 80 °C."),
            ("¿Se puede comer el cerdo rosado?", "Las piezas enteras de cerdo, como el lomo o el solomillo, se pueden dejar a 63 °C con un reposo de 3 minutos, lo que deja el centro ligeramente rosado. La carne picada de cerdo debe llegar a 71 °C."),
            ("¿Dónde se pincha el termómetro?", "En el centro de la parte más gruesa, sin tocar el hueso ni la grasa, porque el hueso conduce el calor y da una lectura falsa."),
        ],
        "relacionadas": ["tiempo-coccion-carne", "tiempo-descongelar", "temperatura-horno-gas"],
    },
    {
        "slug": "conservacion-nevera",
        "titulo": "Cuánto dura cada alimento en la nevera y el congelador",
        "titulo_seo": "Cuántos días aguanta un alimento en la nevera y cuántos meses congelado",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula hasta qué día puedes comer carne, pescado, huevos, embutido o sobras guardados en la nevera, y cuánto tiempo aguantan en el congelador.",
        "palabras": ["cuanto dura en la nevera", "cuantos dias aguanta la carne en la nevera", "cuanto dura la comida cocinada en la nevera", "tiempo congelador alimentos", "cuanto dura el pollo crudo en la nevera", "sobras nevera dias", "conservacion alimentos"],
        "intro": "Elige el alimento y el día en que lo guardaste. Los plazos son para una nevera a 4 °C o menos y un congelador a −18 °C, con el alimento bien cerrado.",
        "campos": [
            {"id": "ali", "etiqueta": "Alimento", "tipo": "opciones", "valor": "sobras",
             "opciones": [("picada", "Carne picada cruda"), ("filetes", "Filetes o chuletas crudas (ternera, cerdo, cordero)"), ("asado", "Pieza para asar cruda"),
                          ("polloent", "Pollo o pavo entero crudo"), ("pollopie", "Pollo en piezas crudo"),
                          ("pmagro", "Pescado blanco fresco (merluza, bacalao…)"), ("pgraso", "Pescado azul fresco (salmón, sardina…)"),
                          ("sobras", "Sobras de carne cocinada"), ("sobraspollo", "Sobras de pollo cocinado"), ("sopa", "Sopas, cremas y guisos"),
                          ("huevos", "Huevos frescos con cáscara"), ("duros", "Huevos duros"),
                          ("jamon", "Jamón cocido en lonchas (abierto)"), ("fiambre", "Fiambre o embutido loncheado (abierto)"),
                          ("bacon", "Bacon o panceta"), ("salchichas", "Salchichas (paquete abierto)")]},
            {"id": "f", "etiqueta": "Día en que lo guardaste", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var D = {picada: [1, 2, "3-4 meses"], filetes: [3, 5, "6-12 meses"], asado: [3, 5, "4-12 meses"], polloent: [1, 2, "12 meses"],
         pollopie: [1, 2, "9 meses"], pmagro: [1, 2, "6-8 meses"], pgraso: [1, 2, "2-3 meses"], sobras: [3, 4, "2-3 meses"],
         sobraspollo: [3, 4, "4-6 meses"], sopa: [3, 4, "2-3 meses"], huevos: [21, 35, "No se congelan con cáscara"],
         duros: [7, 7, "No se congelan bien"], jamon: [3, 4, "1-2 meses"], fiambre: [3, 5, "1-2 meses"], bacon: [7, 7, "1 mes"],
         salchichas: [7, 7, "1-2 meses"]};
var x = D[v.ali], a = new Date(v.f + "T00:00:00");
if (isNaN(a)) return "Elige el día en que guardaste el alimento.";
var lim = new Date(a); lim.setDate(lim.getDate() + x[0]);
var hoy = new Date(); hoy.setHours(0, 0, 0, 0);
var quedan = Math.round((lim - hoy) / 86400000);
var plazo = x[0] === x[1] ? (x[0] % 7 === 0 && x[0] > 7 ? x[0] / 7 + " semanas" : x[0] + " días") : (x[0] >= 21 ? "3-5 semanas" : x[0] + "-" + x[1] + " días");
var est = quedan < 0 ? "Ha pasado el plazo prudente: mejor no comerlo." : quedan === 0 ? "Hoy es el último día prudente para comerlo o congelarlo." : "Te quedan " + quedan + " días dentro del plazo prudente.";
return [["Cómelo o congélalo antes del", lim.toLocaleDateString("es-ES", { weekday: "long", day: "numeric", month: "long" }), "texto"],
        ["Plazo en la nevera", plazo, "texto"], ["Estado", est, "texto"], ["Calidad óptima en el congelador", x[2], "texto"]];
""",
        "explicacion": """
<h2>De dónde salen los plazos</h2>
<p>Los plazos son los de la tabla de conservación en nevera y congelador de la FDA y el USDA de Estados Unidos (FoodSafety.gov), para una nevera a 4 °C (40 °F) o menos y un congelador a −18 °C (0 °F). La calculadora toma el plazo más corto de cada intervalo y lo suma al día en que guardaste el alimento:</p>
<code class="formula">consumir antes de = día guardado + días mínimos del plazo</code>
<p>Algunos plazos: carne picada y pollo crudos, 1-2 días; filetes crudos, 3-5 días; pescado fresco, 1-2 días; sobras cocinadas, 3-4 días; huevos con cáscara, 3-5 semanas.</p>
<h2>El congelador</h2>
<p>A −18 °C los alimentos no se estropean, porque las bacterias no crecen, pero pierden calidad: se secan, cambian de textura y cogen sabores. Los meses indicados son el tiempo en que mantienen bien la calidad. Congela el alimento antes de que acabe su plazo en la nevera.</p>
<h2>Cómo leer el resultado</h2>
<p>Si el envase tiene fecha de caducidad, manda la fecha del envase mientras esté cerrado. Una vez abierto, aplica estos plazos. Ante cualquier olor, color o textura rara, tíralo aunque esté dentro del plazo: no todas las bacterias peligrosas se notan, pero las que estropean el alimento sí.</p>
""",
        "faq": [
            ("¿Cuánto dura la comida cocinada en la nevera?", "De 3 a 4 días si la metes en la nevera en las dos horas siguientes a cocinarla y en un recipiente cerrado."),
            ("¿Cuánto aguanta el pollo crudo en la nevera?", "Solo 1 o 2 días. Si no lo vas a cocinar en ese tiempo, congélalo."),
            ("¿Se puede volver a congelar algo descongelado?", "Si se descongeló en la nevera, se puede volver a congelar sin cocinar, aunque pierde calidad. Si se descongeló fuera de la nevera, cocínalo antes de volver a congelarlo."),
        ],
        "relacionadas": ["tiempo-descongelar", "temperatura-interna-carne", "escalar-receta"],
    },
    {
        "slug": "temperatura-caramelo-azucar",
        "titulo": "Puntos del almíbar y del caramelo según la temperatura",
        "titulo_seo": "Temperatura del azúcar: punto de hebra, bola, lámina y caramelo",
        "categoria": "cocina-y-recetas",
        "descripcion": "Averigua en qué punto está tu almíbar según la temperatura (hebra, bola, lámina, caramelo) o a cuántos grados llevarlo, con corrección por altitud.",
        "palabras": ["puntos del almibar", "temperatura caramelo", "punto de bola", "punto de hebra", "punto de lamina", "termometro azucar", "temperatura azucar"],
        "intro": "Elige si quieres saber el punto que corresponde a una temperatura o la temperatura de un punto. Si vives en altura, pon la altitud.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres saber?", "tipo": "opciones", "valor": "punto",
             "opciones": [("punto", "En qué punto está mi almíbar"), ("temp", "A qué temperatura llevarlo")]},
            {"id": "t", "etiqueta": "Temperatura del termómetro", "valor": 115, "paso": "any", "unidad": "°C",
             "segun": {"modo": {"temp": None}}},
            {"id": "p", "etiqueta": "Punto que buscas", "tipo": "opciones", "valor": "2",
             "opciones": [("0", "Hebra fina"), ("1", "Hebra fuerte"), ("2", "Bola blanda"), ("3", "Bola firme"), ("4", "Bola dura"),
                          ("5", "Lámina (quebradizo suave)"), ("6", "Quebradizo duro"), ("7", "Caramelo rubio"), ("8", "Caramelo oscuro")],
             "segun": {"modo": {"punto": None}}},
            {"id": "alt", "etiqueta": "Altitud de tu cocina", "valor": 0, "paso": "any", "min": 0, "unidad": "m",
             "ayuda": "En altura el agua hierve antes y todos los puntos bajan: aproximadamente 1 °C cada 300 m."},
        ],
        "calculo": r"""
var P = [
  ["Hebra fina", 103, 106, "Forma un hilo fino que se rompe entre los dedos.", "Almíbar para bizcochos, frutas en almíbar."],
  ["Hebra fuerte", 106, 112, "El hilo entre los dedos se estira sin romperse.", "Glaseados, yema pastelera, mazapán."],
  ["Bola blanda", 112, 116, "En agua fría forma una bola blanda que se aplasta al sacarla.", "Merengue italiano, fudge, crema de mantequilla."],
  ["Bola firme", 118, 120, "La bola mantiene la forma pero cede al apretarla.", "Caramelos blandos (toffee), turrón blando."],
  ["Bola dura", 121, 130, "La bola es dura pero aún moldeable.", "Nubes (marshmallow), turrón, gominolas."],
  ["Lámina (quebradizo suave)", 132, 143, "En agua fría forma hilos duros que se doblan un poco antes de romperse.", "Caramelos masticables, toffee duro."],
  ["Quebradizo duro", 146, 154, "Los hilos se rompen como el cristal.", "Caramelos duros, piruletas, crocanti, azúcar soplado."],
  ["Caramelo rubio", 160, 170, "El azúcar se colorea de dorado y huele a caramelo.", "Flan, crema catalana, caramelo líquido."],
  ["Caramelo oscuro", 170, 180, "Color ámbar oscuro y sabor más amargo.", "Salsas de caramelo intensas, decoraciones."]];
if (v.alt < 0) return "La altitud no puede ser negativa.";
var corr = v.alt / 300;
var f = function (x) { return (x - corr).toLocaleString("es-ES", { maximumFractionDigits: 0 }); };
if (v.modo === "temp") {
  var q = P[Number(v.p)];
  var res = [["Temperatura del punto (°C)", f(q[1]) + " – " + f(q[2]) + " °C", "texto"],
             ["En grados Fahrenheit", ((q[1] - corr) * 1.8 + 32).toFixed(0) + " – " + ((q[2] - corr) * 1.8 + 32).toFixed(0) + " °F", "texto"],
             ["Prueba sin termómetro", q[3], "texto"], ["Se usa para", q[4], "texto"]];
  if (corr > 0) res.push(["Corrección por altitud (°C)", -corr, "num"]);
  return res;
}
var T = v.t + corr, p = null, entre = null;
for (var i = 0; i < P.length; i++) {
  if (T >= P[i][1] && T <= P[i][2]) { p = P[i]; break; }
  if (i < P.length - 1 && T > P[i][2] && T < P[i + 1][1]) { entre = [P[i], P[i + 1]]; break; }
}
var res = [];
if (T < 103) res.push(["Punto", "Todavía es un almíbar ligero (no llega a hebra)", "texto"]);
else if (T > 180) res.push(["Punto", "Pasado: por encima de unos 180 °C el caramelo se quema y amarga", "texto"]);
else if (entre) res.push(["Punto", "Entre " + entre[0][0].toLowerCase() + " y " + entre[1][0].toLowerCase(), "texto"]);
else { res.push(["Punto", p[0], "texto"]); res.push(["Prueba sin termómetro", p[3], "texto"]); res.push(["Se usa para", p[4], "texto"]); }
res.push(["Equivalente a nivel del mar (°C)", T, "num"]);
return res;
""",
        "explicacion": """
<h2>Por qué importa la temperatura</h2>
<p>Al hervir un almíbar, el agua se evapora y la concentración de azúcar sube. Cuanto más concentrado está, más alta es su temperatura de ebullición. Por eso la temperatura indica cuánta agua queda y qué textura tendrá el almíbar al enfriarse.</p>
<h2>Los puntos del azúcar (a nivel del mar)</h2>
<ul>
<li><strong>Hebra</strong>: 103–112 °C.</li>
<li><strong>Bola blanda</strong>: 112–116 °C; <strong>bola firme</strong>: 118–120 °C; <strong>bola dura</strong>: 121–130 °C.</li>
<li><strong>Lámina o quebradizo suave</strong>: 132–143 °C; <strong>quebradizo duro</strong>: 146–154 °C.</li>
<li><strong>Caramelo</strong>: 160–170 °C rubio y 170–180 °C oscuro. Más allá se quema.</li>
</ul>
<p>Los márgenes son orientativos y varían un poco según la receta.</p>
<h2>Corrección por altitud</h2>
<p>El agua hierve a unos 100 °C a nivel del mar y aproximadamente 1 °C menos cada 300 m. Todos los puntos bajan lo mismo: en Madrid (unos 650 m), la bola blanda está unos 2 °C más abajo. La forma más precisa es medir a qué temperatura hierve el agua en tu cocina y restar la diferencia con 100 °C.</p>
""",
        "faq": [
            ("¿Cómo sé el punto sin termómetro?", "Echa unas gotas del almíbar en un vaso de agua muy fría y observa: un hilo que se deshace es hebra, una bolita blanda es bola blanda, y unos hilos que se rompen como cristal son quebradizo duro."),
            ("¿Por qué se me cristaliza el almíbar?", "Por remover cuando ya hierve o por cristales de azúcar en las paredes del cazo. Pincela las paredes con agua y añade unas gotas de limón o una cucharada de glucosa."),
            ("¿Qué punto necesita el merengue italiano?", "El almíbar se suele llevar a 118–121 °C, entre bola blanda y bola firme, y se vierte en hilo sobre las claras montadas."),
        ],
        "relacionadas": ["azucar-almibar", "celsius-fahrenheit", "grados-brix-densidad"],
    },
    {
        "slug": "sustituir-huevos",
        "titulo": "Cómo sustituir los huevos de una receta",
        "titulo_seo": "Sustituto del huevo: cantidades de linaza, chía, plátano o aquafaba",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta linaza, chía, plátano, compota, yogur, aquafaba o tofu necesitas para sustituir los huevos de una receta, y para qué sirve cada uno.",
        "palabras": ["sustituir huevo", "sustituto del huevo", "huevo de linaza", "huevo de chia", "aquafaba", "receta sin huevo", "reemplazar huevo reposteria"],
        "intro": "Pon cuántos huevos lleva la receta y elige el sustituto. Verás las cantidades exactas y en qué tipo de receta funciona mejor.",
        "campos": [
            {"id": "n", "etiqueta": "Huevos de la receta", "valor": 2, "paso": "any", "min": 0},
            {"id": "s", "etiqueta": "Sustituto", "tipo": "opciones", "valor": "lino",
             "opciones": [("lino", "Linaza molida y agua"), ("chia", "Semillas de chía y agua"), ("platano", "Plátano maduro"),
                          ("manzana", "Compota o puré de manzana"), ("yogur", "Yogur natural (o vegetal)"), ("aquafaba", "Aquafaba (agua de garbanzos)"),
                          ("tofu", "Tofu sedoso"), ("bicarb", "Bicarbonato y vinagre")]},
        ],
        "calculo": r"""
var n = v.n;
if (!(n > 0)) return "Pon cuántos huevos lleva la receta.";
var r = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 1 }); };
var S = {
  lino: [function () { return r(n) + " cucharadas de linaza molida (" + r(7 * n) + " g) + " + r(3 * n) + " cucharadas de agua (" + r(45 * n) + " ml)"; },
         "Mézclalo y deja reposar 5–10 minutos, hasta que espese como un gel.", "Galletas, bizcochos densos, magdalenas, tortitas y hamburguesas vegetales. Da un ligero sabor a nuez."],
  chia: [function () { return r(n) + " cucharadas de chía (" + r(12 * n) + " g) + " + r(3 * n) + " cucharadas de agua (" + r(45 * n) + " ml)"; },
         "Deja reposar 10–15 minutos. Puedes molerla para que no se noten las semillas.", "Las mismas recetas que la linaza: aglutina bien, pero no esponja."],
  platano: [function () { return r(60 * n) + " g de plátano muy maduro chafado (unos " + r(n / 2) + " plátanos medianos)"; },
         "Cháfalo con un tenedor hasta que no queden grumos.", "Bizcochos, muffins, tortitas y brownies. Aporta humedad, dulzor y sabor a plátano."],
  manzana: [function () { return r(60 * n) + " g de compota de manzana sin azúcar (unas " + r(n / 4) + " tazas)"; },
         "Si la receta es muy esponjosa, añade además 1/4 de cucharadita de levadura química por huevo.", "Bizcochos, magdalenas y panes dulces. Puedes reducir un poco el azúcar."],
  yogur: [function () { return r(60 * n) + " g de yogur natural o vegetal"; },
         "Úsalo natural, sin azúcar, para no alterar el dulzor.", "Bizcochos, muffins y masas húmedas."],
  aquafaba: [function () { return r(3 * n) + " cucharadas de aquafaba (" + r(45 * n) + " ml); si solo sustituyes claras, " + r(2 * n) + " cucharadas (" + r(30 * n) + " ml)"; },
         "Es el líquido de cocer garbanzos o el de un bote. Se monta como las claras, con unas gotas de limón.", "Merengues, mousses, macarons y bizcochos esponjosos. Es la única que se monta como la clara."],
  tofu: [function () { return r(60 * n) + " g de tofu sedoso triturado"; },
         "Tritúralo hasta que quede una crema lisa.", "Quiches, tortillas sin huevo, flanes y bizcochos densos."],
  bicarb: [function () { return r(n) + " cucharaditas de bicarbonato (" + r(5 * n) + " g) + " + r(n) + " cucharadas de vinagre o zumo de limón (" + r(15 * n) + " ml)"; },
         "Añade el vinagre al final y mete la masa en el horno enseguida: la reacción empieza al mezclar.", "Bizcochos y magdalenas en los que el huevo sirve sobre todo para esponjar."]
}[v.s];
var res = [["Cantidad", S[0](), "texto"], ["Cómo prepararlo", S[1], "texto"], ["Funciona mejor en", S[2], "texto"],
           ["Peso de huevo que sustituyes (sin cáscara)", 50 * n, "int"]];
if (n > 3) res.push(["Aviso", "Con más de 3 huevos el huevo es la base de la receta y los sustitutos cambian mucho el resultado: busca mejor una receta pensada sin huevo.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Para qué sirve el huevo en una receta</h2>
<p>Antes de sustituirlo, piensa qué hace en tu receta: <strong>aglutina</strong> (une los ingredientes), <strong>esponja</strong> (atrapa aire al batirlo), <strong>da humedad</strong> o <strong>da estructura</strong> al cuajar. Cada sustituto cumple mejor una de estas funciones.</p>
<h2>Equivalencias por cada huevo</h2>
<p>Un huevo mediano pesa unos 50 g sin cáscara (unos 30 g de clara y 20 g de yema). Por cada huevo:</p>
<ul>
<li><strong>Linaza</strong>: 1 cucharada molida (7 g) + 3 cucharadas de agua (45 ml).</li>
<li><strong>Chía</strong>: 1 cucharada (12 g) + 3 cucharadas de agua.</li>
<li><strong>Plátano, compota de manzana, yogur o tofu sedoso</strong>: unos 60 g.</li>
<li><strong>Aquafaba</strong>: 3 cucharadas (45 ml) por huevo entero o 2 por clara.</li>
<li><strong>Bicarbonato y vinagre</strong>: 1 cucharadita de bicarbonato + 1 cucharada de vinagre.</li>
</ul>
<p>Las cucharadas son de 15 ml y las cucharaditas de 5 ml. Son equivalencias de cocina habituales y orientativas.</p>
<h2>Ejemplo</h2>
<p>Un bizcocho con 2 huevos se puede hacer con 2 cucharadas de linaza molida (14 g) y 6 cucharadas de agua (90 ml), reposadas 10 minutos.</p>
""",
        "faq": [
            ("¿Cuál es el mejor sustituto para un bizcocho esponjoso?", "La aquafaba montada o la combinación de bicarbonato y vinagre, porque aportan aire. La linaza y la chía aglutinan pero dejan la miga más densa."),
            ("¿Puedo sustituir los huevos de una tortilla?", "No con estos sustitutos. Para una tortilla sin huevo se usa harina de garbanzo mezclada con agua, o tofu sedoso con un poco de almidón."),
            ("¿Cambia el tiempo de horno?", "Con plátano, compota o yogur la masa es más húmeda y puede necesitar unos minutos más. Comprueba con un palillo."),
        ],
        "relacionadas": ["escalar-receta", "mantequilla-aceite", "calorias-receta"],
    },
    {
        "slug": "fermentacion-masa-tiempo",
        "titulo": "Calculadora del tiempo de levado de una masa",
        "titulo_seo": "Cuánto tiempo fermentar la masa según la temperatura y la levadura",
        "categoria": "cocina-y-recetas",
        "descripcion": "Estima cuánto tarda en doblar su volumen una masa de pan o pizza según la levadura que lleva y la temperatura, incluida la fermentación en nevera.",
        "palabras": ["tiempo de levado", "cuanto tiempo fermentar masa", "fermentacion en frio", "levado pizza nevera", "tiempo fermentacion pan", "masa doble volumen"],
        "intro": "Pon la harina, la levadura de tu receta y la temperatura de la masa (la de la cocina o la de la nevera). Es una estimación con reglas de panadero.",
        "campos": [
            {"id": "harina", "etiqueta": "Harina", "valor": 500, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "tipo", "etiqueta": "Tipo de levadura", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Levadura fresca de panadería"), ("seca", "Levadura seca activa"), ("inst", "Levadura seca instantánea")]},
            {"id": "lev", "etiqueta": "Levadura", "valor": 10, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "t", "etiqueta": "Temperatura de la masa", "valor": 25, "paso": "any", "unidad": "°C",
             "ayuda": "Entre 22 y 26 °C es lo habitual en casa; una nevera está a unos 4–5 °C."},
        ],
        "calculo": r"""
if (!(v.harina > 0)) return "Pon los gramos de harina.";
if (!(v.lev > 0)) return "Pon los gramos de levadura.";
if (v.t < 2) return "Por debajo de unos 2 °C la levadura casi se detiene: la masa apenas fermentará.";
if (v.t > 38) return "Por encima de unos 38 °C la levadura sufre y la masa fermenta mal y con sabor ácido. Busca un sitio más fresco.";
var fac = { fresca: 1, seca: 0.4, inst: 1 / 3 }[v.tipo];
var pctFresca = v.lev / fac / v.harina * 100;
var h = 1.25 * (2 / pctFresca) * Math.pow(2, (25 - v.t) / 10);
var hm = function (x) { var m = Math.round(x * 60); if (m < 60) return m + " min"; var hh = Math.floor(m / 60), mm = m % 60; return hh + " h" + (mm ? " " + mm + " min" : ""); };
var res = [["Primera fermentación (hasta doblar el volumen)", hm(h), "texto"],
           ["Segunda fermentación aproximada (formada)", hm(h * 0.6), "texto"],
           ["Levadura sobre la harina", v.lev / v.harina * 100, "pct"],
           ["Equivale a levadura fresca", pctFresca, "pct"]];
if (pctFresca > 5) res.push(["Aviso", "Es mucha levadura: la masa subirá muy rápido y sabrá a levadura. Lo habitual es un 1–3 % de fresca sobre la harina.", "texto"]);
if (v.t < 10) res.push(["Consejo", "En frío la masa gana sabor. Sácala de la nevera 1–2 horas antes de formarla u hornearla.", "texto"]);
if (v.t > 30) res.push(["Consejo", "Con tanto calor la masa sube rápido pero gana poco sabor: vigílala y no te fíes solo del reloj.", "texto"]);
return res;
""",
        "explicacion": """
<h2>De qué depende el levado</h2>
<p>La levadura se come los azúcares de la harina y suelta gas. Cuanto más levadura y más calor, más rápido sube la masa. La calculadora usa dos reglas de panadero muy extendidas:</p>
<ul>
<li><strong>La mitad de levadura, el doble de tiempo</strong> (y al revés).</li>
<li><strong>Cada 10 °C menos, el tiempo se duplica, aproximadamente</strong>.</li>
</ul>
<p>Se parte de una referencia típica: una masa con un 2 % de levadura fresca sobre la harina a 25 °C dobla su volumen en algo más de una hora (1 h 15 min):</p>
<code class="formula">t ≈ 1,25 h · (2 % / % de levadura fresca) · 2<sup>(25 − T) / 10</sup></code>
<p>La levadura seca se pasa a fresca con las equivalencias habituales: 1 g de seca activa equivale a 2,5 g de fresca y 1 g de instantánea, a 3 g de fresca.</p>
<h2>Ejemplo</h2>
<p>500 g de harina con 10 g de levadura fresca (2 %) a 25 °C: unos <strong>1 h 15 min</strong>. La misma masa con 2 g (0,4 %) en la nevera a 4 °C: 1,25 · 5 · 2<sup>2,1</sup> ≈ <strong>27 horas</strong>, por eso las masas de pizza de nevera llevan tan poca levadura.</p>
<p>Es una estimación: la harina, la hidratación, la sal y el azúcar también influyen. La mejor guía es la masa: está lista cuando ha doblado el volumen y, al hundir un dedo, el hueco vuelve despacio.</p>
""",
        "faq": [
            ("¿Cómo sé si la masa está lista?", "Cuando ha doblado su volumen y, al presionarla con un dedo enharinado, el hueco se recupera despacio. Si se recupera de golpe le falta; si no se recupera, se ha pasado."),
            ("¿Vale para masa madre?", "No. La masa madre depende mucho de lo activa que esté, de la proporción y de la temperatura. Como orientación, con un 20 % de masa madre a 25 °C la primera fermentación suele durar entre 4 y 6 horas."),
            ("¿Qué pasa si fermenta demasiado?", "Se pasa: pierde fuerza, se desinfla al hornearla y sabe ácida o a alcohol. Si lo notas a tiempo, desgasifícala, fórmala de nuevo y deja una segunda fermentación más corta."),
        ],
        "relacionadas": ["levadura-fresca-seca", "hidratacion-masa-pan", "masa-madre-proporciones"],
    },
    {
        "slug": "masa-pizza-bolas",
        "titulo": "Calculadora de masa de pizza por bolas",
        "titulo_seo": "Masa de pizza: harina, agua, sal y levadura para N bolas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Di cuántas bolas de pizza quieres y cuánto pesa cada una: te da los gramos de harina, agua, sal, levadura y aceite con porcentajes de panadero.",
        "palabras": ["masa de pizza", "calculadora masa pizza", "bolas de pizza", "harina para pizza", "hidratacion pizza", "receta masa pizza gramos", "pizza napolitana masa"],
        "intro": "Pon el número de bolas, el peso de cada una y los porcentajes de tu receta. Los porcentajes se cuentan sobre la harina, como hacen los pizzeros.",
        "campos": [
            {"id": "n", "etiqueta": "Número de bolas", "valor": 4, "paso": 1, "min": 1},
            {"id": "peso", "etiqueta": "Peso de cada bola", "valor": 250, "paso": "any", "min": 0, "unidad": "g",
             "ayuda": "Unos 250 g para una pizza napolitana de 30 cm; 180–200 g para una fina de 28 cm."},
            {"id": "hid", "etiqueta": "Hidratación (agua sobre la harina)", "valor": 65, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "sal", "etiqueta": "Sal sobre la harina", "valor": 2.8, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "tipo", "etiqueta": "Tipo de levadura", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Levadura fresca de panadería"), ("seca", "Levadura seca activa"), ("inst", "Levadura seca instantánea")]},
            {"id": "lev", "etiqueta": "Levadura fresca sobre la harina", "valor": 0.5, "paso": "any", "min": 0, "unidad": "%",
             "ayuda": "Pon el porcentaje en levadura fresca: 0,1–0,3 % para 24 h en nevera, 0,5–1 % para 6–8 h a temperatura ambiente, 2 % para una masa rápida."},
            {"id": "aceite", "etiqueta": "Aceite sobre la harina", "valor": 0, "paso": "any", "min": 0, "unidad": "%",
             "ayuda": "La napolitana no lleva; una pizza de horno de casa suele llevar un 2–3 %."},
        ],
        "calculo": r"""
if (!(v.n >= 1) || !(v.peso > 0)) return "Pon el número de bolas y el peso de cada una.";
if (v.hid < 0 || v.sal < 0 || v.lev < 0 || v.aceite < 0) return "Los porcentajes no pueden ser negativos.";
var total = v.n * v.peso;
var harina = total / (1 + (v.hid + v.sal + v.lev + v.aceite) / 100);
var levF = harina * v.lev / 100;
var fac = { fresca: 1, seca: 0.4, inst: 1 / 3 }[v.tipo];
var nombre = { fresca: "Levadura fresca", seca: "Levadura seca activa", inst: "Levadura seca instantánea" }[v.tipo];
var res = [["Harina (g)", harina, "num"],
           ["Agua (ml)", harina * v.hid / 100, "num"],
           ["Sal (g)", harina * v.sal / 100, "num"],
           [nombre + " (g)", levF * fac, "num"]];
if (v.aceite > 0) res.push(["Aceite (ml, aprox.)", harina * v.aceite / 100, "num"]);
res.push(["Masa total (g)", total, "num"]);
if (v.hid > 80) res.push(["Aviso", "Más de un 80 % de hidratación es una masa muy pegajosa, difícil de bolear sin práctica.", "texto"]);
if (v.hid < 55) res.push(["Aviso", "Con menos de un 55 % de agua la masa queda dura y seca.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula la masa</h2>
<p>En panadería todo se expresa en <strong>porcentaje sobre la harina</strong>: la harina es el 100 % y el resto de ingredientes se miden respecto a ella. Así la masa total es:</p>
<code class="formula">masa total = harina · (1 + (hidratación + sal + levadura + aceite) / 100)</code>
<p>Como sabes la masa total (bolas × peso de cada una), se despeja la harina y de ahí sale el resto. Todos los resultados están en gramos.</p>
<p>La levadura se indica en fresca y se convierte con las equivalencias habituales: 1 g de seca activa equivale a 2,5 g de fresca, y 1 g de instantánea a unos 3 g de fresca.</p>
<h2>Ejemplo</h2>
<p>4 bolas de 250 g = 1000 g de masa. Con un 65 % de agua, un 2,8 % de sal y un 0,5 % de levadura fresca: harina = 1000 / 1,683 ≈ <strong>594 g</strong>, agua ≈ 386 g, sal ≈ 16,6 g y levadura fresca ≈ 3 g.</p>
<p>Al amasar siempre se pierde algo de masa pegada al bol: si quieres bolas exactas, pide un 2–3 % más de peso.</p>
""",
        "faq": [
            ("¿Qué hidratación es mejor para la pizza?", "Para empezar, entre un 60 y un 65 %. La napolitana clásica ronda el 58–65 % y las masas de larga fermentación o de pala, del 70 al 80 %, que dan una miga más alveolada pero cuestan más de trabajar."),
            ("¿Qué harina uso?", "Una harina de fuerza media (W 260–320) o una harina tipo 00 para pizza. Con harina floja la masa se rompe al estirarla, sobre todo si es muy hidratada o fermenta muchas horas."),
            ("¿Cuánto tiempo tiene que fermentar?", "Depende de la levadura y la temperatura. Con poca levadura (0,1–0,3 %) se deja 24 horas o más en la nevera; con un 2 %, una o dos horas a temperatura ambiente. La calculadora del tiempo de levado te lo estima."),
        ],
        "relacionadas": ["hidratacion-masa-pan", "fermentacion-masa-tiempo", "levadura-fresca-seca"],
    },
    {
        "slug": "cafe-cold-brew",
        "titulo": "Calculadora de cold brew: café, agua y tiempo",
        "titulo_seo": "Proporción de café y agua para un cold brew y cuánto tiempo dejarlo",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto café molido necesitas para un cold brew, cuánto líquido te queda, cómo diluirlo y cuántas horas dejarlo infusionar en frío.",
        "palabras": ["cold brew", "proporcion cold brew", "cafe en frio", "como hacer cold brew", "cold brew concentrado", "cafe frio cuanto tiempo"],
        "intro": "Pon el agua que vas a usar y elige si quieres un concentrado (para diluir después) o un cold brew listo para beber.",
        "campos": [
            {"id": "agua", "etiqueta": "Agua", "valor": 1000, "paso": "any", "min": 0, "unidad": "ml"},
            {"id": "estilo", "etiqueta": "Qué quieres hacer", "tipo": "opciones", "valor": "conc",
             "opciones": [("conc", "Concentrado (1:5), para diluir"), ("fuerte", "Listo para beber, intenso (1:8)"), ("suave", "Listo para beber, suave (1:12)")]},
            {"id": "lugar", "etiqueta": "Dónde lo dejas", "tipo": "opciones", "valor": "nevera",
             "opciones": [("nevera", "En la nevera"), ("ambiente", "A temperatura ambiente (unos 20 °C)")]},
        ],
        "calculo": r"""
if (!(v.agua > 0)) return "Pon los mililitros de agua.";
var r = { conc: 5, fuerte: 8, suave: 12 }[v.estilo];
var cafe = v.agua / r;
var liquido = Math.max(0, v.agua - 2 * cafe);
var res = [["Café molido grueso (g)", cafe, "num"],
           ["Proporción café : agua", "1:" + r, "texto"],
           ["Líquido que obtendrás (ml, aprox.)", liquido, "num"],
           ["Tiempo de infusión", v.lugar === "nevera" ? "16 a 24 horas" : "12 a 16 horas", "texto"]];
if (v.estilo === "conc") {
  res.push(["Para servir", "Mezcla 1 parte de concentrado con 1 de agua o leche (unos " + Math.round(liquido * 2) + " ml de bebida)", "texto"]);
}
res.push(["Conservación", "Filtrado y en la nevera, hasta unos 7 días (el concentrado aguanta mejor que el diluido)", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El cold brew se hace dejando café molido en agua fría muchas horas. La fuerza depende de la <strong>proporción entre café y agua</strong>, en peso (1 ml de agua pesa 1 g):</p>
<ul>
<li><strong>1:5</strong> para un concentrado que luego se diluye a partes iguales.</li>
<li><strong>1:8</strong> para un cold brew intenso listo para beber.</li>
<li><strong>1:12</strong> para uno suave, parecido a un café de filtro frío.</li>
</ul>
<code class="formula">café (g) = agua (ml) / proporción</code>
<p>El café molido retiene agua: se calcula que cada gramo se queda con unos 2 ml. Por eso el líquido que obtienes es menor que el agua que pones: <em>líquido ≈ agua − 2 · café</em>.</p>
<h2>Ejemplo</h2>
<p>Con 1 litro de agua y proporción 1:5 necesitas <strong>200 g de café</strong> y obtienes unos 600 ml de concentrado, que diluido al 50 % da unos 1,2 litros de bebida.</p>
<p>Usa molienda gruesa (como para prensa francesa): si es fina, el café sale amargo y cuesta mucho filtrarlo.</p>
""",
        "faq": [
            ("¿Es mejor hacerlo en la nevera o fuera?", "En la nevera es más seguro y el sabor queda más limpio, pero tarda más (16 a 24 horas). A temperatura ambiente basta con 12 a 16 horas; después, fíltralo y guárdalo en frío."),
            ("¿El cold brew tiene más cafeína?", "El concentrado sí, porque lleva mucho café. Una vez diluido, una taza tiene una cafeína parecida o algo menor que un café de filtro, según la proporción."),
            ("¿Qué pasa si lo dejo más de 24 horas?", "Empieza a extraer sabores amargos y leñosos. Es mejor ajustar la fuerza con la proporción que con más horas."),
        ],
        "relacionadas": ["proporcion-cafe-agua", "cafeina-diaria", "escalar-receta"],
    },
    {
        "slug": "mermelada-fruta-azucar",
        "titulo": "Calculadora de azúcar y pectina para mermelada",
        "titulo_seo": "Cuánto azúcar y pectina echar a una mermelada casera según la fruta",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el azúcar, la pectina y el limón para una mermelada casera según los kilos de fruta, lo dulce que la quieres y la pectina natural de la fruta.",
        "palabras": ["mermelada casera", "cuanto azucar mermelada", "proporcion azucar fruta mermelada", "pectina mermelada", "mermelada baja en azucar", "mermelada de fresa azucar"],
        "intro": "Pesa la fruta ya limpia (sin huesos, pieles ni rabitos), elige el tipo de mermelada y qué fruta usas.",
        "campos": [
            {"id": "fruta", "etiqueta": "Fruta limpia", "valor": 1000, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "dulce", "etiqueta": "Tipo de mermelada", "tipo": "opciones", "valor": "trad",
             "opciones": [("trad", "Tradicional (75 % de azúcar sobre la fruta)"), ("media", "Menos dulce (50 %)"), ("baja", "Baja en azúcar (30 %)")]},
            {"id": "pect", "etiqueta": "Fruta", "tipo": "opciones", "valor": "baja",
             "opciones": [("alta", "Rica en pectina: manzana, membrillo, cítricos, grosella"), ("media", "Pectina media: albaricoque, ciruela, mora, frambuesa"), ("baja", "Poca pectina: fresa, cereza, melocotón, pera, higo")]},
        ],
        "calculo": r"""
if (!(v.fruta > 0)) return "Pon los gramos de fruta limpia.";
var pa = { trad: 0.75, media: 0.5, baja: 0.3 }[v.dulce];
var azucar = v.fruta * pa;
var gkg = { alta: 0, media: 5, baja: 10 }[v.pect];
if (v.dulce === "baja") gkg = Math.max(gkg, 10);
var pectina = v.fruta / 1000 * gkg;
var limon = v.fruta / 1000 * (v.pect === "alta" ? 15 : 30);
var rend = (v.fruta + azucar) * 0.8;
var res = [["Azúcar (g)", azucar, "num"],
           ["Pectina en polvo (g)", pectina, "num"],
           ["Zumo de limón (ml)", limon, "num"],
           ["Mermelada que saldrá (g, aprox.)", rend, "num"],
           ["Tarros de 250 g", Math.ceil(rend / 250), "int"]];
if (v.dulce === "baja") res.push(["Aviso", "Con poco azúcar usa pectina especial para mermeladas bajas en azúcar, esteriliza bien los tarros y guárdala en la nevera una vez abierta: se conserva menos.", "texto"]);
if (pectina === 0) res.push(["Consejo", "Esta fruta tiene pectina de sobra: no hace falta añadirla.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una mermelada cuaja gracias a tres cosas: <strong>azúcar</strong>, <strong>pectina</strong> y <strong>acidez</strong>. La calculadora usa proporciones caseras habituales:</p>
<ul>
<li><strong>Azúcar</strong>: el 75 % del peso de la fruta en una mermelada tradicional, el 50 % en una menos dulce y el 30 % en una baja en azúcar.</li>
<li><strong>Pectina</strong>: nada si la fruta es rica en pectina, unos 5 g por kilo si tiene una cantidad media y unos 10 g por kilo si tiene poca o si haces una mermelada baja en azúcar.</li>
<li><strong>Limón</strong>: unos 30 ml de zumo por kilo (15 ml si la fruta ya es ácida, como los cítricos o la manzana verde).</li>
</ul>
<p>Al cocer se evapora agua: se estima que la mermelada final pesa un 80 % de la fruta más el azúcar. Depende de lo que la reduzcas.</p>
<h2>Ejemplo</h2>
<p>1 kg de fresas para una mermelada tradicional: <strong>750 g de azúcar</strong>, 10 g de pectina y 30 ml de zumo de limón. Salen unos 1400 g, unos 6 tarros de 250 g.</p>
<p>Sigue siempre las instrucciones de tu pectina: algunas marcas piden otra dosis o mezclarla antes con el azúcar.</p>
""",
        "faq": [
            ("¿Cómo sé si la mermelada está en su punto?", "Pon un plato en el congelador, echa una gota de mermelada y espera un minuto: si al empujarla con el dedo se arruga, está lista. También se puede medir: el punto suele estar entre 104 y 105 °C."),
            ("¿Puedo hacerla sin azúcar?", "Sí, con edulcorantes o solo fruta, pero el azúcar también conserva. Una mermelada sin azúcar dura menos: guárdala en la nevera y consúmela en pocas semanas."),
            ("¿Por qué ha quedado líquida?", "Le faltó cocción, pectina o acidez. Puedes volver a hervirla unos minutos con un poco más de limón o de pectina."),
        ],
        "relacionadas": ["azucar-almibar", "temperatura-caramelo-azucar", "escalar-receta"],
    },
    {
        "slug": "sous-vide-tiempo",
        "titulo": "Calculadora de tiempo de cocción sous vide según el grosor",
        "titulo_seo": "Sous vide: tiempo y temperatura de cocción al vacío según el grosor",
        "categoria": "cocina-y-recetas",
        "descripcion": "Estima cuánto tarda el centro de un filete en llegar a la temperatura del baño sous vide según su grosor, y qué temperatura usar para cada alimento.",
        "palabras": ["sous vide tiempo", "coccion al vacio tiempo", "sous vide grosor", "temperatura sous vide", "roner tiempo", "sous vide filete"],
        "intro": "Elige el alimento y el punto, y pon el grosor de la pieza en su parte más gruesa. El cálculo es para piezas planas (filetes, pechugas, lomos).",
        "campos": [
            {"id": "al", "etiqueta": "Alimento y punto", "tipo": "opciones", "valor": "ter57",
             "opciones": [("ter54", "Ternera o buey, poco hecha (54 °C)"), ("ter57", "Ternera o buey, al punto (57 °C)"), ("cer", "Cerdo, jugoso (60 °C)"), ("pol", "Pechuga de pollo (63 °C)"), ("sal", "Salmón, jugoso (50 °C)"), ("otra", "Otra temperatura")]},
            {"id": "tb", "etiqueta": "Temperatura del baño", "valor": 57, "paso": "any", "unidad": "°C",
             "segun": {"al": {"ter54": None, "ter57": None, "cer": None, "pol": None, "sal": None}}},
            {"id": "mm", "etiqueta": "Grosor de la pieza", "valor": 25, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "ini", "etiqueta": "Cómo está la pieza al empezar", "tipo": "opciones", "valor": "nevera",
             "opciones": [("nevera", "Recién sacada de la nevera (5 °C)"), ("cong", "Congelada")]},
        ],
        "calculo": r"""
var tbs = { ter54: 54, ter57: 57, cer: 60, pol: 63, sal: 50 };
var tb = v.al === "otra" ? v.tb : tbs[v.al];
if (!(v.mm > 0)) return "Pon el grosor de la pieza en milímetros.";
if (v.mm > 80) return "Para piezas de más de 8 cm de grosor esta estimación no es fiable: usa un termómetro de sonda.";
if (!(tb >= 40) || tb > 90) return "Pon una temperatura de baño entre 40 y 90 °C.";
var L = v.mm / 1000, a = 1.1e-7, th = 0.5 / (tb - 5);
var s = L * L / (Math.PI * Math.PI * a) * Math.log(4 / (Math.PI * th));
if (v.ini === "cong") s *= 1.5;
var hm = function (x) { var m = Math.ceil(x / 60 / 5) * 5; var hh = Math.floor(m / 60), mm = m % 60; return (hh ? hh + " h" + (mm ? " " : "") : "") + (mm || !hh ? mm + " min" : ""); };
var res = [["Tiempo hasta que el centro llega a " + tb + " °C", hm(s), "texto"],
           ["Temperatura del baño", tb, "num"],
           ["Tiempo recomendado en el baño", hm(s + 1800) + " a " + hm(s + 1800 + 7200), "texto"]];
if (tb < 54.5) res.push(["Seguridad", "Por debajo de 54,5 °C no dejes la pieza más de 4 horas en total. Si es pescado poco hecho, usa pescado congelado antes (para eliminar el anisakis) o apto para consumir crudo.", "texto"]);
if (v.al === "pol" || v.al === "cer") res.push(["Seguridad", "Para que la carne quede pasteurizada no basta con que el centro llegue a la temperatura: tiene que mantenerse un rato. Por eso conviene no bajar del tiempo recomendado.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En el sous vide la pieza se calienta despacio en agua a la temperatura exacta del punto que quieres. Lo que más influye en el tiempo es el <strong>grosor</strong>: el calor tarda en llegar al centro y el tiempo crece con el <strong>cuadrado</strong> del grosor (el doble de grueso, unas cuatro veces más tiempo).</p>
<p>La calculadora usa la ecuación del calor para una placa, con una difusividad térmica típica de la carne (1,1·10⁻⁷ m²/s), hasta que el centro queda a medio grado del baño:</p>
<code class="formula">t ≈ e² / (π² · α) · ln(4 / (π · θ)), con θ = 0,5 / (T<sub>baño</sub> − 5)</code>
<p>Si la pieza está congelada se suma un 50 % al tiempo. El <strong>tiempo recomendado</strong> añade entre media hora y dos horas y media de margen: dentro de ese rango la carne no se pasa, porque nunca supera la temperatura del baño.</p>
<h2>Ejemplo</h2>
<p>Un filete de ternera de 25 mm al punto (57 °C), recién sacado de la nevera: el centro llega en unos <strong>50 minutos</strong>; lo ideal es dejarlo entre 1 h 20 min y 3 h 20 min y después marcarlo en la sartén muy caliente.</p>
<p>Es una estimación: las piezas cilíndricas o pequeñas tardan menos y las de hueso, más. Con un termómetro de sonda sales de dudas.</p>
""",
        "faq": [
            ("¿Se puede pasar la carne en sous vide?", "De punto no, porque nunca supera la temperatura del baño. Pero si la dejas muchas horas más de la cuenta, la textura se vuelve blanda o harinosa."),
            ("¿Por qué el pescado se hace a tan poca temperatura?", "Porque sus proteínas cuajan antes. A 50 °C queda jugoso, pero no está pasteurizado: usa pescado congelado previamente o apto para comer crudo, y cómelo enseguida."),
            ("¿Hay que marcar la carne después?", "Sí, conviene. El sous vide no dora: un minuto por lado en una sartén muy caliente le da el color y el sabor tostado."),
        ],
        "relacionadas": ["temperatura-interna-carne", "tiempo-coccion-carne", "conservacion-nevera"],
    },
    {
        "slug": "helado-casero-mezcla",
        "titulo": "Calculadora de mezcla para helado casero",
        "titulo_seo": "Proporciones de leche, nata y azúcar para un helado casero",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta leche entera, nata y azúcar llevar a un helado casero según la cantidad, lo cremoso que lo quieres y si lleva yemas.",
        "palabras": ["helado casero", "proporciones helado", "base helado leche nata", "receta helado gramos", "cuanta nata helado", "helado de crema casero"],
        "intro": "Pon cuánta mezcla quieres, el azúcar y lo cremoso que lo quieres. Se calcula con leche entera (3,6 % de grasa) y nata para montar (35 %).",
        "campos": [
            {"id": "m", "etiqueta": "Mezcla total", "valor": 1000, "paso": "any", "min": 0, "unidad": "g",
             "ayuda": "1000 g de mezcla dan aproximadamente 1,2–1,4 litros de helado en heladera."},
            {"id": "grasa", "etiqueta": "Textura", "tipo": "opciones", "valor": "12",
             "opciones": [("8", "Ligero (8 % de grasa)"), ("12", "Cremoso (12 %)"), ("15", "Muy cremoso (15 %)")]},
            {"id": "az", "etiqueta": "Azúcar sobre la mezcla", "valor": 17, "paso": "any", "min": 0, "unidad": "%",
             "ayuda": "Entre un 15 y un 20 %. Con menos queda duro al congelar; con más, muy blando."},
            {"id": "yemas", "etiqueta": "Yemas de huevo", "valor": 5, "paso": 1, "min": 0,
             "ayuda": "Una yema pesa unos 18 g. Ponlo a 0 para un helado tipo Filadelfia, sin huevo."},
        ],
        "calculo": r"""
if (!(v.m > 0)) return "Pon los gramos de mezcla.";
if (v.az < 0 || v.yemas < 0) return "El azúcar y las yemas no pueden ser negativos.";
var f = Number(v.grasa) / 100;
var S = v.m * v.az / 100, Y = Math.round(v.yemas) * 18;
var base = v.m - S - Y;
if (base <= 0) return "Demasiado azúcar o demasiadas yemas para esa cantidad de mezcla.";
var N = (f * v.m - 0.27 * Y - 0.036 * base) / (0.35 - 0.036);
if (N < 0) return "Con tantas yemas ya pasas de la grasa elegida sin nata: quita yemas o elige una textura más cremosa.";
if (N > base) return "No se llega a esa grasa ni solo con nata: baja la textura o el azúcar.";
var L = base - N;
var res = [["Leche entera (g)", L, "num"],
           ["Nata para montar, 35 % (g)", N, "num"],
           ["Azúcar (g)", S, "num"]];
if (Y > 0) res.push(["Yemas", Math.round(v.yemas) + " (unos " + Y + " g)", "texto"]);
res.push(["Grasa de la mezcla", f * 100, "pct"]);
if (Y > 0) res.push(["Seguridad", "Cuece la leche y la nata con las yemas y el azúcar sin dejar de remover hasta 82–85 °C (napa la cuchara), enfría rápido y deja reposar en la nevera antes de mantecar.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La textura de un helado depende sobre todo de la <strong>grasa</strong> y del <strong>azúcar</strong>. La grasa lo hace cremoso y el azúcar impide que se congele como un bloque. La calculadora fija el azúcar y las yemas y reparte el resto entre leche y nata para llegar a la grasa elegida:</p>
<code class="formula">0,036 · leche + 0,35 · nata + 0,27 · yemas = grasa · mezcla</code>
<p>Se usa leche entera con un 3,6 % de grasa, nata con un 35 % y yemas de unos 18 g con un 27 % de grasa. Son valores típicos: mira la etiqueta de tus productos si quieres afinar.</p>
<h2>Ejemplo</h2>
<p>1000 g de helado cremoso (12 %) con un 17 % de azúcar y 5 yemas: 170 g de azúcar, 90 g de yemas, unos <strong>520 g de leche entera</strong> y <strong>220 g de nata</strong>.</p>
<p>Los sabores (chocolate, frutos secos, fruta) cambian el resultado: el chocolate y los frutos secos aportan grasa; la fruta, agua, y conviene subir un poco el azúcar.</p>
""",
        "faq": [
            ("¿Por qué mi helado casero queda duro?", "Suele faltarle azúcar o grasa, o se congeló despacio. Sácalo 10 minutos antes de servir, sube el azúcar al 18–20 % o cambia parte del azúcar por un poco de dextrosa o miel."),
            ("¿Puedo hacerlo sin heladera?", "Sí: mételo en el congelador y remuévelo con un tenedor cada 30 minutos durante las primeras 3 horas para romper los cristales de hielo."),
            ("¿Hace falta cocer las yemas?", "Sí. Las yemas crudas pueden llevar salmonela: cuece la crema hasta unos 82–85 °C sin que hierva, o usa huevo pasteurizado."),
        ],
        "relacionadas": ["calorias-receta", "escalar-receta", "azucar-almibar"],
    },
    {
        "slug": "bechamel-proporciones",
        "titulo": "Proporciones de la bechamel y la masa de croquetas",
        "titulo_seo": "Cuánta harina y mantequilla por litro de leche: bechamel y croquetas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la mantequilla, la sal y la nuez moscada para una bechamel ligera, media o espesa para croquetas, y cuántas croquetas salen.",
        "palabras": ["proporcion bechamel", "bechamel para croquetas", "cuanta harina por litro de leche", "bechamel lasaña cantidades", "masa de croquetas", "bechamel espesa"],
        "intro": "Pon la leche que vas a usar y para qué es la bechamel. Para croquetas, añade los gramos de relleno (jamón, pollo, bacalao…).",
        "campos": [
            {"id": "l", "etiqueta": "Leche", "valor": 1000, "min": 0, "paso": "any", "unidad": "ml"},
            {"id": "tipo", "etiqueta": "Para qué es", "tipo": "opciones", "valor": "croq",
             "opciones": [("lig", "Salsa ligera (verduras, gratinar, napar)"), ("med", "Media (lasaña, canelones, musaka)"), ("esp", "Espesa (rellenos, pimientos rellenos)"), ("croq", "Masa de croquetas")]},
            {"id": "grasa", "etiqueta": "Grasa", "tipo": "opciones", "valor": "mant",
             "opciones": [("mant", "Mantequilla"), ("mix", "Mitad mantequilla y mitad aceite de oliva"), ("ac", "Aceite de oliva")]},
            {"id": "rel", "etiqueta": "Relleno picado", "valor": 200, "min": 0, "paso": "any", "unidad": "g",
             "segun": {"tipo": {"lig": None, "med": None, "esp": None}}},
            {"id": "pc", "etiqueta": "Peso de cada croqueta", "valor": 30, "min": 5, "paso": "any", "unidad": "g",
             "segun": {"tipo": {"lig": None, "med": None, "esp": None}}},
        ],
        "calculo": r"""
var P = {lig: [40, 40], med: [60, 55], esp: [80, 75], croq: [100, 90]}[v.tipo];
var l = v.l / 1000;
if (!(l > 0)) return "Pon cuánta leche vas a usar, en mililitros.";
var harina = P[0] * l, grasa = P[1] * l, sal = 5 * l;
var r = [["Harina de trigo (g)", Math.round(harina), "int"]];
if (v.grasa === "mant") r.push(["Mantequilla (g)", Math.round(grasa), "int"]);
else if (v.grasa === "mix") r.push(["Mantequilla (g)", Math.round(grasa / 2), "int"], ["Aceite de oliva (ml)", Math.round(grasa / 2 * 0.82 / 0.92), "int"]);
else r.push(["Aceite de oliva (ml)", Math.round(grasa * 0.82 / 0.92), "int"]);
r.push(["Sal (g, al gusto)", Math.round(sal), "int"], ["Nuez moscada", "Una pizca (unos " + (0.5 * l).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " g)", "texto"]);
var masa = v.l * 0.88 + harina + grasa;
if (v.tipo === "croq") {
  if (!(v.pc > 0)) return "Pon el peso de cada croqueta.";
  masa += v.rel;
  r.push(["Masa aproximada (g)", Math.round(masa), "int"], ["Croquetas que salen", Math.floor(masa / v.pc), "int"],
         ["Pan rallado para rebozar (g)", Math.round(masa / v.pc * 4), "int"], ["Huevos para rebozar", Math.max(1, Math.ceil(masa / v.pc / 15)), "int"]);
} else r.push(["Bechamel que sale (g, aprox.)", Math.round(masa), "int"]);
return r;
""",
        "explicacion": """
<h2>La proporción según el uso</h2>
<p>Una bechamel es un roux (harina tostada en grasa) al que se añade leche. Lo que cambia de una a otra es cuánta harina lleva por cada litro de leche. Estas son las proporciones que usa la calculadora, por litro:</p>
<ul>
<li><strong>Ligera</strong>: 40 g de harina y 40 g de mantequilla. Para cubrir verduras o gratinar.</li>
<li><strong>Media</strong>: 60 g de harina y 55 g de mantequilla. Para lasaña y canelones.</li>
<li><strong>Espesa</strong>: 80 g de harina y 75 g de mantequilla. Para rellenos.</li>
<li><strong>Croquetas</strong>: 100 g de harina y 90 g de mantequilla. Una masa que, fría, se puede formar con las manos pero queda cremosa por dentro.</li>
</ul>
<p>Si usas aceite en vez de mantequilla, se pone algo menos de volumen: la mantequilla tiene un 18 % de agua, así que se calcula el 82 % de su peso en grasa y se pasa a mililitros de aceite (0,92 g/ml).</p>
<h2>Cuántas croquetas salen</h2>
<p>Al cocer la bechamel se evapora parte del agua de la leche; la calculadora cuenta que queda en torno al 88 % de su peso. A eso se suman la harina, la grasa y el relleno. Dividido entre el peso de cada croqueta (unos 30 g una mediana), da el número aproximado. Para rebozarlas se calculan unos 4 g de pan rallado por croqueta y un huevo por cada 15.</p>
<h2>Cómo hacerla sin grumos</h2>
<p>Tuesta la harina en la grasa 2 o 3 minutos a fuego medio, añade la leche caliente poco a poco sin dejar de remover y deja cocer al menos 10 minutos (las croquetas, 15 o 20) para que no sepa a harina cruda.</p>
""",
        "faq": [
            ("¿Por qué mis croquetas se abren al freírlas?", "Normalmente porque la masa ha quedado blanda o no se ha enfriado del todo. Deja la masa en la nevera varias horas, mejor de un día para otro, y fríe en aceite bien caliente (unos 180 °C) pocas cada vez."),
            ("¿Puedo hacer bechamel sin gluten?", "Sí, con harina de arroz o maicena. La maicena espesa más: usa más o menos la mitad del peso de harina de trigo y disuélvela antes en leche fría."),
            ("¿Leche entera o semidesnatada?", "Con leche entera queda más cremosa. Con semidesnatada funciona igual, pero algo menos untuosa; puedes compensarlo con un poco más de mantequilla."),
        ],
        "relacionadas": ["escalar-receta", "mantequilla-aceite", "calorias-receta", "cantidad-comida-fiesta"],
    },
    {
        "slug": "licor-casero-graduacion",
        "titulo": "Licor casero: alcohol, agua y azúcar según los grados",
        "titulo_seo": "Cómo calcular los grados de un licor casero (limoncello, pacharán, licor de hierbas)",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta agua y azúcar añadir al alcohol para que tu limoncello, licor de café o de hierbas tenga los grados que quieres, y cuántas botellas salen.",
        "palabras": ["licor casero grados", "limoncello proporciones", "rebajar alcohol 96", "calcular graduacion licor", "almibar para licor", "pacharan casero grados", "licor de cafe casero"],
        "intro": "Pon el alcohol de partida (por ejemplo, 500 ml de alcohol de 96 % para uso alimentario u orujo de 40 %), los grados que quieres y lo dulce que lo quieres.",
        "campos": [
            {"id": "vol", "etiqueta": "Alcohol de partida", "valor": 500, "min": 0, "paso": "any", "unidad": "ml"},
            {"id": "g0", "etiqueta": "Graduación del alcohol de partida", "valor": 96, "min": 1, "max": 100, "paso": "any", "unidad": "% vol"},
            {"id": "g1", "etiqueta": "Graduación que quieres", "valor": 30, "min": 1, "max": 100, "paso": "any", "unidad": "% vol"},
            {"id": "dulce", "etiqueta": "Dulzor", "tipo": "opciones", "valor": 250,
             "opciones": [(0, "Seco, sin azúcar"), (100, "Poco dulce (100 g por litro)"), (250, "Dulce, tipo limoncello (250 g/l)"), (400, "Muy dulce, crema o licor de café (400 g/l)")]},
        ],
        "calculo": r"""
if (!(v.vol > 0)) return "Pon cuánto alcohol vas a usar, en mililitros.";
if (!(v.g0 > 0 && v.g0 <= 100 && v.g1 > 0)) return "Las graduaciones tienen que estar entre 1 y 100.";
if (v.g1 >= v.g0) return "La graduación que quieres tiene que ser menor que la del alcohol de partida: añadiendo agua solo se puede rebajar.";
var puro = v.vol * v.g0 / 100, vf = puro / (v.g1 / 100), anadir = vf - v.vol;
var azucar = Number(v.dulce) * vf / 1000, agua = anadir - azucar * 0.63;
if (agua < 0) return "Con tanto azúcar no cabe en el líquido que hay que añadir. Elige menos dulzor o una graduación más baja.";
var r = [["Líquido a añadir (ml)", Math.round(anadir), "int"], ["Agua (ml)", Math.round(agua), "int"]];
if (azucar > 0) r.push(["Azúcar (g)", Math.round(azucar), "int"]);
r.push(["Volumen final (ml)", Math.round(vf), "int"], ["Botellas de 70 cl", vf / 700, "num"], ["Alcohol puro (ml)", Math.round(puro), "int"]);
return r;
""",
        "explicacion": """
<h2>La cuenta de los grados</h2>
<p>Los grados de una bebida son el porcentaje de alcohol puro en volumen. Al añadir agua o almíbar, el alcohol puro no cambia: solo se reparte en más líquido.</p>
<code class="formula">alcohol puro = volumen × grados ÷ 100 · volumen final = alcohol puro ÷ (grados que quieres ÷ 100)</code>
<p>Ejemplo: 500 ml de alcohol de 96 % llevan 480 ml de alcohol puro. Para dejarlo a 30 % el volumen final tiene que ser 480 ÷ 0,30 = 1600 ml, así que hay que añadir 1100 ml de líquido.</p>
<h2>El azúcar también ocupa sitio</h2>
<p>Si el licor lleva almíbar, el azúcar disuelto ocupa volumen: cada gramo, unos 0,63 ml. Por eso, para 250 g de azúcar por litro final (400 g en el ejemplo), se ponen unos 848 ml de agua en lugar de 1100. Prepara el almíbar calentando el agua con el azúcar hasta que se disuelva y déjalo enfriar antes de mezclarlo con el alcohol.</p>
<h2>Un resultado aproximado</h2>
<p>Al mezclar alcohol y agua el volumen total se contrae un poco (hasta un 3 o 4 %), así que el licor sale con unas décimas más de graduación. Para un licor casero no importa. Para medirlo con exactitud hace falta un alcoholímetro, y con azúcar no funciona bien.</p>
<p>Usa siempre alcohol de uso alimentario o un aguardiente (orujo, anís seco, vodka). <strong>Nunca uses alcohol sanitario o de farmacia</strong>: está desnaturalizado y no se puede beber.</p>
""",
        "faq": [
            ("¿Cuántos grados suele tener un limoncello?", "Entre 25 y 32 % vol. El pacharán comercial suele estar entre 25 y 30 %, y las cremas de licor, entre 15 y 20 %."),
            ("¿Puedo usar orujo o vodka en vez de alcohol de 96?", "Sí. Pon su graduación (37,5 o 40 % el vodka, unos 40-50 % el orujo). Como ya están rebajados, admiten mucha menos agua: para un licor dulce a menudo basta con el almíbar."),
            ("¿Tengo que añadir el agua antes o después de macerar?", "En el limoncello se macera la piel del limón en el alcohol fuerte, que extrae mejor el aroma, y el almíbar se añade al final. En otros licores, como el pacharán, se macera ya en el aguardiente rebajado."),
        ],
        "relacionadas": ["azucar-almibar", "alcohol-en-sangre", "escalar-receta", "mermelada-fruta-azucar"],
    },
    {
        "slug": "olla-express-tiempos",
        "titulo": "Tiempos de cocción en olla exprés frente a olla normal",
        "titulo_seo": "Tiempo en olla exprés: garbanzos, pollo, ternera, pulpo, patatas y más",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto tiempo cocinar cada alimento en olla exprés o rápida, cuánto tardaría en una olla normal y el tiempo que ahorras, también con tu propia receta.",
        "palabras": ["tiempo olla expres", "olla rapida tiempos", "pulpo olla expres", "cocido olla expres tiempo", "pollo olla expres", "tabla tiempos olla a presion", "convertir receta olla expres"],
        "intro": "Elige el alimento o pon el tiempo de tu receta en olla normal. Los tiempos de la olla exprés se cuentan desde que sube la válvula (o sale el vapor), a fuego medio.",
        "campos": [
            {"id": "ali", "etiqueta": "Alimento", "tipo": "opciones", "valor": "pulpo",
             "opciones": [("garbanzo", "Garbanzos remojados"), ("alubia", "Alubias remojadas"), ("lenteja", "Lentejas pardinas"), ("cocido", "Cocido completo"),
                          ("ternera", "Ternera en trozos para guisar"), ("rabo", "Rabo de toro o carrilleras"), ("pollo", "Pollo en trozos"), ("costilla", "Costillas de cerdo"),
                          ("pulpo", "Pulpo (1,5 a 2 kg)"), ("patata", "Patatas en trozos"), ("arroz", "Arroz blanco"), ("verdura", "Verduras para puré o crema"),
                          ("caldo", "Caldo de huesos"), ("propia", "Mi receta (pongo el tiempo en olla normal)")]},
            {"id": "min", "etiqueta": "Tiempo en olla normal de tu receta", "valor": 90, "min": 0, "paso": "any", "unidad": "min",
             "segun": {"ali": {"garbanzo": None, "alubia": None, "lenteja": None, "cocido": None, "ternera": None, "rabo": None, "pollo": None, "costilla": None, "pulpo": None, "patata": None, "arroz": None, "verdura": None, "caldo": None}}},
        ],
        "calculo": r"""
var T = {garbanzo: [150, 20], alubia: [90, 25], lenteja: [35, 10], cocido: [180, 40], ternera: [120, 30], rabo: [210, 50], pollo: [45, 15],
  costilla: [90, 25], pulpo: [50, 15], patata: [25, 8], arroz: [18, 6], verdura: [25, 7], caldo: [180, 45]};
var n, e;
if (v.ali === "propia") {
  if (!(v.min > 0)) return "Pon el tiempo de tu receta en olla normal, en minutos.";
  n = v.min; e = Math.max(3, Math.round(v.min / 3));
} else { n = T[v.ali][0]; e = T[v.ali][1]; }
var hm = function (m) { m = Math.round(m); return m >= 60 ? Math.floor(m / 60) + " h" + (m % 60 ? " " + (m % 60) + " min" : "") : m + " min"; };
var r = [["En olla exprés", hm(e), "texto"], ["En olla normal", hm(n), "texto"], ["Ahorras", hm(n - e), "texto"], ["Ahorro de tiempo", (n - e) / n * 100, "pct"]];
if (v.ali === "propia") r.push(["Ojo", "Es una aproximación (un tercio del tiempo). Pon un poco menos, abre y, si hace falta, cierra y cocina unos minutos más.", "texto"]);
if (v.ali === "pulpo") r.push(["Consejo", "Asústalo tres veces en el agua hirviendo antes de cerrar la olla y déjalo reposar 10 minutos al terminar.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Por qué la olla exprés es más rápida</h2>
<p>En una olla normal el agua hierve a 100 °C (a nivel del mar). En una olla exprés cerrada la presión sube y el agua hierve a unos 115-120 °C. Con esa temperatura más alta los alimentos se ablandan mucho antes: en general, el tiempo se queda en <strong>un tercio o un cuarto</strong> del de una olla normal.</p>
<h2>Los tiempos que usa la calculadora</h2>
<p>Son tiempos orientativos a la presión alta habitual, contados desde que sube la válvula o empieza a salir el vapor. En olla normal, desde que rompe a hervir. Por ejemplo: garbanzos remojados 20 min (frente a 2 h 30 min), ternera para guisar 30 min (frente a 2 h), pulpo de 1,5-2 kg 15 min (frente a 50 min), patatas 8 min y arroz blanco 6 min.</p>
<p>Para tu propia receta, la calculadora divide el tiempo en olla normal entre 3. Siempre es mejor quedarse corto: se puede volver a cerrar la olla, pero no se puede deshacer una carne pasada.</p>
<h2>Cosas que cambian el tiempo</h2>
<ul>
<li>El tamaño de los trozos: piezas grandes necesitan más.</li>
<li>El modelo de olla: las de dos posiciones tienen una presión baja para verduras y pescado, que necesita algo más de tiempo.</li>
<li>La altitud: por encima de 1000 m conviene añadir un 5 % por cada 300 m.</li>
<li>Lo que manda es el manual de tu olla: nunca la llenes más de dos tercios (la mitad con legumbres) y no la abras hasta que haya bajado toda la presión.</li>
</ul>
""",
        "faq": [
            ("¿El tiempo empieza al cerrar la olla?", "No. Empieza cuando la válvula sube o empieza a salir el vapor de forma continua. Entonces se baja el fuego a medio y se cuenta."),
            ("¿Cuánta agua hay que poner?", "Al menos el mínimo que indique el fabricante (normalmente un cuarto de litro o un vaso grande). Para legumbres, que la cubran bien sin pasar de la mitad de la olla, porque hacen espuma."),
            ("¿Vale para una olla eléctrica programable?", "Sí, con tiempos parecidos en modo de presión alta. Ten en cuenta que tardan más en coger presión y en soltarla."),
        ],
        "relacionadas": ["coccion-legumbres", "tiempo-coccion-carne", "arroz-agua-proporcion", "escalar-receta"],
    },
    {
        "slug": "coccion-marisco-tiempo",
        "titulo": "Tiempo y sal para cocer marisco",
        "titulo_seo": "Cuánto tiempo cocer gambas, langostinos, cigalas, nécoras y bogavante",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el tiempo de cocción del marisco según el tipo y el tamaño, y cuánta agua y sal poner para cocer gambas, langostinos, cigalas, nécoras o bogavante.",
        "palabras": ["tiempo cocer marisco", "cuanto tiempo cocer gambas", "cocer langostinos tiempo", "cocer bogavante", "cocer necoras", "sal para cocer marisco", "cocer cigalas"],
        "intro": "Elige el marisco, cuánto vas a cocer y el tamaño. El tiempo se cuenta desde que el agua vuelve a hervir después de echarlo.",
        "campos": [
            {"id": "tipo", "etiqueta": "Marisco", "tipo": "opciones", "valor": "langostino",
             "opciones": [("gamba", "Gambas"), ("langostino", "Langostinos"), ("cigala", "Cigalas"), ("necora", "Nécoras"),
                          ("buey", "Buey de mar o centollo"), ("bogavante", "Bogavante o langosta"), ("percebe", "Percebes"), ("mejillon", "Mejillones (al vapor)")]},
            {"id": "kg", "etiqueta": "Cantidad total", "valor": 1, "min": 0, "paso": "any", "unidad": "kg"},
            {"id": "tam", "etiqueta": "Tamaño de las piezas", "tipo": "opciones", "valor": "med",
             "opciones": [("peq", "Pequeñas"), ("med", "Medianas"), ("gra", "Grandes")],
             "segun": {"tipo": {"necora": None, "buey": None, "bogavante": None}}},
            {"id": "pieza", "etiqueta": "Peso de cada pieza", "valor": 600, "min": 0, "paso": "any", "unidad": "g",
             "segun": {"tipo": {"gamba": None, "langostino": None, "cigala": None, "percebe": None, "mejillon": None}}},
            {"id": "sal", "etiqueta": "Sal por litro de agua", "valor": 60, "min": 0, "paso": "any", "unidad": "g",
             "ayuda": "El agua de mar tiene unos 35 g por litro; para marisco se suele poner más, entre 50 y 70."},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Pon cuántos kilos de marisco vas a cocer.";
var pequenos = {gamba: [1, 1.5, 2], langostino: [1.5, 2, 3], cigala: [1.5, 2, 3], percebe: [1, 1, 1.5]};
var grandes = {necora: [6, 20], buey: [8, 12], bogavante: [6, 12]};
var t, nota;
if (v.tipo === "mejillon") {
  return [["Tiempo al vapor", "3 a 5 minutos, hasta que se abran", "texto"], ["Agua", "Un dedo en el fondo de la olla tapada (unos 100 ml)", "texto"],
          ["Sal", "No hace falta: sueltan su propia agua salada", "texto"], ["Ojo", "Tira los que sigan cerrados después de cocerlos.", "texto"]];
}
if (pequenos[v.tipo]) t = pequenos[v.tipo][{peq: 0, med: 1, gra: 2}[v.tam]];
else {
  if (!(v.pieza > 0)) return "Pon el peso de cada pieza en gramos.";
  var gr = grandes[v.tipo]; t = Math.round(gr[0] + gr[1] * v.pieza / 1000);
}
var litros = Math.max(2, Math.ceil(v.kg * 4)), sal = litros * v.sal;
var tt = t < 3 ? String(t).replace(".", ",") + " min (" + Math.round(t * 60) + " s)" : t + " min";
var r = [["Tiempo de cocción", tt, "texto"], ["Agua (litros)", litros, "int"], ["Sal (g)", Math.round(sal), "int"]];
if (pequenos[v.tipo]) r.push(["Después", "Sácalos a agua con hielo y sal para cortar la cocción.", "texto"]);
else r.push(["Después", "Déjalo enfriar boca abajo para que no pierda el jugo.", "texto"]);
r.push(["Hielo para enfriar (kg, aprox.)", v.kg, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se cuece el marisco</h2>
<ol>
<li>Pon mucha agua a hervir con sal, unos <strong>4 litros por kilo de marisco</strong>: así, al echarlo, el agua vuelve a hervir enseguida.</li>
<li>Echa el marisco y cuenta el tiempo <strong>desde que el agua vuelve a hervir</strong>.</li>
<li>Los pequeños (gambas, langostinos, cigalas) se pasan a agua con hielo y sal para cortar la cocción y que la carne quede firme.</li>
</ol>
<h2>Los tiempos que usa la calculadora</h2>
<ul>
<li><strong>Gambas</strong>: 1 minuto las pequeñas, 1,5 las medianas y 2 las grandes.</li>
<li><strong>Langostinos y cigalas</strong>: 1,5, 2 y 3 minutos según el tamaño.</li>
<li><strong>Percebes</strong>: un minuto desde que vuelve a hervir (un minuto y medio si son gruesos).</li>
<li><strong>Nécoras</strong>: 6 minutos más 2 por cada 100 g de cada pieza (unos 10 minutos una de 200 g).</li>
<li><strong>Buey de mar o centollo</strong>: 8 minutos más 12 por kilo de la pieza.</li>
<li><strong>Bogavante o langosta</strong>: 6 minutos más 12 por kilo (unos 13 minutos uno de 600 g).</li>
</ul>
<p>Son tiempos orientativos: el marisco grande se puede pasar poco a poco, pero el pequeño se pasa enseguida y queda harinoso.</p>
<h2>La sal</h2>
<p>El agua de mar tiene unos 35 g de sal por litro. Para cocer marisco se suele poner algo más, entre 50 y 70 g por litro, porque el marisco toma poca sal en una cocción tan corta. Si es marisco congelado y ya viene salado, baja la cantidad.</p>
""",
        "faq": [
            ("¿El marisco se echa con el agua fría o hirviendo?", "Casi siempre con el agua hirviendo. Algunos cocineros echan los crustáceos grandes vivos en agua fría para que no pierdan las patas, pero entonces el tiempo se cuenta igual, desde que rompe a hervir."),
            ("¿Cómo sé si las gambas están hechas?", "Cambian de color y la cabeza empieza a separarse un poco del cuerpo. Si se rizan mucho y la carne se despega sola, ya se han pasado."),
            ("¿Se puede cocer el marisco congelado?", "Sí, aunque queda mejor descongelado poco a poco en la nevera. Si lo cueces congelado, deja que el agua vuelva a hervir y añade unos segundos al tiempo."),
        ],
        "relacionadas": ["salmuera-sal", "cantidad-comida-fiesta", "tiempo-descongelar", "conservacion-nevera"],
    },
    {
        "slug": "curar-salmon-gravlax",
        "titulo": "Sal, azúcar y tiempo para curar salmón en casa",
        "titulo_seo": "Salmón marinado (gravlax): cuánta sal y azúcar y cuántas horas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la sal, el azúcar y las horas para curar salmón en casa (gravlax) según el peso y el grosor del lomo, con el congelado previo contra el anisakis.",
        "palabras": ["salmon marinado casero", "gravlax", "curar salmon sal y azucar", "cuantas horas marinar salmon", "salmon curado", "marinar salmon anisakis"],
        "intro": "Pon el peso del salmón limpio (con piel y sin espinas) y su grosor en la parte más gruesa. Elige si lo quieres suave o más curado.",
        "campos": [
            {"id": "g", "etiqueta": "Peso del salmón", "valor": 1000, "min": 0, "paso": "any", "unidad": "g"},
            {"id": "cm", "etiqueta": "Grosor en la parte más gruesa", "valor": 3, "min": 0, "paso": "any", "unidad": "cm"},
            {"id": "pto", "etiqueta": "Punto", "tipo": "opciones", "valor": "med",
             "opciones": [("sua", "Suave, jugoso"), ("med", "Normal"), ("fir", "Firme, más curado")]},
            {"id": "dulce", "etiqueta": "Mezcla", "tipo": "opciones", "valor": "igual",
             "opciones": [("igual", "Sal y azúcar a partes iguales"), ("dulce", "Más dulce (1 de sal por 2 de azúcar)"), ("salado", "Más salado (2 de sal por 1 de azúcar)")]},
        ],
        "calculo": r"""
if (!(v.g > 0)) return "Pon el peso del salmón en gramos.";
if (!(v.cm > 0 && v.cm <= 10)) return "Pon el grosor del lomo en centímetros (normalmente entre 1,5 y 5).";
var mezcla = v.g * 0.2, prop = {igual: [1, 1], dulce: [1, 2], salado: [2, 1]}[v.dulce];
var sal = mezcla * prop[0] / (prop[0] + prop[1]), az = mezcla * prop[1] / (prop[0] + prop[1]);
var f = {sua: 0.75, med: 1, fir: 1.4}[v.pto], h = Math.min(72, Math.max(8, Math.round(v.cm * 12 * f)));
return [["Horas en la nevera", h, "int"], ["Sal gruesa (g)", Math.round(sal), "int"], ["Azúcar (g)", Math.round(az), "int"],
        ["Eneldo fresco (g, opcional)", Math.round(v.g * 0.03), "int"],
        ["Antes, congelado", "Al menos 5 días en el congelador (a −15 °C o menos) si el pescado no se ha comprado ya congelado", "texto"],
        ["Después", "Lava, seca y guárdalo en la nevera; se conserva unos 3 días", "texto"]];
""",
        "explicacion": """
<h2>Cómo se cura el salmón</h2>
<p>La sal saca agua del pescado y le da firmeza; el azúcar suaviza el sabor salado. El gravlax tradicional sueco se hace con una mezcla de sal gruesa y azúcar, a menudo con eneldo y pimienta, en la que se entierra el lomo en la nevera.</p>
<p>La calculadora usa una mezcla del 20 % del peso del pescado (200 g por kilo), suficiente para cubrirlo bien, y la reparte según el sabor que prefieras. Lo que sobre se tira al lavar el salmón.</p>
<h2>Las horas dependen del grosor</h2>
<p>La sal entra desde fuera hacia dentro, así que manda el grosor, no el peso. Se calculan unas 12 horas por centímetro de grosor para un curado normal (9 para suave y 17 para firme), entre 8 y 72 horas. Un lomo de 3 cm necesita unas 36 horas. A mitad del tiempo dale la vuelta y tira el líquido que haya soltado.</p>
<h2>Seguridad: el anisakis</h2>
<p>El curado con sal y azúcar <strong>no mata el anisakis</strong>. La Agencia Española de Seguridad Alimentaria y Nutrición (AESAN) indica que el pescado marino que se vaya a comer crudo, marinado o poco tratado se congele antes. En casa, recomienda congelarlo a −15 °C o menos y contar al menos 5 días desde que se mete en el congelador, o comprarlo ya congelado. Después se descongela en la nevera y se cura.</p>
<p>Fuente: AESAN, campaña «Anisakis», consultada en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Hay que congelar el salmón aunque sea de piscifactoría?", "La AESAN solo exime a los productos de acuicultura que vienen con la documentación sanitaria que lo justifica, algo pensado para las empresas. Si no lo sabes seguro, congélalo antes: es lo más prudente."),
            ("¿Cuánto dura el salmón curado?", "Unos 3 días en la nevera, bien tapado. También se puede congelar en porciones ya curado y lavado."),
            ("¿Puedo usar otro pescado?", "Sí, con el mismo método: trucha, bacalao fresco o atún. En pescados más finos reduce las horas, porque lo que cuenta es el grosor."),
        ],
        "relacionadas": ["salmuera-sal", "conservacion-nevera", "tiempo-descongelar", "escalar-receta"],
    },
    {
        "slug": "turron-casero-proporciones",
        "titulo": "Turrón casero duro o blando: cantidades de almendra, miel y azúcar",
        "titulo_seo": "Cantidades para turrón casero duro (Alicante) o blando (Jijona)",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la almendra, la miel, el azúcar y las claras para hacer turrón casero duro o blando según los gramos o las tabletas que quieras.",
        "palabras": ["turron casero", "receta turron duro", "turron blando casero", "turron de jijona casero", "turron de alicante casero", "cantidades turron", "almendra miel azucar turron"],
        "intro": "Elige el tipo de turrón y cuánto quieres hacer. Las cantidades salen de una receta casera clásica con un 64 % de almendra aproximadamente.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de turrón", "tipo": "opciones", "valor": "duro",
             "opciones": [("duro", "Duro (tipo Alicante, con almendra entera)"), ("blando", "Blando (tipo Jijona, con almendra molida)")]},
            {"id": "g", "etiqueta": "Turrón que quieres hacer", "valor": 750, "min": 0, "paso": "any", "unidad": "g"},
            {"id": "tab", "etiqueta": "Peso de cada tableta", "valor": 250, "min": 0, "paso": "any", "unidad": "g"},
        ],
        "calculo": r"""
var g = Number(v.g), tab = Number(v.tab);
if (!(g > 0)) return "Escribe cuántos gramos de turrón quieres hacer.";
var duro = v.tipo === "duro";
var base = duro ? { alm: 500, miel: 125, az: 125, clara: 33 } : { alm: 500, miel: 150, az: 100, clara: 33 };
var bruto = base.alm + base.miel + base.az + base.clara, final = bruto * 0.95, k = g / final;
var claras = base.clara * k / 33;
var r = [[duro ? "Almendra marcona tostada, entera y pelada (g)" : "Almendra marcona tostada y pelada, para moler (g)", base.alm * k, "int"],
  ["Miel (g)", base.miel * k, "int"], ["Azúcar (g)", base.az * k, "int"],
  ["Claras de huevo", (Math.round(claras * 2) / 2).toString().replace(".", ",") + " (unos " + Math.round(base.clara * k) + " g)", "texto"]];
if (duro) r.push(["Obleas", "Para la base y la tapa de cada tableta: " + Math.max(2, 2 * Math.ceil(g / (tab > 0 ? tab : 250))) + " rectángulos", "texto"]);
else r.push(["Para aromatizar", "Ralladura de " + Math.max(1, Math.round(k)) + " limón y una pizca de canela (opcional)", "texto"]);
r.push(["Peso de los ingredientes (g)", bruto * k, "int"], ["Almendra sobre el total", Math.round(base.alm / bruto * 100) + " %", "texto"]);
if (tab > 0) r.push(["Tabletas", g / tab, "num"]);
r.push(["Punto del almíbar", duro ? "Miel y azúcar hasta unos 140-145 °C (caramelo duro), luego la clara montada a punto de nieve y la almendra" : "Miel y azúcar unos minutos hasta que espese; se mezcla con la almendra molida y la clara y se cuece a fuego suave 10-15 minutos", "texto"]);
return r;
""",
        "explicacion": """
<h2>La receta base</h2>
<p>La calculadora parte de estas proporciones caseras, que se escalan a la cantidad que pongas:</p>
<ul>
<li><strong>Turrón duro</strong>: 500 g de almendra tostada entera, 125 g de miel, 125 g de azúcar y 1 clara de huevo, entre dos obleas.</li>
<li><strong>Turrón blando</strong>: 500 g de almendra tostada y molida hasta hacer pasta, 150 g de miel, 100 g de azúcar y 1 clara, con un toque de limón y canela.</li>
</ul>
<p>Al cocer se evapora parte del agua de la miel y de la clara, así que el turrón final pesa algo menos que los ingredientes. Se cuenta un 5 % de pérdida:</p>
<code class="formula">factor = turrón que quieres ÷ (peso de los ingredientes de la receta base × 0,95)</code>
<h2>Ejemplo</h2>
<p>Para 750 g de turrón duro: los ingredientes base suman 783 g, que dan unos 744 g. El factor es 750 ÷ 744 = 1,01, así que hacen falta 504 g de almendra, 126 g de miel, 126 g de azúcar y una clara.</p>
<h2>Consejos</h2>
<ul>
<li>Usa almendra marcona, que es más dulce y grasa, y tuéstala antes al horno a 180 °C unos 10 minutos.</li>
<li>Para el duro necesitas un termómetro de cocina: si el almíbar no llega a unos 140 °C, el turrón queda chicloso; si se pasa, amarga.</li>
<li>El blando se prensa en un molde con papel y se deja reposar al menos un día antes de cortarlo.</li>
</ul>
""",
        "faq": [
            ("¿Puedo hacer el turrón sin clara de huevo?", "El blando sí: sale algo más denso. En el duro la clara es la que le da la textura más ligera y blanca."),
            ("¿Cuánto dura el turrón casero?", "Bien envuelto en film o papel de aluminio y en un lugar fresco y seco, el duro aguanta varias semanas y el blando, unas dos o tres semanas."),
            ("¿Qué hago si el turrón duro me ha quedado blando?", "Normalmente el almíbar no llegó a la temperatura suficiente. Se puede volver a fundir a fuego suave y cocer unos minutos más."),
        ],
        "relacionadas": ["temperatura-caramelo-azucar", "escalar-receta", "calorias-receta", "cambiar-molde-receta"],
    },
    {
        "slug": "roscon-de-reyes-masa",
        "titulo": "Cantidades para el roscón de Reyes según los comensales",
        "titulo_seo": "Roscón de Reyes casero: cantidades de harina, huevos y levadura por personas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, los huevos, la mantequilla, el azúcar y la levadura del roscón de Reyes casero según las personas o los roscones.",
        "palabras": ["roscon de reyes casero", "cantidades roscon de reyes", "receta roscon de reyes", "masa roscon de reyes", "roscon para 10 personas", "levadura roscon"],
        "intro": "Pon para cuántas personas es y qué levadura usas. Cuenta unos 60 g de harina por persona: un roscón mediano de 500 g de harina da para 8 o 10.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 10, "min": 1, "paso": 1},
            {"id": "n", "etiqueta": "Número de roscones", "valor": 1, "min": 1, "paso": 1},
            {"id": "lev", "etiqueta": "Levadura", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Fresca de panadería"), ("seca", "Seca de panadería (en sobres)")]},
        ],
        "calculo": r"""
var p = Number(v.p), n = Math.max(1, Math.round(Number(v.n)) || 1);
if (!(p >= 1)) return "Escribe para cuántas personas es.";
var h = Math.round(p * 60 / 10) * 10, k = h / 500;
var hue = 2 * k, pm = h + 140 * k + 100 * k + 100 * k + 55 * hue + (v.lev === "seca" ? 8 : 25) * k + 30 * k + 5 * k;
var r = [["Harina de fuerza (g)", h, "int"], ["Leche entera (ml)", 140 * k, "int"], ["Azúcar (g)", 100 * k, "int"],
  ["Mantequilla blanda (g)", 100 * k, "int"],
  ["Huevos (M)", (Math.round(hue * 2) / 2).toString().replace(".", ",") + " para la masa + 1 para pintar", "texto"],
  [v.lev === "seca" ? "Levadura seca de panadería (g)" : "Levadura fresca de panadería (g)", (v.lev === "seca" ? 8 : 25) * k, "num"],
  ["Agua de azahar (ml)", 30 * k, "int"], ["Sal (g)", 5 * k, "num"],
  ["Ralladura", "De " + Math.max(1, Math.round(k)) + " naranja y " + Math.max(1, Math.round(k)) + " limón (solo la parte de color)", "texto"],
  ["Para decorar", "Unos " + Math.round(80 * k / 10) * 10 + " g de fruta escarchada, almendra laminada y azúcar humedecido con unas gotas de agua", "texto"],
  ["Peso de la masa (g)", pm, "int"]];
if (n > 1) r.push(["Masa de cada roscón (g)", pm / n, "int"]);
r.push(["Diámetro aproximado al hornear", Math.round(28 * Math.sqrt(k / n)) + " cm por roscón", "texto"],
  ["Tiempos", "Primer levado hasta que doble (1,5-3 h), formar el roscón, segundo levado (1-2 h) y horno a 180 °C unos " + (k / n > 1.3 ? "25-30" : "18-22") + " minutos", "texto"]);
return r;
""",
        "explicacion": """
<h2>La receta base</h2>
<p>Para un roscón mediano, de 8 a 10 raciones, la calculadora parte de:</p>
<ul>
<li>500 g de harina de fuerza</li>
<li>140 ml de leche, 100 g de azúcar, 100 g de mantequilla y 2 huevos</li>
<li>25 g de levadura fresca (u 8 g de seca de panadería)</li>
<li>30 ml de agua de azahar, 5 g de sal y la ralladura de una naranja y un limón</li>
</ul>
<p>Se cuentan unos 60 g de harina por persona, redondeados a la decena, y el resto de ingredientes se escala en la misma proporción:</p>
<code class="formula">factor = harina ÷ 500 · ingrediente = cantidad base × factor</code>
<h2>Ejemplo</h2>
<p>Para 14 personas: 14 × 60 = 840 g de harina. El factor es 840 ÷ 500 = 1,68, así que hacen falta 235 ml de leche, 168 g de azúcar, 168 g de mantequilla, unos 3,5 huevos y 42 g de levadura fresca.</p>
<h2>Cómo se hace</h2>
<p>Se amasan todos los ingredientes (la mantequilla al final) hasta tener una masa fina y elástica, que se deja levar tapada hasta que doble su volumen. Después se forma una bola, se hace un agujero en el centro y se estira hasta formar el aro. Se deja levar otra vez, se pinta con huevo batido, se decora y se hornea a 180 °C hasta que esté dorado.</p>
<p>Las masas dulces con mucha mantequilla y azúcar levan despacio: si la cocina está fría, los tiempos pueden alargarse bastante.</p>
""",
        "faq": [
            ("¿Puedo hacer la masa la noche anterior?", "Sí. Haz el primer levado en la nevera toda la noche, tapada: al día siguiente déjala atemperar, forma el roscón y sigue con el segundo levado."),
            ("¿Cómo lo relleno de nata?", "Espera a que esté totalmente frío, córtalo por la mitad en horizontal y rellénalo con nata montada justo antes de servirlo. Cuenta unos 50 ml de nata para montar por persona."),
            ("¿Por qué mi roscón queda seco?", "Suele ser por pasarse de horno o de harina. Sácalo en cuanto esté dorado y, si la masa está pegajosa, amasa más en vez de añadir harina."),
        ],
        "relacionadas": ["levadura-fresca-seca", "fermentacion-masa-tiempo", "escalar-receta", "cambiar-molde-receta"],
    },
    {
        "slug": "cerveza-casera-densidad",
        "titulo": "Grados de una cerveza casera según la densidad",
        "titulo_seo": "Calcular el alcohol de la cerveza casera con la densidad inicial y final",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los grados de alcohol de una cerveza casera con la densidad inicial y final (o grados Plato), la atenuación y el azúcar para carbonatar.",
        "palabras": ["grados cerveza casera", "calcular alcohol cerveza", "densidad inicial y final", "abv cerveza", "og fg", "grados plato a densidad", "azucar carbonatacion cerveza", "priming cerveza"],
        "intro": "Mide la densidad del mosto antes de añadir la levadura (inicial) y al terminar la fermentación (final) con el densímetro o el refractómetro corregido.",
        "campos": [
            {"id": "u", "etiqueta": "Unidad de medida", "tipo": "opciones", "valor": "sg",
             "opciones": [("sg", "Densidad (1,050)"), ("p", "Grados Plato (°P)")]},
            {"id": "og", "etiqueta": "Densidad inicial", "valor": 1.05, "min": 0, "paso": "any",
             "segun": {"u": {"p": "Grados Plato iniciales"}}},
            {"id": "fg", "etiqueta": "Densidad final", "valor": 1.01, "min": 0, "paso": "any",
             "segun": {"u": {"p": "Grados Plato finales"}}},
            {"id": "l", "etiqueta": "Litros a embotellar", "valor": 20, "min": 0, "paso": "any", "unidad": "l"},
            {"id": "t", "etiqueta": "Temperatura más alta de la fermentación", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "co2", "etiqueta": "Carbonatación que quieres", "tipo": "opciones", "valor": "2.4",
             "opciones": [("1.8", "Baja, estilo inglés (1,8 vol)"), ("2.4", "Normal, lager o pale ale (2,4 vol)"), ("3", "Alta, trigo o belga (3 vol)")]},
        ],
        "calculo": r"""
var a = Number(v.og), b = Number(v.fg);
var pSg = function (p) { return 1 + p / (258.6 - (p / 258.2) * 227.1); };
var og = v.u === "p" ? pSg(a) : a, fg = v.u === "p" ? pSg(b) : b;
if (v.u !== "p" && (a > 1.2 || b > 1.2)) return "Escribe la densidad como 1,050 (no 1050). Si tienes grados Plato, cambia la unidad.";
if (!(og > 1 && fg > 0.98)) return "La densidad inicial tiene que ser mayor que 1,000 y la final, mayor que 0,980.";
if (fg >= og) return "La densidad final tiene que ser menor que la inicial.";
var abv = 76.08 * (og - fg) / (1.775 - og) * (fg / 0.794), simple = (og - fg) * 131.25;
var r = [["Grados de alcohol (% vol)", abv, "num"], ["Con la fórmula simple (OG − FG) × 131,25", simple, "num"],
  ["Atenuación aparente", Math.round((og - fg) / (og - 1) * 100) + " %", "texto"]];
if (v.u === "p") r.push(["Densidades equivalentes", og.toFixed(3).replace(".", ",") + " → " + fg.toFixed(3).replace(".", ","), "texto"]);
var l = Number(v.l), tf = Number(v.t) * 9 / 5 + 32, res = 3.0378 - 0.050062 * tf + 0.00026555 * tf * tf;
var falta = Number(v.co2) - res;
if (l > 0) {
  if (falta > 0) r.push(["Azúcar blanco para carbonatar (g)", falta * 4 * l, "int"], ["Por litro (g)", falta * 4, "num"], ["Dextrosa en su lugar (g)", falta * 4 * l * 1.1, "int"]);
  else r.push(["Azúcar para carbonatar", "No hace falta: la cerveza ya tiene ese CO₂ disuelto", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula el alcohol</h2>
<p>Durante la fermentación la levadura convierte los azúcares del mosto en alcohol y CO₂, y el líquido pierde densidad. Cuanto más baja la densidad, más alcohol. La fórmula más usada en casa es la simple:</p>
<code class="formula">% alcohol ≈ (densidad inicial − densidad final) × 131,25</code>
<p>Es buena para cervezas normales, pero se queda corta en las fuertes. La calculadora da como resultado principal una fórmula más precisa:</p>
<code class="formula">% alcohol = 76,08 × (DI − DF) ÷ (1,775 − DI) × (DF ÷ 0,794)</code>
<p>Ejemplo: de 1,050 a 1,010 la simple da 5,25 % y la precisa, 5,34 %. La <strong>atenuación aparente</strong> es la parte del azúcar que se ha fermentado: (1,050 − 1,010) ÷ 0,050 = 80 %.</p>
<h2>Grados Plato</h2>
<p>Los refractómetros y muchas recetas usan grados Plato (°P), el porcentaje de azúcar en peso. Se pasan a densidad con DE = 1 + P ÷ (258,6 − (P ÷ 258,2) × 227,1); 12 °P son unos 1,048. Ojo: con el refractómetro, la lectura final está falseada por el alcohol y hay que corregirla antes.</p>
<h2>Azúcar para carbonatar</h2>
<p>Al terminar, la cerveza ya tiene algo de CO₂ disuelto, más cuanto más fría ha fermentado. Se calcula lo que falta hasta la carbonatación que quieres y se añaden unos 4 g de azúcar por litro y por volumen de CO₂ que falta (un 10 % más si es dextrosa). Con 20 litros que fermentaron a 20 °C y 2,4 volúmenes, salen unos 123 g de azúcar.</p>
""",
        "faq": [
            ("¿Qué densidad final es normal?", "Depende del estilo y de la levadura, pero suele quedar entre 1,008 y 1,014. Si no baja durante varios días seguidos, la fermentación ha terminado."),
            ("¿Puedo embotellar antes de que termine de fermentar?", "No. Si queda azúcar sin fermentar y además añades el de carbonatar, se genera demasiado CO₂ y las botellas pueden reventar. Comprueba que la densidad no cambia en 2 o 3 días."),
            ("¿Hace falta corregir la densidad por la temperatura?", "Sí, si mides lejos de la temperatura de calibración del densímetro (normalmente 20 °C). Enfría la muestra o aplica la corrección del fabricante."),
        ],
        "relacionadas": ["licor-casero-graduacion", "grados-brix-densidad", "alcohol-en-sangre", "fermentacion-masa-tiempo"],
    },
    {
        "slug": "coccion-altitud",
        "titulo": "Calculadora de cocción en altura: a qué temperatura hierve el agua",
        "titulo_seo": "Temperatura de ebullición del agua según la altitud y tiempo de cocción",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula a cuántos grados hierve el agua según la altitud y cuánto más tarda en cocerse la pasta, el arroz, las legumbres o los huevos en la montaña.",
        "palabras": ["temperatura ebullicion agua altitud", "a que temperatura hierve el agua en la montaña", "cocinar en altura", "tiempo coccion altitud", "punto de ebullicion altura", "cocer pasta en altura"],
        "intro": "Pon la altitud del lugar donde cocinas y el tiempo de cocción que indica la receta o el paquete (pensado para el nivel del mar). Sirve para todo lo que se cuece en agua hirviendo.",
        "campos": [
            {"id": "h", "etiqueta": "Altitud", "valor": 2000, "paso": "any", "min": 0, "max": 8848, "unidad": "m"},
            {"id": "t", "etiqueta": "Tiempo de cocción al nivel del mar", "valor": 10, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (isNaN(v.h) || v.h < 0 || v.h > 8848) return "Pon la altitud en metros (de 0 a 8.848).";
if (!(v.t > 0)) return "Pon el tiempo de cocción de la receta en minutos.";
var P = Math.pow(1 - 0.0065 * v.h / 288.15, 5.25588);
var Tb = 1 / (1 / 373.15 - 8.314 * Math.log(P) / 40660) - 273.15;
var f = Math.pow(2, (100 - Tb) / 10), t2 = v.t * f;
return [["El agua hierve a (°C)", Tb, "num"], ["Tiempo de cocción ajustado (min)", t2, "num"],
        ["Minutos de más", t2 - v.t, "num"], ["Presión del aire (hPa)", P * 1013.25, "num"]];
""",
        "explicacion": """
<h2>Por qué el agua hierve antes en la montaña</h2>
<p>El agua hierve cuando la presión de su vapor iguala la del aire. Arriba hay menos presión (la calculamos con la atmósfera estándar) y el agua hierve a menos temperatura, según la ecuación de Clausius-Clapeyron:</p>
<code class="formula">1 / T<sub>eb</sub> = 1 / 373,15 − (R / ΔH) · ln(P / P<sub>0</sub>)</code>
<p>con R = 8,314 J/(mol·K) y ΔH = 40.660 J/mol, el calor de vaporización del agua. Sale aproximadamente 1 °C menos por cada 300 m.</p>
<h2>El tiempo de cocción</h2>
<p>Como el agua está menos caliente, los alimentos se cuecen más despacio. Para estimar cuánto, usamos una regla habitual en química de alimentos: la velocidad de cocción se reduce a la mitad por cada 10 °C menos (tiempo × 2<sup>(100 − T)/10</sup>). Es una aproximación: compruébalo probando el alimento.</p>
<h2>Ejemplo</h2>
<p>A 2.000 m, la presión es de unos 795 hPa y el agua hierve a <strong>93,2 °C</strong>. Una pasta de 10 minutos necesitará unos 16.</p>
<p>Subir el fuego no sirve: el agua no pasa de su punto de ebullición. Lo que sí funciona es tapar la olla y, para legumbres o carnes, usar olla exprés, que vuelve a subir la temperatura por encima de 100 °C.</p>
""",
        "faq": [
            ("¿A qué temperatura hierve el agua en el Everest?", "A unos 70 °C (según la presión del día, entre 69 y 72 °C). Por eso allí es casi imposible cocer un huevo duro o unas legumbres sin olla a presión."),
            ("¿Afecta a los bizcochos y al pan?", "Sí, pero de otra forma: en altura la masa sube más rápido y se seca antes. Se suele reducir algo la levadura y el azúcar, añadir un poco de líquido y subir el horno unos 10-15 °C."),
            ("¿Y a la olla exprés?", "También pierde algo de temperatura en altura, pero sigue cociendo por encima de 100 °C. Basta con alargar el tiempo un poco, en torno a un 5 % por cada 300 m por encima de 600 m, según indican muchos fabricantes."),
        ],
        "relacionadas": ["olla-express-tiempos", "coccion-legumbres", "arroz-agua-proporcion", "presion-atmosferica-altitud"],
    },
    {
        "slug": "rendimiento-fritura-aceite",
        "titulo": "Calculadora de aceite para freír: cuántas veces reutilizarlo y cuánto poner",
        "titulo_seo": "¿Cuántas veces se puede reutilizar el aceite de freír? Cantidad y coste por fritura",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántas veces puedes reutilizar el aceite de la freidora según el aceite y lo que fríes, cuánta comida cabe por tanda y lo que cuesta cada fritura.",
        "palabras": ["cuantas veces se puede reutilizar el aceite", "reutilizar aceite freidora", "cuanto aceite lleva una freidora", "aceite de oliva o girasol para freir", "coste aceite fritura", "cada cuanto cambiar aceite freidora"],
        "intro": "Elige el aceite y lo que vas a freír, y pon los litros que lleva tu freidora o tu sartén honda, el precio del litro y cuánta comida quieres freír.",
        "campos": [
            {"id": "ac", "etiqueta": "Tipo de aceite", "tipo": "opciones", "valor": "5",
             "opciones": [("5", "Oliva (virgen extra, virgen o refinado)"), ("4", "Girasol alto oleico"), ("2", "Girasol normal o semillas")]},
            {"id": "al", "etiqueta": "Qué vas a freír", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Patatas o verduras sin rebozar"), ("0.7", "Carne o pollo, croquetas, rebozados"), ("0.5", "Pescado o empanados con mucho pan rallado")]},
            {"id": "l", "etiqueta": "Aceite de la freidora", "valor": 3, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "p", "etiqueta": "Precio del aceite", "valor": 4.5, "paso": "any", "min": 0, "unidad": "€/litro"},
            {"id": "g", "etiqueta": "Comida a freír", "valor": 800, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.l > 0)) return "Pon los litros de aceite de la freidora.";
var usos = Math.max(1, Math.round(Number(v.ac) * Number(v.al)));
var maxT = v.l * 150, tandas = v.g > 0 ? Math.ceil(v.g / maxT) : 0;
var coste = v.p > 0 ? v.l * v.p : 0;
return [["Veces que puedes usarlo (aprox.)", usos, "int"], ["Comida por tanda, como máximo (g)", maxT, "num"],
        ["Tandas para freír lo que quieres", tandas, "int"], ["Coste del aceite", coste, "eur"],
        ["Coste del aceite por fritura", coste / usos, "eur"],
        ["Aceite que se gasta cada vez (absorbido), aprox. (ml)", v.g * 0.1, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada fritura oxida el aceite y le deja restos y agua de los alimentos. Cuánto aguanta depende sobre todo de dos cosas:</p>
<ul>
<li><strong>El aceite</strong>: el de oliva y el de girasol alto oleico resisten mucho mejor el calor que el girasol normal o el de semillas, por su grasa monoinsaturada y sus antioxidantes. Tomamos como referencia unos 5 usos para el de oliva, 4 para el alto oleico y 2 para el de semillas.</li>
<li><strong>Lo que fríes</strong>: el pan rallado, la harina y el pescado sueltan restos y sabor, y lo degradan antes. Por eso se multiplica por 0,7 o 0,5.</li>
</ul>
<p>Para que el aceite no se enfríe al echar la comida, conviene no pasar de unos <strong>150 g de comida por litro</strong> en cada tanda. Y la comida absorbe en torno a un 5-15 % de su peso en aceite, más los rebozados.</p>
<h2>Ejemplo</h2>
<p>Una freidora con 3 litros de aceite de oliva a 4,50 €/l para patatas: unos 5 usos, hasta 450 g por tanda y 13,50 € de aceite, que salen a 2,70 € por fritura. Para 800 g de patatas, 2 tandas.</p>
<h2>Cuándo tirar el aceite</h2>
<p>Las cifras son orientativas. Cámbialo antes si echa humo a la temperatura normal, se ha oscurecido mucho, hace espuma, se ha vuelto espeso o huele y sabe a rancio. Fríe a 160-180 °C, sin pasar de los 180 °C, y fíltralo en frío después de cada uso.</p>
""",
        "faq": [
            ("¿Es mejor freír con aceite de oliva?", "Para reutilizar, sí: es el que mejor aguanta el calor. El de girasol alto oleico es una alternativa más barata que también resiste bien."),
            ("¿Se puede mezclar aceite nuevo con el usado?", "Se puede rellenar lo que se ha gastado, pero el aceite viejo acelera la degradación del nuevo. Si el usado ya está oscuro o huele, cámbialo entero."),
            ("¿Cómo se tira el aceite usado?", "Nunca por el fregadero: guárdalo frío en una botella cerrada y llévalo a un punto limpio o a un contenedor de aceite usado."),
        ],
        "relacionadas": ["freidora-de-aire", "mantequilla-aceite", "calorias-receta"],
    },
    {
        "slug": "coste-receta-racion",
        "titulo": "Calculadora del coste de una receta y precio por ración",
        "titulo_seo": "Escandallo de una receta: coste por ración y precio de venta",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto cuesta una receta y cada ración a partir del precio de cada ingrediente y la parte que usas, y el precio de venta según el food cost.",
        "palabras": ["coste de una receta", "precio por racion", "escandallo receta", "calcular coste plato", "food cost", "cuanto cuesta hacer una receta", "precio de venta de un plato"],
        "intro": "En cada ingrediente escribe tres números: lo que pagaste por el paquete, lo que trae el paquete y lo que usas en la receta, en la misma unidad (gramos, mililitros o unidades). Por ejemplo, «1,10 500 400» es un paquete de 500 g a 1,10 € del que usas 400 g. Deja vacíos los que sobren.",
        "campos": [
            {"id": "i1", "etiqueta": "Ingrediente 1 (precio, paquete, cantidad usada)", "tipo": "texto", "valor": "1,10 500 400", "ejemplo": "1,10 500 400"},
            {"id": "i2", "etiqueta": "Ingrediente 2 (precio, paquete, cantidad usada)", "tipo": "texto", "valor": "0,95 800 400", "ejemplo": "0,95 800 400"},
            {"id": "i3", "etiqueta": "Ingrediente 3 (precio, paquete, cantidad usada)", "tipo": "texto", "valor": "5,50 500 500", "ejemplo": "5,50 500 500"},
            {"id": "i4", "etiqueta": "Ingrediente 4 (precio, paquete, cantidad usada)", "tipo": "texto", "valor": "1,50 1000 150", "ejemplo": "1,50 1000 150"},
            {"id": "i5", "etiqueta": "Ingrediente 5 (precio, paquete, cantidad usada)", "tipo": "texto", "valor": "2,20 200 50", "ejemplo": "2,20 200 50"},
            {"id": "i6", "etiqueta": "Ingrediente 6 (precio, paquete, cantidad usada)", "tipo": "texto", "valor": "", "ejemplo": "3 12 2"},
            {"id": "ex", "etiqueta": "Extra por aceite, sal, especias y energía", "valor": 10, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "r", "etiqueta": "Raciones que salen", "valor": 4, "paso": "any", "min": 0},
            {"id": "fc", "etiqueta": "Food cost objetivo (para precio de venta)", "valor": 30, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "ayuda": "Parte del precio de venta que se va en ingredientes. En restauración suele estar entre el 25 % y el 35 %. Pon 0 si no vendes."},
        ],
        "calculo": r"""
var ids = ["i1", "i2", "i3", "i4", "i5", "i6"], tot = 0, n = 0, res = [];
for (var k = 0; k < ids.length; k++) {
  var s = String(v[ids[k]] || "").trim();
  if (!s) continue;
  var nums = (s.match(/\d+(?:[.,]\d+)?/g) || []).map(function (x) { return Number(x.replace(",", ".")); });
  if (nums.length < 3 || !(nums[1] > 0)) return "En el ingrediente " + (k + 1) + " escribe tres números: precio, cantidad del paquete y cantidad usada.";
  var c = nums[0] * nums[2] / nums[1]; tot += c; n++;
  res.push(["Coste del ingrediente " + (k + 1), c, "eur"]);
}
if (!n) return "Escribe al menos un ingrediente.";
if (!(v.r > 0)) return "Pon cuántas raciones salen.";
var ex = v.ex > 0 ? v.ex : 0, total = tot * (1 + ex / 100), rac = total / v.r;
var out = [["Coste por ración", rac, "eur"], ["Coste total de la receta", total, "eur"]];
if (v.fc > 0 && v.fc < 100) out.push(["Precio de venta por ración (sin IVA)", rac / (v.fc / 100), "eur"]);
return out.concat(res);
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>De cada ingrediente solo cuenta la parte que usas: el precio del paquete multiplicado por la fracción que gastas. Después se suma un porcentaje para lo que es difícil de medir (aceite, sal, especias, gas o luz) y se divide entre las raciones:</p>
<code class="formula">coste ingrediente = precio · cantidad usada / cantidad del paquete<br>coste por ración = suma · (1 + extra) / raciones</code>
<p>Si vendes el plato, el precio de venta sale de dividir el coste de la ración entre el <em>food cost</em>, la parte del precio que se va en materia prima.</p>
<h2>Ejemplo</h2>
<p>Unos macarrones para 4: pasta 1,10 · 400/500 = 0,88 €; tomate 0,95 · 400/800 = 0,48 €; carne 5,50 €; cebolla 1,50 · 150/1.000 = 0,23 €; queso 2,20 · 50/200 = 0,55 €. Suman 7,63 €, y con un 10 % de extra, 8,39 €: <strong>2,10 € por ración</strong>. Con un food cost del 30 %, se vendería a unos 6,99 € sin IVA.</p>
""",
        "faq": [
            ("¿Qué es un escandallo?", "Es la ficha de coste de un plato en hostelería: lista cada ingrediente, su cantidad, su precio y lo que pesa después de limpiarlo, para saber cuánto cuesta cada ración."),
            ("¿Y la merma de limpiar el pescado o pelar la fruta?", "Pon como cantidad usada el peso que compras, no el que queda limpio. Si pagaste 1 kg de pescado y aprovechas 600 g, la cantidad usada es 1.000 g."),
            ("¿El precio de venta lleva IVA?", "No. Al precio que sale hay que sumarle el IVA de hostelería que corresponda para obtener el precio de carta."),
        ],
        "relacionadas": ["escalar-receta", "calorias-receta", "cantidad-paella-personas"],
    },
    {
        "slug": "alcohol-residual-coccion",
        "titulo": "Cuánto alcohol queda al cocinar con vino o licor",
        "titulo_seo": "¿Se evapora el alcohol al cocinar? Calcula cuánto queda en un guiso o postre",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto alcohol queda en un guiso, salsa o postre según el vino o licor, cómo se cocina y cuánto tiempo, con los factores de retención del USDA.",
        "palabras": ["se evapora el alcohol al cocinar", "cuanto alcohol queda en un guiso", "alcohol al flambear", "vino en la comida niños", "alcohol residual coccion", "cocinar con vino embarazada"],
        "intro": "Pon cuánto vino, cerveza o licor lleva la receta, su graduación, cómo se cocina y durante cuánto tiempo. Si añades las raciones, verás cuánto alcohol le toca a cada plato.",
        "campos": [
            {"id": "ml", "etiqueta": "Cantidad de bebida en la receta", "valor": 250, "paso": "any", "min": 0, "unidad": "ml"},
            {"id": "gr", "etiqueta": "Graduación de la bebida", "valor": 13, "paso": "any", "min": 0, "max": 100, "unidad": "% vol"},
            {"id": "met", "etiqueta": "Cómo se cocina", "tipo": "opciones", "valor": "guiso",
             "opciones": [("guiso", "Guisado, cocido u horneado mezclado con la comida"), ("hervir", "Se añade a un líquido hirviendo y se aparta del fuego"), ("flambe", "Flambeado"), ("frio", "Sin calor (macerado o reposado una noche)"), ("horno", "Horneado 25 minutos sin mezclar (por ejemplo, un bizcocho borracho)")]},
            {"id": "min", "etiqueta": "Tiempo de cocción", "valor": 60, "paso": "any", "min": 0, "unidad": "min",
             "segun": {"met": {"guiso": "Tiempo de cocción", "hervir": None, "flambe": None, "frio": None, "horno": None}}},
            {"id": "rac", "etiqueta": "Raciones", "valor": 4, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.ml > 0)) return "Pon cuántos mililitros de bebida lleva la receta.";
if (!(v.gr > 0) || v.gr > 100) return "Pon la graduación de la bebida (en % vol).";
if (!(v.rac >= 1)) return "Pon cuántas raciones salen.";
var ret;
if (v.met === "guiso") {
  if (!(v.min > 0)) return "Pon cuántos minutos se cocina.";
  var pts = [[0, 85], [15, 40], [30, 35], [60, 25], [90, 20], [120, 10], [150, 5]];
  ret = 5;
  for (var i = 1; i < pts.length; i++) {
    if (v.min <= pts[i][0]) { var a = pts[i - 1], b = pts[i]; ret = a[1] + (b[1] - a[1]) * (v.min - a[0]) / (b[0] - a[0]); break; }
  }
} else ret = {hervir: 85, flambe: 75, frio: 70, horno: 45}[v.met];
if (!ret) return "Elige cómo se cocina.";
var mlAlc = v.ml * v.gr / 100, queda = mlAlc * ret / 100, g = queda * 0.789;
return [["Alcohol que queda (g)", g, "num"], ["Por ración (g)", g / v.rac, "num"],
        ["Porcentaje que queda", ret, "pct"], ["Alcohol al empezar (g)", mlAlc * 0.789, "num"],
        ["Por ración, en cañas de cerveza (200 ml al 5 %)", (g / v.rac) / (200 * 0.05 * 0.789), "num"]];
""",
        "explicacion": """
<h2>¿El alcohol se evapora del todo al cocinar?</h2>
<p>No. El alcohol hierve antes que el agua, pero al estar mezclado con ella y con la comida se va poco a poco. Según la tabla de factores de retención de nutrientes del Departamento de Agricultura de Estados Unidos (USDA, versión 6 de 2007), esto es lo que queda del alcohol inicial:</p>
<ul>
<li>Añadido a un líquido hirviendo y apartado del fuego: 85 %.</li>
<li>Flambeado: 75 %.</li>
<li>Sin calor, reposado una noche: 70 %.</li>
<li>Horneado 25 minutos sin mezclar con la masa: 45 %.</li>
<li>Horneado o cocido a fuego lento mezclado con la comida: 40 % a los 15 minutos, 35 % a los 30, 25 % a la hora, 20 % a la hora y media, 10 % a las 2 horas y 5 % a las 2 horas y media.</li>
</ul>
<p>Para tiempos intermedios, la calculadora interpola entre esos puntos. Por debajo de 15 minutos parte del 85 % (sin cocción), una estimación prudente.</p>
<h2>Fórmula</h2>
<code class="formula">alcohol inicial (g) = ml · graduación / 100 · 0,789<br>alcohol que queda = alcohol inicial · % de retención</code>
<h2>Ejemplo</h2>
<p>Un guiso con 250 ml de vino de 13 % cocido una hora: 250 · 0,13 = 32,5 ml de alcohol, 25,6 g. Queda el 25 %: <strong>6,4 g</strong>, 1,6 g por ración si salen 4. Una caña de 200 ml de cerveza al 5 % tiene unos 7,9 g.</p>
""",
        "faq": [
            ("¿Pueden comerlo los niños o una embarazada?", "Las autoridades sanitarias recomiendan cero alcohol en el embarazo y en los niños. Aunque la cantidad por ración sea pequeña, si quieres evitarlo del todo, sustituye el vino por caldo con un chorrito de vinagre o zumo de uva."),
            ("¿Por qué influye tanto el tamaño de la olla?", "Una cazuela ancha y destapada evapora más que una olla estrecha y tapada. Los porcentajes del USDA son medias: con tapa quedará algo más."),
            ("¿Flambear quita el alcohol?", "Solo una parte: la llama se apaga mucho antes de que se queme todo. Según el USDA queda en torno al 75 %."),
        ],
        "relacionadas": ["alcohol-en-sangre", "licor-casero-graduacion", "escalar-receta"],
    },
    {
        "slug": "ganache-proporciones",
        "titulo": "Calculadora de ganache: chocolate y nata según el uso",
        "titulo_seo": "Proporciones de ganache: cuánto chocolate y nata para cubrir, rellenar o hacer trufas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los gramos de chocolate y nata para una ganache de cobertura, relleno, trufas o montada, con chocolate negro, con leche o blanco.",
        "palabras": ["proporcion ganache", "ganache chocolate nata", "ganache para cubrir tarta", "ganache montada proporciones", "trufas chocolate nata cantidad", "ganache chocolate blanco"],
        "intro": "Elige el tipo de chocolate, para qué quieres la ganache y cuántos gramos necesitas en total. Las proporciones son en peso.",
        "campos": [
            {"id": "total", "etiqueta": "Ganache que necesitas", "valor": 500, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "uso", "etiqueta": "Para qué es", "tipo": "opciones", "valor": "cob",
             "opciones": [("cob", "Cobertura brillante o goteo (drip)"), ("rel", "Relleno de tarta o macarons"), ("tru", "Trufas o bombones"), ("mon", "Ganache montada")]},
            {"id": "choc", "etiqueta": "Chocolate", "tipo": "opciones", "valor": "negro",
             "opciones": [("negro", "Negro (50 % a 70 % de cacao)"), ("leche", "Con leche"), ("blanco", "Blanco")]},
        ],
        "calculo": r"""
if (!(v.total > 0)) return "Pon los gramos de ganache que necesitas.";
var base = {cob: 1, rel: 1.5, tru: 2, mon: 0.5}[v.uso], f = {negro: 1, leche: 1.5, blanco: 2}[v.choc];
if (!base || !f) return "Elige el uso y el tipo de chocolate.";
var r = base * f, choc = v.total * r / (r + 1), nata = v.total - choc;
var txt = (r >= 1 ? (Math.round(r * 100) / 100).toString().replace(".", ",") + " : 1" : "1 : " + (Math.round(100 / r) / 100).toString().replace(".", ","));
return [["Chocolate (g)", choc, "int"], ["Nata para montar, 35 % de grasa (g)", nata, "int"],
        ["Proporción chocolate : nata", txt, "texto"]];
""",
        "explicacion": """
<h2>Las proporciones</h2>
<p>La ganache es una emulsión de chocolate y nata. Cuanto más chocolate, más firme queda al enfriarse. Con chocolate negro, las proporciones de partida en peso son:</p>
<ul>
<li><strong>Cobertura o goteo</strong>: 1 : 1, fluida en templado y con brillo.</li>
<li><strong>Relleno</strong>: 1,5 : 1, se puede extender y aguanta el peso de las capas.</li>
<li><strong>Trufas</strong>: 2 : 1, firme para bolear con las manos.</li>
<li><strong>Montada</strong>: 1 : 2, se deja reposar en la nevera unas horas y se monta como una nata.</li>
</ul>
<p>El chocolate con leche y el blanco tienen menos manteca de cacao y sólidos de cacao, así que endurecen menos: se usa en torno a 1,5 veces más chocolate con leche y el doble de chocolate blanco que de negro para la misma textura.</p>
<code class="formula">chocolate = total · r / (r + 1) &nbsp;&nbsp; nata = total − chocolate</code>
<h2>Ejemplo</h2>
<p>500 g de ganache de cobertura con chocolate negro: 1 : 1, es decir, 250 g de chocolate y 250 g de nata. Con chocolate blanco la proporción pasa a 2 : 1: 333 g de chocolate y 167 g de nata.</p>
<h2>Cómo se hace</h2>
<p>Calienta la nata hasta que empiece a hervir, viértela sobre el chocolate troceado, espera un minuto y mezcla desde el centro hacia fuera hasta que quede lisa y brillante. Para cobertura, úsala templada (unos 30-35 °C); para relleno o trufas, déjala cristalizar unas horas.</p>
""",
        "faq": [
            ("¿Qué nata uso?", "Nata para montar de 35 % de materia grasa. Con nata de cocinar, más ligera, la ganache queda más blanda y puede cortarse."),
            ("¿Por qué se me ha cortado la ganache?", "Por exceso de temperatura o porque la proporción de grasa no casa. Añade una cucharada de nata o leche templada y bate con la batidora de brazo para volver a emulsionarla."),
            ("¿Las proporciones son exactas?", "Son un punto de partida. Cada chocolate tiene un porcentaje de cacao distinto: si queda blanda, añade chocolate; si queda dura, añade nata caliente."),
        ],
        "relacionadas": ["escalar-receta", "temperatura-caramelo-azucar", "turron-casero-proporciones"],
    },
    {
        "slug": "porcentaje-panadero",
        "titulo": "Calculadora de porcentajes de panadero",
        "titulo_seo": "Porcentaje de panadero: pasa tu receta de pan a porcentajes y escálala",
        "categoria": "cocina-y-recetas",
        "descripcion": "Pasa una receta de pan o pizza a porcentajes de panadero (hidratación, sal, levadura) y calcula las cantidades para otra cantidad de harina.",
        "palabras": ["porcentaje panadero", "porcentajes de panaderia", "formula panadero", "hidratacion sal levadura porcentaje", "receta pan en porcentajes", "escalar receta pan"],
        "intro": "Pon los gramos de cada ingrediente de tu receta. Todos se expresan como porcentaje del peso de la harina. Si pones otra cantidad de harina, verás la receta escalada.",
        "campos": [
            {"id": "h", "etiqueta": "Harina", "valor": 500, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "a", "etiqueta": "Agua (u otro líquido)", "valor": 350, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "s", "etiqueta": "Sal", "valor": 10, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "l", "etiqueta": "Levadura", "valor": 3, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "o", "etiqueta": "Otros (aceite, azúcar, mantequilla…)", "valor": 0, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "nh", "etiqueta": "Harina para la nueva receta", "valor": 1000, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.h > 0)) return "Pon los gramos de harina de la receta.";
if ([v.a, v.s, v.l, v.o].some(function (x) { return isNaN(x) || x < 0; })) return "Las cantidades no pueden ser negativas.";
var p = function (x) { return x / v.h * 100; }, k = v.nh > 0 ? v.nh / v.h : 1;
var g = function (x) { return String(Math.round(x * k * 10) / 10).replace(".", ","); };
var res = [["Hidratación (agua)", p(v.a), "pct"], ["Sal", p(v.s), "pct"], ["Levadura", p(v.l), "pct"]];
if (v.o > 0) res.push(["Otros", p(v.o), "pct"]);
res.push(["Porcentaje total de la fórmula", p(v.h + v.a + v.s + v.l + v.o), "pct"]);
res.push(["Peso de la masa (g)", v.h + v.a + v.s + v.l + v.o, "int"]);
if (v.nh > 0) res.push(["Nueva receta (g)", "harina " + g(v.h) + " · agua " + g(v.a) + " · sal " + g(v.s) + " · levadura " + g(v.l) + (v.o > 0 ? " · otros " + g(v.o) : ""), "texto"]);
return res;
""",
        "explicacion": """
<h2>Qué es el porcentaje de panadero</h2>
<p>En panadería, cada ingrediente se expresa como porcentaje del peso de la harina, que siempre vale 100 %. Así una receta se entiende de un vistazo y se escala a cualquier cantidad sin errores.</p>
<code class="formula">% ingrediente = gramos del ingrediente / gramos de harina · 100<br>gramos para la nueva receta = % · harina nueva / 100</code>
<p>Si usas varias harinas, súmalas: entre todas hacen el 100 %. La masa madre se reparte: su harina va con la harina y su agua, con el agua.</p>
<h2>Ejemplo</h2>
<p>500 g de harina, 350 g de agua, 10 g de sal y 3 g de levadura seca: 70 % de hidratación, 2 % de sal y 0,6 % de levadura. La fórmula suma 172,6 %. Para 1.000 g de harina: 700 g de agua, 20 g de sal y 6 g de levadura.</p>
<h2>Valores habituales</h2>
<ul>
<li>Sal: del 1,8 % al 2,2 %.</li>
<li>Levadura fresca: del 0,5 % al 3 % según el tiempo de fermentación; la seca, un tercio.</li>
<li>Hidratación: 55-62 % en pan de molde o bagels, 65-70 % en barra y pizza, 75-85 % en chapata o pan rústico de miga abierta.</li>
</ul>
""",
        "faq": [
            ("¿Por qué no suma 100 %?", "Porque la referencia es solo la harina. La suma de todos los porcentajes es mayor que 100 y sirve para calcular la harina a partir del peso de masa que quieres: harina = masa / suma · 100."),
            ("¿La leche o los huevos cuentan como agua?", "Cuentan como líquido, pero no del todo: la leche lleva un 87 % de agua y el huevo en torno a un 75 %. Para la hidratación real, suma solo esa parte."),
        ],
        "relacionadas": ["hidratacion-masa-pan", "masa-madre-proporciones", "masa-pizza-bolas", "levadura-fresca-seca"],
    },
    {
        "slug": "temperatura-agua-masa-pan",
        "titulo": "Calculadora de la temperatura del agua para la masa de pan",
        "titulo_seo": "Temperatura del agua para el pan: cómo conseguir la temperatura de masa deseada",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula a qué temperatura poner el agua del amasado para que la masa de pan o pizza salga a la temperatura deseada, con o sin masa madre o prefermento.",
        "palabras": ["temperatura del agua para el pan", "temperatura masa pan", "temperatura base pan", "agua fria amasado", "temperatura deseada de la masa", "friccion amasadora"],
        "intro": "Pon la temperatura que quieres que tenga la masa al terminar de amasar, la de la harina y la de la cocina. Si usas masa madre o un prefermento (poolish, biga), pon también su temperatura.",
        "campos": [
            {"id": "tdm", "etiqueta": "Temperatura deseada de la masa", "valor": 24, "paso": "any", "unidad": "°C", "ayuda": "La mayoría de panes, entre 23 y 26 °C."},
            {"id": "th", "etiqueta": "Temperatura de la harina", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "ta", "etiqueta": "Temperatura de la cocina", "valor": 22, "paso": "any", "unidad": "°C"},
            {"id": "fr", "etiqueta": "Calentamiento por el amasado (fricción)", "valor": 8, "paso": "any", "min": 0, "unidad": "°C",
             "ayuda": "Cuánto se calienta la masa al amasar. Orientativo: a mano, 2-4 °C; con amasadora, 6-12 °C. Mídelo una vez y ajústalo."},
            {"id": "pf", "etiqueta": "¿Lleva masa madre o prefermento?", "tipo": "opciones", "valor": "no",
             "opciones": [("no", "No (levadura directa)"), ("si", "Sí")]},
            {"id": "tp", "etiqueta": "Temperatura de la masa madre o el prefermento", "valor": 22, "paso": "any", "unidad": "°C",
             "segun": {"pf": {"no": None, "si": "Temperatura de la masa madre o el prefermento"}}},
        ],
        "calculo": r"""
if ([v.tdm, v.th, v.ta].some(function (x) { return isNaN(x); })) return "Pon las tres temperaturas.";
var fr = isNaN(v.fr) ? 0 : v.fr, agua, n;
if (v.pf === "si") { if (isNaN(v.tp)) return "Pon la temperatura de la masa madre."; n = 4; agua = 4 * v.tdm - v.th - v.ta - fr - v.tp; }
else { n = 3; agua = 3 * v.tdm - v.th - v.ta - fr; }
var nota = "Agua del grifo o templada.";
if (agua < 2) nota = "Muy fría: no llegarás solo con agua; enfría la harina en la nevera o usa parte del agua en hielo.";
else if (agua < 10) nota = "Agua de la nevera o con algún cubito de hielo.";
else if (agua > 45) nota = "Demasiado caliente para la levadura: mejor deja reposar más la masa o busca un sitio más cálido.";
else if (agua > 30) nota = "Agua tibia (la levadura empieza a sufrir por encima de 45-50 °C).";
return [["Temperatura del agua", agua, "num"], ["Cómo conseguirla", nota, "texto"], ["Temperatura base", n * v.tdm, "num"]].map(function (r, i) { if (i !== 1) r[0] += " (°C)"; return r; });
""",
        "explicacion": """
<h2>La fórmula de la temperatura base</h2>
<p>La masa sale a una temperatura que es, más o menos, la media de la temperatura de sus ingredientes y de la cocina, más lo que se calienta al amasar. Por eso los panaderos usan una «temperatura base»: la temperatura deseada multiplicada por el número de factores.</p>
<code class="formula">sin prefermento: agua = 3 · T<sub>masa</sub> − T<sub>harina</sub> − T<sub>ambiente</sub> − fricción<br>con masa madre o prefermento: agua = 4 · T<sub>masa</sub> − T<sub>harina</sub> − T<sub>ambiente</sub> − T<sub>prefermento</sub> − fricción</code>
<h2>Ejemplo</h2>
<p>Quieres una masa a 24 °C, la harina está a 20 °C, la cocina a 22 °C y la amasadora calienta 8 °C: agua = 72 − 20 − 22 − 8 = <strong>22 °C</strong>. Si además lleva masa madre a 22 °C: 96 − 20 − 22 − 22 − 8 = 24 °C.</p>
<h2>Cómo medir la fricción</h2>
<p>Haz una masa, apunta las temperaturas de harina, ambiente y agua, y mide la masa al terminar con un termómetro de pincho. La fricción es: 3 · T<sub>masa medida</sub> − T<sub>harina</sub> − T<sub>ambiente</sub> − T<sub>agua</sub>. Con tu amasadora y tu tiempo de amasado será siempre parecida.</p>
""",
        "faq": [
            ("¿Por qué importa la temperatura de la masa?", "Porque controla la velocidad de la fermentación. Un par de grados de más o de menos pueden adelantar o retrasar el levado casi una hora."),
            ("¿Qué hago si sale el agua por debajo de 0 °C?", "No se puede con agua sola. Usa parte del agua en forma de hielo picado, enfría la harina en la nevera unas horas o amasa menos tiempo."),
            ("¿Y si hago autólisis?", "Mide la temperatura de la mezcla de harina y agua tras la autólisis y úsala como «harina» con el resto del agua, o simplemente ajusta la fricción con la experiencia."),
        ],
        "relacionadas": ["porcentaje-panadero", "hidratacion-masa-pan", "fermentacion-masa-tiempo", "masa-madre-proporciones"],
    },
    {
        "slug": "tiempo-hervir-agua",
        "titulo": "Calculadora del tiempo y el coste de hervir agua",
        "titulo_seo": "Cuánto tarda en hervir el agua y cuánto cuesta, según la potencia del fuego",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto tarda en hervir el agua en un hervidor, una placa de inducción, una vitrocerámica o un fuego de gas, la energía que gasta y lo que cuesta.",
        "palabras": ["cuanto tarda en hervir el agua", "tiempo hervir agua", "energia para hervir agua", "coste hervir agua", "hervidor o induccion", "calentar agua tiempo"],
        "intro": "Pon los litros de agua, la temperatura a la que sale del grifo, la potencia del hervidor o el fuego y su eficiencia (la parte del calor que llega al agua). El precio de la energía es opcional.",
        "campos": [
            {"id": "l", "etiqueta": "Agua", "valor": 1.5, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "ti", "etiqueta": "Temperatura inicial del agua", "valor": 15, "paso": "any", "unidad": "°C"},
            {"id": "tf", "etiqueta": "Temperatura final", "valor": 100, "paso": "any", "unidad": "°C", "ayuda": "100 °C para hervir a nivel del mar (unos 97 °C a 1.000 m)."},
            {"id": "p", "etiqueta": "Potencia", "valor": 2000, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "ef", "etiqueta": "Eficiencia", "valor": 85, "paso": "any", "min": 1, "max": 100, "unidad": "%",
             "ayuda": "Orientativo: hervidor e inducción, 80-90 %; vitrocerámica, 70-75 %; gas, 40-55 %."},
            {"id": "pr", "etiqueta": "Precio de la energía (opcional)", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.l > 0)) return "Pon los litros de agua.";
if (!(v.p > 0)) return "Pon la potencia.";
if (isNaN(v.ti) || isNaN(v.tf) || v.tf <= v.ti) return "La temperatura final tiene que ser mayor que la inicial.";
var ef = v.ef > 0 ? Math.min(v.ef, 100) / 100 : 1;
var q = v.l * 4186 * (v.tf - v.ti), e = q / ef, s = e / v.p, kwh = e / 3.6e6;
var mm = Math.floor(s / 60), ss = Math.round(s - mm * 60); if (ss === 60) { mm++; ss = 0; }
var out = [["Tiempo", mm + " min " + ss + " s", "texto"], ["Tiempo en minutos", s / 60, "num"],
           ["Energía que gasta (kWh)", kwh, "num"], ["Calor que recibe el agua (kJ)", q / 1000, "num"]];
if (v.pr > 0) out.push(["Coste", kwh * v.pr, "eur"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para calentar agua hace falta 4,186 kJ por cada litro y cada grado. No todo el calor llega al agua: parte se pierde en el aire y en el recipiente, y eso es la eficiencia.</p>
<code class="formula">calor = litros · 4,186 kJ · (T<sub>final</sub> − T<sub>inicial</sub>)<br>energía gastada = calor / eficiencia &nbsp;·&nbsp; tiempo = energía / potencia</code>
<h2>Ejemplo</h2>
<p>1,5 litros de 15 a 100 °C necesitan 1,5 · 4,186 · 85 = 533,7 kJ. Con un hervidor de 2.000 W y una eficiencia del 85 %, gasta 627,9 kJ (0,174 kWh) y tarda <strong>5 min 14 s</strong>. A 0,15 €/kWh cuesta unos 2,6 céntimos.</p>
<h2>Cómo interpretarlo</h2>
<p>La eficiencia es lo que más cambia de un sistema a otro: el hervidor y la inducción calientan directamente el agua o el recipiente, mientras que en el gas buena parte del calor se escapa por los lados. Poner la tapa y calentar solo el agua que vas a usar ahorra tiempo y energía. Los valores de eficiencia son orientativos: un hervidor con mucha cal o una olla que no cubre el fuego rinden menos.</p>
""",
        "faq": [
            ("¿Qué es más rápido, el hervidor o la inducción?", "Con la misma potencia, casi igual: los dos rondan el 80-90 % de eficiencia. Pero los hervidores suelen tener 2.000-3.000 W, más que una zona normal de inducción."),
            ("¿Qué potencia tiene un fuego de gas?", "Un quemador doméstico normal tiene de 1 a 3 kW de potencia (mira la placa de características). Usa esa potencia y una eficiencia del 40-55 %."),
            ("¿Por qué tarda más en la montaña?", "No tarda más: el agua hierve antes, a menos temperatura (unos 97 °C a 1.000 m). Lo que tarda más es cocinar los alimentos, porque el agua está menos caliente."),
        ],
        "relacionadas": ["coccion-altitud", "olla-express-tiempos", "microondas-potencia", "coccion-legumbres"],
    },
    {
        "slug": "templar-chocolate",
        "titulo": "Calculadora para templar chocolate",
        "titulo_seo": "Templar chocolate: temperaturas de la curva y cantidad para el método de siembra",
        "categoria": "cocina-y-recetas",
        "descripcion": "Temperaturas para templar chocolate negro, con leche o blanco, y cuánto fundir y cuánto añadir sin fundir con el método de siembra.",
        "palabras": ["templar chocolate", "curva de templado chocolate", "temperatura templado chocolate negro", "metodo siembra chocolate", "atemperar chocolate", "templar chocolate blanco"],
        "intro": "Elige el tipo de chocolate y cuánto vas a usar en total. Con el método de siembra, fundes una parte y la enfrías añadiendo el resto en trozos pequeños o pastillas, sin fundir.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de chocolate", "tipo": "opciones", "valor": "negro",
             "opciones": [("negro", "Negro (cobertura)"), ("leche", "Con leche"), ("blanco", "Blanco")]},
            {"id": "g", "etiqueta": "Chocolate en total", "valor": 400, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "pc", "etiqueta": "Parte que añades sin fundir (siembra)", "valor": 25, "paso": "any", "min": 5, "max": 50, "unidad": "%",
             "ayuda": "Lo habitual es entre un 20 y un 33 %."},
        ],
        "calculo": r"""
var T = {negro: ["45-50", "27-28", "31-32"], leche: ["40-45", "26-27", "29-30"], blanco: ["40-45", "25-26", "28-29"]}[v.tipo];
if (!(v.g > 0)) return "Pon la cantidad de chocolate.";
var p = v.pc > 0 && v.pc < 100 ? v.pc / 100 : 0.25;
return [["Chocolate a fundir", v.g * (1 - p), "num"], ["Chocolate para la siembra (sin fundir)", v.g * p, "num"],
        ["1. Funde hasta", T[0] + " °C", "texto"], ["2. Enfría (con la siembra) hasta", T[1] + " °C", "texto"],
        ["3. Trabájalo a", T[2] + " °C", "texto"]].map(function (r, i) { if (i < 2) r[0] += " (g)"; return r; });
""",
        "explicacion": """
<h2>Por qué hay que templar</h2>
<p>La manteca de cacao puede cristalizar de varias formas, y solo una (la forma V) da un chocolate brillante, que cruje al partirlo y no se derrite en los dedos. Templar consiste en fundir todos los cristales, enfriar para que se formen los buenos y subir un poco la temperatura para eliminar los inestables.</p>
<h2>La curva de templado</h2>
<p>Temperaturas orientativas para cobertura: negro, fundir a 45-50 °C, enfriar a 27-28 °C y trabajar a 31-32 °C; con leche, 40-45, 26-27 y 29-30 °C; blanco, 40-45, 25-26 y 28-29 °C. Cada fabricante indica su curva exacta en el envase: si la tienes, usa esa.</p>
<h2>El método de siembra</h2>
<p>Con 400 g de chocolate negro y un 25 % de siembra: funde <strong>300 g</strong> a 45-50 °C, añade los otros <strong>100 g</strong> en pastillas o picados sin fundir y remueve hasta bajar a 27-28 °C; si quedan trozos, sácalos. Después calienta un poco, unos segundos al microondas, hasta 31-32 °C.</p>
""",
        "faq": [
            ("¿Cómo sé si está bien templado?", "Moja la punta de un cuchillo o una tira de papel y déjala a temperatura ambiente: en 3-5 minutos debe endurecerse brillante y sin vetas."),
            ("¿Sirve cualquier chocolate?", "Para bombones y figuras, mejor cobertura (con más manteca de cacao). El chocolate de tableta normal también se templa, pero queda más espeso."),
            ("¿Qué pasa si me paso de temperatura al final?", "Se rompe el templado y hay que empezar otra vez: vuelve a fundir y repite la curva."),
        ],
        "relacionadas": ["ganache-proporciones", "temperatura-caramelo-azucar", "turron-casero-proporciones"],
    },
    {
        "slug": "salsa-tomate-reduccion",
        "titulo": "Calculadora de salsa de tomate: cuánto tomate necesito",
        "titulo_seo": "Salsa de tomate casera: cuánto tomate necesitas y cuánto reduce",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta salsa de tomate sale de unos kilos de tomate según lo espesa que la quieras, o cuánto tomate necesitas para la salsa que buscas.",
        "palabras": ["salsa de tomate casera cantidad", "cuanto tomate para salsa", "cuanto reduce la salsa de tomate", "tomate frito casero rendimiento", "kilos de tomate salsa", "reducir salsa", "conserva tomate casero"],
        "intro": "Elige si partes de una cantidad de tomate o de la salsa que quieres obtener, el tipo de tomate y lo espesa que te gusta. Un truco: pesa la olla vacía y ve pesándola mientras reduce.",
        "campos": [
            {"id": "que", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "salsa",
             "opciones": [("salsa", "Cuánta salsa me sale"), ("tom", "Cuánto tomate necesito")]},
            {"id": "kg", "etiqueta": "Tomate que tengo", "valor": 2, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"que": {"tom": None}}},
            {"id": "obj", "etiqueta": "Salsa que quiero", "valor": 1000, "paso": "any", "min": 0, "unidad": "g",
             "segun": {"que": {"salsa": None}}},
            {"id": "tipo", "etiqueta": "Tomate", "tipo": "opciones", "valor": "pelar",
             "opciones": [("pelar", "Fresco, pelado y sin semillas"), ("entero", "Fresco, triturado con piel"), ("lata", "Triturado o entero en lata")]},
            {"id": "tex", "etiqueta": "Textura de la salsa", "tipo": "opciones", "valor": "media",
             "opciones": [("ligera", "Ligera (pierde un 25 % de agua)"), ("media", "Media, tipo tomate frito (40 %)"), ("espesa", "Espesa, para pizza o conserva (60 %)")]},
        ],
        "calculo": r"""
var rend = {pelar: 0.85, entero: 0.95, lata: 1}[v.tipo], ev = {ligera: 0.25, media: 0.4, espesa: 0.6}[v.tex];
var f = rend * (1 - ev);
var kg = v.que === "tom" ? v.obj / 1000 / f : v.kg;
if (!(kg > 0)) return "Pon una cantidad mayor que cero.";
var limpio = kg * 1000 * rend, salsa = limpio * (1 - ev);
return [[v.que === "tom" ? "Tomate que necesitas (kg)" : "Salsa que obtienes (g)", v.que === "tom" ? kg : salsa, v.que === "tom" ? "num" : "int"],
        ["Tomate limpio que va a la olla (g)", limpio, "int"], ["Agua que debe evaporarse (g)", limpio - salsa, "int"], ["Salsa por cada kg de tomate (g)", f * 1000, "int"],
        ["Raciones de pasta (unos 90 g de salsa cada una)", salsa / 90, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tomate es agua en un 93-95 %. La salsa sale de lo que queda tras quitar piel y semillas (si se quitan) y de evaporar parte del agua al cocer:</p>
<code class="formula">salsa = tomate · aprovechamiento · (1 − evaporación)</code>
<p>Se usan estas cifras orientativas: al pelar y quitar semillas se pierde un 15 %; triturado con piel, un 5 % (piel que queda en el colador o en la olla); el de lata se aprovecha entero. La evaporación es del 25 % para una salsa ligera, el 40 % para una textura de tomate frito y el 60 % para una salsa espesa de pizza o de conserva.</p>
<h2>Ejemplo</h2>
<p>2 kg de tomate fresco pelado y sin semillas dan 1.700 g limpios. Para una textura media se evapora el 40 %, 680 g de agua: quedan unos <strong>1.020 g de salsa</strong>, suficientes para unas 11 raciones de pasta.</p>
<h2>Cómo interpretarlo</h2>
<p>Los tomates de pera o de tipo canario tienen más carne y menos agua que los de ensalada: rinden algo más y reducen antes. Una olla ancha y baja evapora mucho más rápido que una alta. El aceite y el sofrito que añadas suman peso a la salsa final.</p>
""",
        "faq": [
            ("¿Cuánto tarda en reducir una salsa de tomate?", "En una sartén o cazuela ancha a fuego medio, una salsa de textura media tarda entre 30 y 45 minutos. Una salsa espesa para pizza o conserva puede llevar más de una hora."),
            ("¿Cómo sé que ya ha reducido lo suficiente?", "Pesa la olla vacía antes de empezar. Cuando el peso de la olla con la salsa menos el de la olla vacía coincida con la salsa que da la calculadora, está lista."),
            ("¿Qué tomate es mejor para salsa?", "Los de pera, los canarios maduros o los de rama bien rojos. Tienen más pulpa, menos agua y más sabor que los de ensalada."),
        ],
        "relacionadas": ["escalar-receta", "coste-receta-racion", "mermelada-fruta-azucar"],
    },
    {
        "slug": "tiempo-reposo-carne",
        "titulo": "Calculadora de reposo de la carne: cuándo sacarla del horno",
        "titulo_seo": "Reposo de la carne: cuánto sube la temperatura y a cuántos grados sacarla",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos grados sube la carne al reposar fuera del horno, a qué temperatura sacarla para llegar al punto que quieres y cuánto tiempo dejarla reposar.",
        "palabras": ["reposo de la carne", "cuanto reposar un asado", "temperatura residual carne", "carryover cooking", "a que temperatura sacar la carne del horno", "reposo carne horno", "tiempo de reposo"],
        "intro": "Elige el tipo de pieza, su peso, la temperatura del horno y la temperatura final que buscas en el centro. Verás a cuántos grados sacarla para que termine de hacerse mientras reposa.",
        "campos": [
            {"id": "pz", "etiqueta": "Tipo de pieza", "tipo": "opciones", "valor": "asado",
             "opciones": [("filete", "Filete, chuleta o entrecot"), ("media", "Pieza mediana (solomillo, magret, lomo pequeño)"), ("asado", "Asado o pieza grande (redondo, pierna, costillar)"), ("ave", "Ave entera (pollo, pavo)")]},
            {"id": "kg", "etiqueta": "Peso de la pieza", "valor": 2, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "horno", "etiqueta": "Temperatura del horno o de la plancha", "valor": 200, "paso": "any", "min": 0, "unidad": "°C"},
            {"id": "fin", "etiqueta": "Temperatura final que quieres en el centro", "valor": 57, "paso": "any", "min": 0, "unidad": "°C"},
        ],
        "calculo": r"""
if (!(v.kg > 0) || !(v.fin > 0) || !(v.horno > 0)) return "Pon el peso y las temperaturas.";
var base = {filete: 2, media: 3.5, asado: 5, ave: 5}[v.pz];
if (v.pz !== "filete") base *= Math.min(1.4, Math.max(0.7, Math.pow(v.kg / {media: 1, asado: 2, ave: 2}[v.pz], 0.3)));
var fh = Math.min(1.5, Math.max(0.4, 0.5 + (v.horno - 100) / 200)), sube = base * fh;
var rep = v.pz === "filete" ? 5 : Math.round(Math.min(40, Math.max(10, v.kg * 10)) / 5) * 5;
var out = [["Sácala del horno a (°C)", Math.round((v.fin - sube) * 2) / 2, "num"], ["Subida de temperatura al reposar (°C)", sube, "num"], ["Tiempo de reposo", rep + " minutos", "texto"]];
if (v.pz === "ave" && v.fin < 74) out.push(["Aviso", "Para aves se recomienda llegar al menos a 74 °C en la parte más gruesa del muslo.", "texto"]);
return out;
""",
        "explicacion": """
<h2>Por qué la carne sigue haciéndose al sacarla</h2>
<p>Al salir del horno, la parte exterior de la pieza está mucho más caliente que el centro, y ese calor sigue avanzando hacia dentro durante unos minutos. La subida depende sobre todo del tamaño de la pieza y de lo caliente que estuviera el horno. La calculadora usa estas subidas de referencia con un horno a 200 °C:</p>
<ul><li>Filetes y chuletas: unos 2 °C.</li><li>Piezas medianas de 1 kg: unos 3,5 °C.</li><li>Asados y aves de 2 kg: unos 5 °C.</li></ul>
<code class="formula">subida = referencia · (peso / peso de referencia)<sup>0,3</sup> · factor del horno<br>factor del horno = 0,5 + (T<sub>horno</sub> − 100) / 200</code>
<p>El reposo recomendado es de unos 5 minutos para filetes y de 10 minutos por kilo en piezas grandes, entre 10 y 40 minutos.</p>
<h2>Ejemplo</h2>
<p>Un redondo de 2 kg asado a 200 °C que quieres al punto (57 °C en el centro): subirá unos 5 °C, así que hay que sacarlo a <strong>52 °C</strong> y dejarlo reposar 20 minutos tapado con papel de aluminio sin apretar.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: la forma de la pieza, el hueso y si la tapas o no cambian la subida. Usa siempre un termómetro de sonda en la parte más gruesa. El reposo también ayuda a que los jugos se repartan y no se salgan al cortar. Con cocciones a baja temperatura (menos de 120 °C) la subida es mínima.</p>
""",
        "faq": [
            ("¿Hay que tapar la carne mientras reposa?", "Con papel de aluminio suelto, sin cerrarlo, para que no se enfríe demasiado. Si lo cierras, el vapor ablanda la costra."),
            ("¿Qué temperatura interior corresponde a cada punto?", "En vacuno, orientativamente: poco hecha 50-52 °C, al punto 55-57 °C, al punto más 60-63 °C y bien hecha 70 °C o más."),
            ("¿Y el pollo?", "Las aves deben llegar al menos a 74 °C en la parte más gruesa, que es la temperatura que recomienda el Departamento de Agricultura de Estados Unidos (USDA) para eliminar bacterias como la salmonela."),
        ],
        "relacionadas": ["temperatura-interna-carne", "tiempo-coccion-carne", "sous-vide-tiempo"],
    },
    {
        "slug": "cuajada-queso-rendimiento",
        "titulo": "Calculadora de rendimiento del queso: cuántos kilos salen de la leche",
        "titulo_seo": "¿Cuántos litros de leche hacen falta para un kilo de queso? Rendimiento quesero",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos kilos de queso salen de unos litros de leche de vaca, cabra u oveja según el tipo de queso, con la fórmula de Van Slyke.",
        "palabras": ["rendimiento queso", "cuantos litros de leche para un kilo de queso", "kilos de queso por litro de leche", "hacer queso casero", "rendimiento quesero", "formula van slyke", "queso de oveja litros"],
        "intro": "Elige la leche, el tipo de queso que quieres hacer y los litros que tienes. El tipo de queso marca cuánta humedad queda en él: cuanto más curado, menos kilos salen. Si conoces la grasa y la proteína de tu leche, elige «Otra leche».",
        "campos": [
            {"id": "lt", "etiqueta": "Leche", "valor": 10, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "tipo", "etiqueta": "Tipo de leche", "tipo": "opciones", "valor": "vaca",
             "opciones": [("vaca", "Vaca (3,7 % de grasa)"), ("cabra", "Cabra (3,8 % de grasa)"), ("oveja", "Oveja (7 % de grasa)"), ("otra", "Otra leche (pongo grasa y caseína)")]},
            {"id": "gr", "etiqueta": "Grasa de la leche", "valor": 3.5, "paso": "any", "min": 0, "unidad": "%",
             "segun": {"tipo": {"vaca": None, "cabra": None, "oveja": None, "otra": "Grasa de la leche"}}},
            {"id": "cas", "etiqueta": "Caseína de la leche (unos 3/4 de la proteína)", "valor": 2.5, "paso": "any", "min": 0, "unidad": "%",
             "segun": {"tipo": {"vaca": None, "cabra": None, "oveja": None, "otra": "Caseína de la leche (unos 3/4 de la proteína)"}}},
            {"id": "q", "etiqueta": "Tipo de queso", "tipo": "opciones", "valor": "38",
             "opciones": [("60", "Fresco tipo Burgos (60 % de humedad)"), ("45", "Tierno (45 %)"), ("38", "Semicurado (38 %)"), ("33", "Curado (33 %)"), ("28", "Viejo o añejo (28 %)")]},
        ],
        "calculo": r"""
var t = {vaca: [3.7, 2.6], cabra: [3.8, 2.5], oveja: [7.0, 4.5]};
var F, C;
if (v.tipo === "otra") { F = v.gr; C = v.cas; } else { F = t[v.tipo][0]; C = t[v.tipo][1]; }
if (!(v.lt > 0)) return "Pon los litros de leche.";
if (!(F >= 0) || !(C > 0.5)) return "Pon la grasa y la caseína de la leche (la caseína suele estar entre el 2 % y el 5 %).";
var W = parseFloat(v.q) / 100;
var y = (0.93 * F + C - 0.1) * 1.09 / (1 - W);
var kg = y * v.lt / 100;
return [["Queso que sale (kg)", kg, "num"], ["Rendimiento (kg por 100 litros)", y, "num"], ["Litros de leche por kilo de queso", 100 / y, "num"],
        ["Suero que queda (litros aprox.)", Math.max(v.lt - kg, 0), "num"]];
""",
        "explicacion": """
<h2>La fórmula de Van Slyke</h2>
<p>El queso retiene casi toda la caseína y la mayor parte de la grasa de la leche, más agua y algo de sal. Por eso el rendimiento se calcula a partir de esos componentes y de la humedad final del queso:</p>
<code class="formula">kg de queso por 100 kg de leche = (0,93 · grasa + caseína − 0,1) · 1,09 / (1 − humedad)</code>
<p>0,93 es la parte de la grasa que queda en la cuajada, 0,1 la caseína que se pierde en el suero y 1,09 tiene en cuenta la sal y otros sólidos. Se usan leches típicas: vaca con 3,7 % de grasa y 2,6 % de caseína, cabra con 3,8 % y 2,5 %, y oveja con 7 % y 4,5 %. Se toma un litro de leche como un kilo.</p>
<h2>Ejemplo</h2>
<p>10 litros de leche de vaca para un queso semicurado (38 % de humedad): (0,93 · 3,7 + 2,6 − 0,1) · 1,09 / 0,62 ≈ 10,4 kg por 100 litros. Salen unos <strong>1,04 kg de queso</strong>, es decir, hacen falta unos 9,6 litros por kilo.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: el rendimiento real depende de la raza y la época, del corte de la cuajada, del prensado y del tiempo de curación (el queso pierde agua y peso al madurar). Con leche de oveja salen casi el doble de kilos que con la de vaca. Los quesos de cuajada ácida, como el requesón, siguen otras proporciones.</p>
""",
        "faq": [
            ("¿Cuántos litros de leche hacen falta para un kilo de queso?", "De vaca, unos 6 litros para un queso fresco y entre 9 y 11 para uno semicurado o curado. De oveja, unos 5 o 6 litros para un curado."),
            ("¿Puedo hacer queso con leche del supermercado?", "Con leche pasteurizada entera sí, aunque conviene añadir un poco de cloruro cálcico para que cuaje bien. La leche UHT (de brik) cuaja mal porque el calor altera sus proteínas."),
            ("¿Por qué pierde peso el queso al curarse?", "Porque se va secando: un queso que pasa del 45 % al 33 % de humedad pierde casi una quinta parte de su peso."),
        ],
        "relacionadas": ["escalar-receta", "coste-receta-racion", "salmuera-sal"],
    },
    {
        "slug": "azucar-invertido-sustituir",
        "titulo": "Calculadora para sustituir azúcar por azúcar invertido, miel o glucosa",
        "titulo_seo": "Cuánto azúcar invertido, miel, dextrosa o glucosa usar en lugar de azúcar",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto azúcar invertido, miel, dextrosa, glucosa o fructosa poner en lugar de parte del azúcar de una receta para que endulce igual.",
        "palabras": ["sustituir azucar por azucar invertido", "azucar invertido cantidad", "sustituir azucar por miel", "poder edulcorante", "dextrosa por azucar", "glucosa en lugar de azucar", "pod azucares heladeria"],
        "intro": "Pon el azúcar de la receta, qué parte quieres cambiar y por qué producto. En pastelería y heladería se suele sustituir entre el 10 % y el 30 % del azúcar por azúcar invertido o glucosa para que la masa quede más tierna o el helado menos duro.",
        "campos": [
            {"id": "az", "etiqueta": "Azúcar de la receta", "valor": 200, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "pct", "etiqueta": "Parte del azúcar que quieres sustituir", "valor": 25, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "prod", "etiqueta": "Sustituir por", "tipo": "opciones", "valor": "inv",
             "opciones": [("inv", "Azúcar invertido (tipo Trimoline)"), ("miel", "Miel"), ("dex", "Dextrosa en polvo"), ("glupol", "Glucosa atomizada en polvo (DE 38-40)"), ("gluliq", "Jarabe de glucosa líquido (DE 40)"), ("fru", "Fructosa")]},
        ],
        "calculo": r"""
var t = {inv: [1.25, 0.80, "azúcar invertido"], miel: [1.30, 0.80, "miel"], dex: [0.70, 0.92, "dextrosa"], glupol: [0.45, 0.95, "glucosa en polvo"], gluliq: [0.40, 0.80, "jarabe de glucosa"], fru: [1.70, 1.0, "fructosa"]};
var p = t[v.prod];
if (!(v.az > 0)) return "Pon los gramos de azúcar de la receta.";
if (!(v.pct > 0) || v.pct > 100) return "Pon un porcentaje entre 1 y 100.";
var quitar = v.az * v.pct / 100, prod = quitar / p[0], resto = v.az - quitar;
var out = [["Gramos de " + p[2], prod, "int"], ["Azúcar que se queda", resto, "int"], ["Azúcar que quitas", quitar, "int"],
           ["Agua que aporta el producto (g)", prod * (1 - p[1]), "int"],
           ["Sólidos de azúcar de la mezcla frente a la receta", (resto + prod * p[1]) / v.az * 100, "pct"]];
if (p[0] < 1) out.push(["Aviso", "Este producto endulza menos que el azúcar: para igualar el dulzor hay que poner más peso, y la masa o el helado tendrá más sólidos.", "texto"]);
return out;
""",
        "explicacion": """
<h2>El poder edulcorante</h2>
<p>Cada azúcar endulza distinto. En pastelería y heladería se compara con la sacarosa (el azúcar de mesa), que vale 1, con el llamado poder edulcorante o POD. Para conseguir el mismo dulzor:</p>
<code class="formula">gramos del sustituto = azúcar que quitas / POD del sustituto</code>
<p>Valores habituales en las tablas de heladería, por peso de producto: azúcar invertido 1,25 (con un 80 % de sólidos), miel 1,3 (80 %), dextrosa 0,7 (92 %), glucosa atomizada 0,45 (95 %), jarabe de glucosa 0,4 (80 %) y fructosa 1,7.</p>
<h2>Ejemplo</h2>
<p>Una receta con 200 g de azúcar en la que quieres cambiar el 25 % por azúcar invertido: quitas 50 g de azúcar y pones 50 / 1,25 = <strong>40 g de azúcar invertido</strong>, con 150 g de azúcar normal. El invertido aporta unos 8 g de agua.</p>
<h2>Cómo interpretarlo</h2>
<p>El azúcar invertido y la miel retienen humedad: los bizcochos duran más tiernos y los helados quedan más cremosos, porque bajan el punto de congelación. La glucosa y la dextrosa endulzan menos y dan cuerpo, por eso se usan en helados y ganaches. Cambiar más del 30 % suele notarse en el color (se tuesta antes) y en la textura. Los valores son medios: cada marca varía un poco.</p>
""",
        "faq": [
            ("¿Qué es el azúcar invertido?", "Un jarabe espeso que resulta de romper la sacarosa en glucosa y fructosa, calentándola con agua y un ácido. Endulza más que el azúcar, no cristaliza y mantiene la humedad."),
            ("¿Puedo usar miel en lugar de azúcar invertido?", "Sí: tienen un poder edulcorante y una humedad parecidos, pero la miel aporta su sabor y su color, y tuesta antes en el horno."),
            ("¿Por qué el helado queda menos duro con dextrosa?", "Porque las moléculas pequeñas como la dextrosa bajan más el punto de congelación que el azúcar, así que a la misma temperatura hay menos agua congelada."),
        ],
        "relacionadas": ["azucar-almibar", "helado-casero-mezcla", "ganache-proporciones", "escalar-receta"],
    },
    {
        "slug": "hidratacion-masa-fresca-pasta",
        "titulo": "Calculadora de masa de pasta fresca casera por raciones",
        "titulo_seo": "Pasta fresca casera: cuánta harina, huevo y agua por persona",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, los huevos y el agua para hacer pasta fresca casera según las raciones y el tipo de masa: al huevo, mixta o de sémola y agua.",
        "palabras": ["pasta fresca casera cantidades", "masa pasta fresca", "cuanta harina pasta fresca por persona", "huevos por 100 g de harina", "pasta fresca sin huevo", "hidratacion pasta fresca", "tallarines caseros receta"],
        "intro": "Elige el tipo de masa, cuántas raciones quieres y la harina por ración (100 g para un plato principal, 70 g para un primero o pasta rellena). La regla clásica italiana es un huevo por cada 100 g de harina.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de masa", "tipo": "opciones", "valor": "huevo",
             "opciones": [("huevo", "Al huevo (un huevo por cada 100 g)"), ("yemas", "Al huevo con yemas, más rica (tagliatelle, ravioli)"), ("mixta", "Mitad huevo, mitad agua"), ("agua", "Sin huevo: sémola de trigo duro y agua (orecchiette)")]},
            {"id": "rac", "etiqueta": "Raciones", "valor": 4, "paso": 1, "min": 1},
            {"id": "hr", "etiqueta": "Harina por ración", "valor": 100, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "hv", "etiqueta": "Peso de un huevo sin cáscara", "valor": 55, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.rac > 0) || !(v.hr > 0)) return "Pon las raciones y la harina por ración.";
if (!(v.hv > 0)) return "Pon el peso de un huevo sin cáscara (un huevo M pesa unos 55 g).";
var H = v.rac * v.hr, out = [["Harina (g)", H, "int"]];
var liq;
if (v.tipo === "huevo") { var hu = H * 0.55; liq = hu; out.push(["Huevos enteros", hu / v.hv, "num"], ["Peso de huevo (g)", hu, "int"]); }
else if (v.tipo === "yemas") { var y = Math.round(H / 100 * 2), hu2 = Math.max(H * 0.55 - y * 18, 0); liq = hu2 + y * 18; out.push(["Yemas", y, "int"], ["Huevo entero además de las yemas (g)", hu2, "int"], ["Huevos enteros (aprox.)", hu2 / v.hv, "num"]); }
else if (v.tipo === "mixta") { var hu3 = H * 0.30, ag = H * 0.20; liq = hu3 + ag; out.push(["Huevos enteros", hu3 / v.hv, "num"], ["Peso de huevo (g)", hu3, "int"], ["Agua tibia (g)", ag, "int"]); }
else { var ag2 = H * 0.50; liq = ag2; out.push(["Agua tibia (g)", ag2, "int"]); }
out.push(["Peso de la masa (g)", H + liq, "int"], ["Masa por ración (g)", (H + liq) / v.rac, "int"]);
return out;
""",
        "explicacion": """
<h2>Las proporciones</h2>
<p>La pasta fresca es una masa muy seca comparada con la del pan. Las proporciones que se usan aquí son las clásicas, en peso de la harina:</p>
<ul>
<li><strong>Al huevo:</strong> 55 g de huevo (un huevo M) por cada 100 g de harina.</li>
<li><strong>Con yemas:</strong> el mismo líquido total, pero 2 yemas (unos 18 g cada una) por cada 100 g de harina y el resto huevo entero. Queda más amarilla y sedosa.</li>
<li><strong>Mixta:</strong> 30 g de huevo y 20 g de agua por cada 100 g.</li>
<li><strong>Sin huevo:</strong> sémola de trigo duro con un 50 % de agua tibia.</li>
</ul>
<h2>Ejemplo</h2>
<p>Pasta al huevo para 4 raciones de 100 g: 400 g de harina y 400 × 0,55 = 220 g de huevo, es decir, <strong>4 huevos</strong> de 55 g. Sale una masa de unos 620 g, unos 155 g por persona.</p>
<h2>Cómo interpretarlo</h2>
<p>La harina y el tamaño de los huevos varían, así que empieza con la cantidad calculada y ajusta: si la masa se desmorona, añade una cucharadita de agua; si se pega, un poco de harina. Una mezcla de harina 00 y sémola de trigo duro a partes iguales da una pasta firme y fácil de trabajar. Deja reposar la masa envuelta 30 minutos antes de estirarla.</p>
""",
        "faq": [
            ("¿Cuánta pasta fresca por persona?", "Unos 100 g de harina por persona para un plato principal (unos 150 g de pasta fresca) y 70 g para un primero o si la pasta va rellena."),
            ("¿Qué harina es mejor para la pasta fresca?", "La harina 00 da una pasta fina y suave; la sémola de trigo duro, más firme y rugosa. Mezclarlas a partes iguales es un buen punto de partida."),
            ("¿Cuánto tiempo se cuece la pasta fresca?", "Muy poco: entre 2 y 4 minutos en agua hirviendo con sal, según el grosor. Está lista cuando sube a la superficie y queda al dente."),
        ],
        "relacionadas": ["cantidad-pasta-arroz-por-persona", "escalar-receta", "porcentaje-panadero"],
    },
    {
        "slug": "merengue-proporciones",
        "titulo": "Calculadora de merengue: azúcar por clara para merengue francés, suizo o italiano",
        "titulo_seo": "Cuánto azúcar por clara para el merengue: francés, suizo e italiano",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los gramos de azúcar para tus claras según el tipo de merengue (francés, suizo o italiano) y el agua y la temperatura del almíbar.",
        "palabras": ["cuanto azucar por clara merengue", "proporcion merengue", "merengue italiano almibar", "merengue suizo temperatura", "merengue frances receta", "azucar claras merengue gramos"],
        "intro": "Pon cuántas claras tienes y su tamaño (o pésalas), el tipo de merengue y la proporción de azúcar. Verás el azúcar, el agua del almíbar y las temperaturas.",
        "campos": [
            {"id": "n", "etiqueta": "Número de claras", "valor": 4, "paso": 1, "min": 0},
            {"id": "tam", "etiqueta": "Tamaño del huevo", "tipo": "opciones", "valor": "35", "opciones": [("30", "M (unos 30 g de clara)"), ("35", "L (unos 35 g de clara)"), ("40", "XL (unos 40 g de clara)")]},
            {"id": "g", "etiqueta": "Peso de las claras, si las has pesado (0 = calcular)", "valor": 0, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "tipo", "etiqueta": "Tipo de merengue", "tipo": "opciones", "valor": "frances",
             "opciones": [("frances", "Francés (en crudo)"), ("suizo", "Suizo (al baño maría)"), ("italiano", "Italiano (con almíbar)")]},
            {"id": "r", "etiqueta": "Gramos de azúcar por gramo de clara", "valor": 2, "paso": "any", "min": 0.5, "max": 3},
        ],
        "calculo": r"""
var clara = v.g > 0 ? v.g : v.n * parseFloat(v.tam);
if (!(clara > 0)) return "Pon el número de claras o su peso.";
if (!(v.r >= 0.5) || v.r > 3) return "La proporción de azúcar tiene que estar entre 0,5 y 3 gramos por gramo de clara.";
var az = clara * v.r;
var out = [["Claras (g)", clara, "int"], ["Azúcar (g)", az, "int"]];
if (v.tipo === "italiano") {
  out.push(["Agua para el almíbar (g)", az * 0.3, "int"]);
  out.push(["Cómo se hace", "Cuece el azúcar con el agua hasta 118-121 °C y viértelo en hilo sobre las claras mientras bates, cuando ya estén espumosas. Bate hasta que el merengue esté tibio.", "texto"]);
} else if (v.tipo === "suizo") {
  out.push(["Cómo se hace", "Calienta claras y azúcar al baño maría, removiendo, hasta 60-70 °C y que no notes granos de azúcar. Después bate fuera del fuego hasta que se enfríe y quede firme.", "texto"]);
} else {
  out.push(["Cómo se hace", "Monta las claras a punto de espuma y añade el azúcar poco a poco, cucharada a cucharada, sin dejar de batir hasta que brille y forme picos firmes.", "texto"]);
}
out.push(["Si lo horneas (merengue seco)", "De 90 a 100 °C durante 1,5 a 2 horas, según el tamaño, y déjalo enfriar dentro del horno.", "texto"]);
return out;
""",
        "explicacion": """
<h2>La proporción clásica</h2>
<p>La regla más usada para un merengue firme y estable es el doble de azúcar que de clara, en peso:</p>
<code class="formula">Azúcar (g) = gramos de clara × 2</code>
<p>Con menos azúcar (1 a 1,5 veces) el merengue queda más ligero y menos dulce, pero es menos estable y se seca peor. Con el merengue italiano también se suele usar la proporción 2:1, con un agua equivalente a un 30 % del peso del azúcar para hacer el almíbar.</p>
<h2>Ejemplo</h2>
<p>4 claras de huevo L pesan unos 140 g. Para un merengue italiano: 140 × 2 = <strong>280 g de azúcar</strong> y unos 84 g de agua, cocidos hasta 118-121 °C.</p>
<h2>Las tres técnicas</h2>
<p><strong>Francés</strong>: claras crudas montadas con azúcar; ideal para merengues secos al horno y para aligerar masas. <strong>Suizo</strong>: claras y azúcar calentadas a 60-70 °C; es más denso y estable, bueno para decorar. <strong>Italiano</strong>: claras montadas con almíbar caliente; es el más estable y el que se usa en cremas de mantequilla, mousses y tartas de limón.</p>
<p>Si el merengue se va a comer sin cocinar, el suizo y el italiano son más seguros porque las claras se calientan; también puedes usar claras pasteurizadas.</p>
""",
        "faq": [
            ("¿Por qué no me monta el merengue?", "Suele ser por restos de yema o de grasa en el bol o las varillas. Usa un bol limpio y seco, y claras a temperatura ambiente."),
            ("¿Puedo usar azúcar glas?", "Sí, en el merengue francés se disuelve mejor; la mitad glas y la mitad normal es una combinación habitual. Para el almíbar del italiano usa azúcar normal."),
            ("¿Para qué sirve el cremor tártaro o el limón?", "Una pizca de cremor tártaro o unas gotas de limón estabilizan las claras y ayudan a que el merengue no se baje."),
        ],
        "relacionadas": ["azucar-almibar", "temperatura-caramelo-azucar", "sustituir-huevos", "escalar-receta"],
    },
    {
        "slug": "salado-jamon-dias",
        "titulo": "Calculadora de días de sal para curar un jamón o una paleta",
        "titulo_seo": "Cuántos días de sal necesita un jamón: salado según el peso y fecha para sacarlo",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos días tiene que estar en sal un jamón o una paleta según su peso, la fecha para sacarlo y las fases de asentamiento y secado.",
        "palabras": ["dias de sal jamon", "cuantos dias en sal un jamon", "salar jamon casero", "curar jamon en casa", "dias sal paleta", "un dia por kilo jamon", "matanza jamon sal"],
        "intro": "Pon el peso de la pieza fresca, el día que la metes en sal y si te gusta más o menos salada. Verás los días de sal, cuándo sacarla y las siguientes fases.",
        "campos": [
            {"id": "pieza", "etiqueta": "Pieza", "tipo": "opciones", "valor": "jamon", "opciones": [("jamon", "Jamón (pata trasera)"), ("paleta", "Paleta (pata delantera)")]},
            {"id": "kg", "etiqueta": "Peso de la pieza fresca", "valor": 12, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "f", "etiqueta": "Día que la metes en sal", "tipo": "fecha", "valor": "hoy"},
            {"id": "s", "etiqueta": "Punto de sal", "tipo": "opciones", "valor": "1", "opciones": [("0.8", "Suave (0,8 días por kilo)"), ("1", "Normal (1 día por kilo)"), ("1.2", "Más salado (1,2 días por kilo)")]},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Pon el peso de la pieza fresca.";
if (v.kg > 25) return "El peso parece demasiado alto para un jamón o una paleta. Revisa los kilos.";
if (!v.f) return "Pon el día en que metes la pieza en sal.";
var dias = Math.max(Math.round(v.kg * parseFloat(v.s)), 1);
var ini = new Date(v.f + "T12:00:00");
if (isNaN(ini.getTime())) return "Revisa la fecha.";
function fecha(d) { var x = new Date(ini.getTime() + d * 86400000); return x.getDate() + "/" + (x.getMonth() + 1) + "/" + x.getFullYear(); }
var jam = v.pieza === "jamon";
var asentar = jam ? 50 : 40, secMin = jam ? 9 : 6, secMax = jam ? 18 : 12;
return [["Días en sal", dias, "int"], ["Día para sacarla de la sal", fecha(dias), "texto"],
        ["Asentamiento en frío (días aprox.)", asentar, "int"], ["Fin del asentamiento", fecha(dias + asentar), "texto"],
        ["Secado y maduración", "De " + secMin + " a " + secMax + " meses más, según el tamaño, la grasa y el clima", "texto"],
        ["Peso final aproximado (kg)", v.kg * 0.67, "num"]];
""",
        "explicacion": """
<h2>La regla de un día por kilo</h2>
<p>En el curado casero tradicional, la pieza se entierra en sal gruesa aproximadamente <strong>un día por cada kilo</strong> de peso fresco. Las piezas con poca grasa o si te gusta poco salado pueden quedarse en 0,8 días por kilo; las muy grandes o grasas, algo más.</p>
<code class="formula">Días en sal = kilos de la pieza × días por kilo</code>
<h2>Ejemplo</h2>
<p>Un jamón de 12 kg con punto normal está 12 días en sal. Si lo metes el 1 de enero, lo sacas el 13. Después se lava, se deja asentar unos 50 días en un lugar frío para que la sal se reparta por dentro, y luego se seca y madura de 9 a 18 meses. Perderá alrededor de un tercio del peso: quedará en unos 8 kg.</p>
<h2>Consejos para el salado</h2>
<p>Trabaja en frío (entre 1 y 5 °C) y con humedad alta. Masajea la pieza y apriétala para sacar la sangre de la vena antes de salar. Cúbrela por completo de sal gruesa, con la piel hacia abajo, y si salas varias piezas, rótalas a mitad del salado. Son cifras orientativas de la elaboración casera: la temperatura, la grasa y la sal que absorba la pieza cambian el resultado.</p>
""",
        "faq": [
            ("¿Qué sal se usa para curar un jamón?", "Sal gruesa marina, sin yodo. Algunos añaden un poco de nitrificante, en las dosis que indique el fabricante, para el color y la seguridad."),
            ("¿Qué pasa si me paso de días en sal?", "El jamón queda más salado y seco, sobre todo en las partes delgadas como la punta. Si te quedas corto, puede estropearse por dentro."),
            ("¿Cómo sé si el jamón está curado?", "Por la pérdida de peso (un 30-35 %), la firmeza y la cata con una cala de hueso pinchada junto a la cadera: debe oler a curado, nunca a podrido o agrio."),
        ],
        "relacionadas": ["salmuera-sal", "curar-salmon-gravlax", "conservacion-nevera", "escalar-receta"],
    },
    {
        "slug": "tortilla-patatas-cantidades",
        "titulo": "Calculadora de tortilla de patatas: huevos, patatas y aceite según personas o sartén",
        "titulo_seo": "Cuántos huevos y patatas para una tortilla de patatas: cantidades por personas o sartén",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los huevos, las patatas, la cebolla, el aceite y la sal de una tortilla de patatas según las personas o el tamaño de la sartén.",
        "palabras": ["cuantos huevos tortilla de patatas", "tortilla de patatas para 4", "cantidades tortilla patatas", "tortilla sarten 24 cm", "proporcion huevos patatas tortilla", "tortilla con cebolla cantidades"],
        "intro": "Elige si calculas por personas o por el tamaño de la sartén, y si la quieres con o sin cebolla. Verás las cantidades de cada ingrediente.",
        "campos": [
            {"id": "modo", "etiqueta": "Calcular por", "tipo": "opciones", "valor": "pers", "opciones": [("pers", "Número de personas"), ("sarten", "Tamaño de la sartén")]},
            {"id": "x", "etiqueta": "Personas", "valor": 4, "paso": "any", "min": 0,
             "segun": {"modo": {"sarten": "Diámetro de la sartén (cm)"}}},
            {"id": "ceb", "etiqueta": "Cebolla", "tipo": "opciones", "valor": "si", "opciones": [("si", "Con cebolla"), ("no", "Sin cebolla")]},
            {"id": "jug", "etiqueta": "Punto", "tipo": "opciones", "valor": "jugosa", "opciones": [("jugosa", "Jugosa (más huevo)"), ("cuajada", "Bien cuajada")]},
        ],
        "calculo": r"""
if (!(v.x > 0)) return v.modo === "sarten" ? "Pon el diámetro de la sartén en centímetros." : "Pon el número de personas.";
var huevos, d;
if (v.modo === "sarten") { if (v.x < 12 || v.x > 40) return "Pon un diámetro de sartén entre 12 y 40 cm."; d = v.x; huevos = 6 * Math.pow(d / 24, 2); }
else { huevos = v.x * 1.5; d = 24 * Math.sqrt(huevos / 6); }
var hu = Math.max(Math.round(huevos), 1);
var pat = hu * (v.jug === "jugosa" ? 125 : 150), ceb = v.ceb === "si" ? pat * 0.2 : 0;
var sal = (pat + ceb + hu * 60) * 0.01;
var aceite = 500 * Math.pow(d / 24, 2);
var out = [["Huevos", hu, "int"], ["Patatas peladas (g)", pat, "int"]];
if (ceb > 0) out.push(["Cebolla (g)", ceb, "int"]);
out.push(["Aceite de oliva para pochar (ml, se reaprovecha)", aceite, "int"]);
out.push(["Sal (g)", sal, "num"]);
out.push([v.modo === "sarten" ? "Raciones aproximadas" : "Sartén recomendada (cm)", v.modo === "sarten" ? hu / 1.5 : d, v.modo === "sarten" ? "num" : "int"]);
return out;
""",
        "explicacion": """
<h2>Las proporciones</h2>
<p>Se calcula 1,5 huevos por persona como plato principal y unos 125 g de patata pelada por huevo para una tortilla jugosa (150 g si la quieres más cuajada y con más patata). La cebolla, si la pones, es alrededor de un 20 % del peso de la patata, y la sal un 1 % del peso de todos los ingredientes.</p>
<code class="formula">Huevos = personas × 1,5 · Patata = huevos × 125 g</code>
<p>Por sartén, la cantidad crece con la superficie: si una de 24 cm lleva 6 huevos, una de 28 cm lleva 6 × (28 / 24)² ≈ 8.</p>
<h2>Ejemplo</h2>
<p>Para 4 personas: 6 huevos, <strong>750 g de patata</strong>, 150 g de cebolla, unos 12 g de sal y medio litro de aceite para pochar en una sartén de 24 cm.</p>
<h2>El aceite</h2>
<p>El aceite tiene que cubrir casi las patatas para pocharlas a fuego medio, pero la tortilla solo absorbe una pequeña parte: escurre bien las patatas y guarda el resto del aceite, colado, para otra vez.</p>
""",
        "faq": [
            ("¿Cuántos huevos lleva una tortilla de patatas para 2?", "Unos 3 huevos y 375 g de patata pelada, en una sartén de 18-20 cm."),
            ("¿Qué patata es mejor para tortilla?", "Las de carne amarilla y textura media, como la agria, la monalisa o la kennebec: se pochan sin deshacerse del todo."),
            ("¿Cuánto tiempo se deja reposar la mezcla?", "Deja las patatas pochadas con el huevo batido unos 5-10 minutos antes de cuajar: la patata absorbe huevo y la tortilla queda más jugosa."),
        ],
        "relacionadas": ["escalar-receta", "cantidad-paella-personas", "rendimiento-fritura-aceite", "coste-receta-racion"],
    },
{
        "slug": "masa-crepes-cantidades",
        "titulo": "Calculadora de masa de crepes: harina, leche y huevos",
        "titulo_seo": "Masa de crepes: cantidades de harina, leche, huevos y mantequilla por crepes",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, los huevos y la mantequilla de la masa de crepes según cuántas quieres hacer, su tamaño y si son dulces o saladas.",
        "palabras": ["masa de crepes", "receta crepes cantidades", "crepes para 4 personas", "cuanta harina para crepes", "proporcion crepes leche harina huevo", "crepes caseras"],
        "intro": "Di cuántas crepes quieres, de qué tamaño es tu sartén y si las vas a rellenar de dulce o de salado.",
        "campos": [
            {"id": "n", "etiqueta": "Número de crepes", "valor": 12, "paso": 1, "min": 1},
            {"id": "tam", "etiqueta": "Tamaño de la sartén", "tipo": "opciones", "valor": "22",
             "opciones": [("18", "Pequeña (18 cm)"), ("22", "Mediana (22–24 cm)"), ("28", "Grande o crepera (28–30 cm)")]},
            {"id": "tipo", "etiqueta": "Tipo de crepes", "tipo": "opciones", "valor": "dulce",
             "opciones": [("dulce", "Dulces"), ("salada", "Saladas")]},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon cuántas crepes quieres (al menos una).";
var f = {"18": 0.7, "22": 1, "28": 1.6}[v.tam] * v.n / 12;
var huevos = Math.max(1, Math.round(3 * f));
var out = [["Harina de trigo (g)", 250 * f, "int"], ["Leche (ml)", 500 * f, "int"], ["Huevos", huevos, "int"],
           ["Mantequilla derretida (g)", 50 * f, "int"], ["Sal (g)", 2 * f, "num"]];
if (v.tipo === "dulce") out.push(["Azúcar (g)", 25 * f, "int"]);
out.push(["Masa por crepe, aprox. (ml)", 950 * f / v.n, "int"]);
return out;
""",
        "explicacion": """
<h2>La proporción base</h2>
<p>La masa clásica de crepes lleva el doble de leche que de harina, en peso, y unos 3 huevos por cada 250 g de harina. Con esta cantidad salen unas 12 crepes de 22–24 cm:</p>
<code class="formula">250 g de harina · 500 ml de leche · 3 huevos · 50 g de mantequilla · una pizca de sal</code>
<p>Para crepes dulces se añaden unos 25 g de azúcar. La calculadora escala la receta según el número de crepes y su tamaño: una crepe de 28–30 cm necesita alrededor de un 60 % más de masa que una de 22 cm, y una de 18 cm un 30 % menos.</p>
<h2>Ejemplo</h2>
<p>Para 12 crepes dulces medianas: 250 g de harina, 500 ml de leche, 3 huevos, 50 g de mantequilla, 2 g de sal y 25 g de azúcar. Cada crepe lleva unos 80 ml de masa, un cucharón pequeño.</p>
<h2>Trucos</h2>
<p>Bate primero la harina con los huevos y añade la leche poco a poco para que no salgan grumos. Deja reposar la masa al menos 30 minutos en la nevera: queda más fina y las crepes se rompen menos. Si la masa está espesa, añade un chorrito de leche; debe tener la textura de una nata líquida.</p>
""",
        "faq": [
            ("¿Cuántas crepes salen con 250 g de harina?", "Unas 12 crepes de 22–24 cm, o 8 de 28–30 cm si usas una crepera grande."),
            ("¿Cuántas crepes hay que calcular por persona?", "Como plato principal salado, 2 o 3 por persona; de postre, 2 por persona suele bastar."),
            ("¿Se puede hacer sin mantequilla?", "Sí: cámbiala por la misma cantidad de aceite suave. La mantequilla da más sabor y ayuda a que no se peguen."),
        ],
        "relacionadas": ["escalar-receta", "sustituir-huevos", "calorias-receta", "coste-receta-racion"],
    },
    {
        "slug": "horno-convencional-ventilador",
        "titulo": "Conversor de horno convencional a horno con ventilador",
        "titulo_seo": "Horno con ventilador o convencional: cuántos grados bajar y cuánto tiempo",
        "categoria": "cocina-y-recetas",
        "descripcion": "Pasa la temperatura y el tiempo de una receta de horno convencional a horno con ventilador, o al revés, con su equivalencia en °F y en gas mark.",
        "palabras": ["horno con ventilador temperatura", "horno convencional a ventilador", "cuantos grados bajar horno ventilador", "aire caliente horno grados", "gas mark a grados", "horno conveccion conversion"],
        "intro": "Pon la temperatura y el tiempo que dice la receta y elige de qué tipo de horno a qué tipo quieres pasarla.",
        "campos": [
            {"id": "dir", "etiqueta": "Conversión", "tipo": "opciones", "valor": "c2v",
             "opciones": [("c2v", "De convencional (arriba y abajo) a ventilador"), ("v2c", "De ventilador a convencional")]},
            {"id": "t", "etiqueta": "Temperatura de la receta", "valor": 180, "paso": "any", "min": 0, "unidad": "°C"},
            {"id": "min", "etiqueta": "Tiempo de la receta", "valor": 40, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.t > 0)) return "Pon la temperatura de la receta.";
if (!(v.min >= 0)) return "El tiempo no puede ser negativo.";
var c2v = v.dir === "c2v", t2 = c2v ? v.t - 20 : v.t + 20, conv = c2v ? v.t : t2;
var gas = [[135, "1"], [145, "2"], [160, "3"], [175, "4"], [185, "5"], [195, "6"], [210, "7"], [225, "8"], [235, "9"]];
var gm = conv < 125 ? "menos de 1" : conv > 250 ? "más de 9" : "";
if (!gm) { gm = "1"; for (var i = 0; i < gas.length; i++) if (conv >= gas[i][0]) gm = gas[i][1]; }
var out = [["Temperatura en el horno " + (c2v ? "con ventilador" : "convencional") + " (°C)", t2, "int"],
           ["El mismo tiempo, mirando 5–10 min antes (min)", v.min, "int"],
           ["O bien: misma temperatura con " + (c2v ? "un 10 % menos" : "un 10 % más") + " de tiempo (min)", c2v ? v.min * 0.9 : v.min * 1.1, "int"],
           ["Temperatura de la receta en °F", v.t * 9 / 5 + 32, "int"],
           ["Gas mark equivalente (horno convencional)", gm, "texto"]];
return out;
""",
        "explicacion": """
<h2>La regla de los 20 grados</h2>
<p>El ventilador mueve el aire caliente y lo hace llegar mejor a la comida, así que cuece más rápido que un horno convencional a la misma temperatura. La regla habitual, la que dan los fabricantes de hornos y muchos libros de cocina, es:</p>
<code class="formula">Ventilador = convencional − 20 °C, con el mismo tiempo<br>o bien: misma temperatura y alrededor de un 10 % menos de tiempo</code>
<p>Para pasar una receta de horno con ventilador a convencional se hace lo contrario: 20 °C más.</p>
<h2>Ejemplo</h2>
<p>Un bizcocho a 180 °C durante 40 minutos en horno convencional se hace a <strong>160 °C con ventilador</strong> en unos 40 minutos; conviene pincharlo a los 30–35. Si prefieres no cambiar la temperatura, déjalo a 180 °C unos 36 minutos. 180 °C son 356 °F, o un gas mark 4.</p>
<h2>Cuándo usar cada modo</h2>
<p>El ventilador va muy bien para asados, verduras, galletas y para hornear varias bandejas a la vez. Para bizcochos, pan y masas que tienen que subir, muchos reposteros prefieren el modo convencional, porque el aire en movimiento puede secar o cuartear la superficie. Cada horno es distinto: si tu receta sale siempre pasada o cruda, ajusta 10 °C.</p>
""",
        "faq": [
            ("¿Cómo sé si la receta es para horno con ventilador?", "Muchas lo indican con «ventilador», «aire», «fan» o un símbolo de ventilador. Si no dice nada, suele ser para horno convencional (calor arriba y abajo)."),
            ("¿Qué es el gas mark?", "Es la escala de los hornos de gas británicos. El 4 equivale a unos 180 °C, el 6 a 200 °C y el 8 a 230 °C."),
            ("¿Y la freidora de aire?", "Funciona como un horno con ventilador pequeño y potente: se suele bajar otros 10–20 °C y reducir el tiempo un 20 %. Tienes una calculadora específica."),
        ],
        "relacionadas": ["freidora-de-aire", "microondas-potencia", "tiempo-coccion-carne", "cambiar-molde-receta"],
    },
    {
        "slug": "cantidad-carne-barbacoa-personas",
        "titulo": "Calculadora de cantidad de carne para una barbacoa",
        "titulo_seo": "Cuánta carne comprar para una barbacoa: kilos por persona, pan y carbón",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los kilos de carne, chorizo, pollo y costillas, el pan, el carbón y la bebida para una barbacoa según los adultos, los niños y el apetito.",
        "palabras": ["cuanta carne por persona barbacoa", "carne para barbacoa", "barbacoa para 10 personas", "kilos de carne por persona", "cuanto carbon barbacoa", "parrillada cantidades"],
        "intro": "Pon cuántos adultos y niños vienen y si la carne es el plato fuerte o hay muchas más cosas de picar.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 8, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 2, "paso": 1, "min": 0},
            {"id": "ap", "etiqueta": "Apetito", "tipo": "opciones", "valor": "350",
             "opciones": [("250", "Poco: hay muchos entrantes y guarniciones"), ("350", "Normal"), ("450", "Mucho: la carne es casi lo único")]},
        ],
        "calculo": r"""
if (!(v.ad >= 0) || !(v.ni >= 0) || v.ad + v.ni <= 0) return "Pon cuántas personas vienen.";
var g = Number(v.ap), carne = (v.ad * g + v.ni * g / 2) / 1000;
var pan = (v.ad * 60 + v.ni * 30) / 1000;
return [["Carne en total, en crudo (kg)", carne, "num"],
        ["Chuletas, secreto, entrecot o similar, 40 % (kg)", carne * 0.40, "num"],
        ["Costillas, 25 % (kg)", carne * 0.25, "num"],
        ["Chorizos, morcillas y salchichas, 20 % (kg)", carne * 0.20, "num"],
        ["Pollo (alitas, muslos), 15 % (kg)", carne * 0.15, "num"],
        ["Pan (kg)", pan, "num"], ["Barras de pan de 250 g", Math.ceil(pan / 0.25), "int"],
        ["Carbón vegetal, orientativo (kg)", Math.max(1.5, carne * 0.7), "num"],
        ["Bebida (litros)", v.ad * 1 + v.ni * 0.5, "num"]];
""",
        "explicacion": """
<h2>Cuánta carne por persona</h2>
<p>En una barbacoa se suele calcular entre 250 y 450 g de carne cruda por adulto, contando el hueso de chuletas y costillas, y la mitad por niño:</p>
<code class="formula">Carne (kg) = (adultos × gramos por adulto + niños × la mitad) / 1.000</code>
<ul>
<li><strong>250 g</strong> si hay entrantes, ensaladas, patatas y postre.</li>
<li><strong>350 g</strong> en una barbacoa normal con algo de picar.</li>
<li><strong>450 g</strong> si la carne es casi lo único o son grandes comedores.</li>
</ul>
<p>El reparto (40 % de piezas como chuletas o secreto, 25 % de costillas, 20 % de embutido y 15 % de pollo) es una propuesta variada; cámbialo a tu gusto manteniendo el total.</p>
<h2>Ejemplo</h2>
<p>8 adultos y 2 niños con apetito normal: 8 × 350 + 2 × 175 = 3.150 g, es decir, <strong>3,15 kg de carne</strong>: 1,26 kg de chuletas o similar, 0,79 kg de costillas, 0,63 kg de chorizo y salchichas y 0,47 kg de pollo. Hacen falta unas 3 barras de pan, unos 2,2 kg de carbón y 9 litros de bebida.</p>
<h2>Carbón y bebida</h2>
<p>El carbón es orientativo: depende de la barbacoa, del viento y de cuánto tiempo la tengas encendida. Una bolsa de 3 kg da para una barbacoa de 8–10 personas en una parrilla mediana. Para la bebida se calcula 1 litro por adulto y medio por niño, más si hace calor.</p>
""",
        "faq": [
            ("¿Cuánta carne por persona sin hueso?", "Si compras carne sin hueso (lomo, secreto, entrecot), basta con unos 250–300 g por adulto en una comida normal."),
            ("¿Y si hay más platos además de la barbacoa?", "Elige «Poco» en el apetito: con entrantes, ensaladas y postre, 250 g por adulto suelen sobrar."),
            ("¿Cuánto chorizo por persona?", "Uno o dos chorizos o salchichas por persona, unos 70–100 g, como parte del total de carne."),
        ],
        "relacionadas": ["cantidad-paella-personas", "tiempo-coccion-carne", "temperatura-interna-carne", "coste-receta-racion"],
    },
    {
        "slug": "cantidad-turron-navidad-personas",
        "titulo": "Calculadora de turrón, polvorones y mazapán para Navidad",
        "titulo_seo": "Cuánto turrón, polvorones y mazapán comprar para Navidad según los invitados",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántas tabletas de turrón, polvorones y mazapán comprar para Navidad según los adultos, los niños y las comidas en que se sirven.",
        "palabras": ["cuanto turron comprar", "turron por persona", "cuantos polvorones por persona", "dulces navidad cantidad", "mazapan por persona", "turron para cuantas personas"],
        "intro": "Pon cuántos adultos y niños sois, en cuántas comidas o cenas vais a sacar los dulces y lo golosos que sois.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 8, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 2, "paso": 1, "min": 0, "ayuda": "Se cuentan como media ración."},
            {"id": "oc", "etiqueta": "Comidas o cenas con dulces", "valor": 2, "paso": 1, "min": 1,
             "ayuda": "Por ejemplo, Nochebuena y Navidad son 2; si sumas Nochevieja y Reyes, 4."},
            {"id": "ap", "etiqueta": "Lo golosos que sois", "tipo": "opciones", "valor": "1",
             "opciones": [("0.7", "Poco: un trocito y ya"), ("1", "Normal"), ("1.4", "Mucho: la bandeja vuelve vacía")]},
            {"id": "tab", "etiqueta": "Peso de cada tableta de turrón", "valor": 250, "paso": "any", "min": 1, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.ad >= 0) || !(v.ni >= 0) || v.ad + v.ni <= 0) return "Pon cuántas personas sois.";
if (!(v.oc >= 1)) return "Pon al menos una comida o cena.";
if (!(v.tab > 0)) return "Pon el peso de las tabletas.";
var eq = (v.ad + v.ni / 2) * Number(v.ap) * Math.floor(v.oc);
var tg = eq * 50, pol = Math.ceil(eq * 2), maz = eq * 25;
return [["Tabletas de turrón", Math.ceil(tg / v.tab), "int"], ["Turrón en total (g)", tg, "int"],
        ["Polvorones o mantecados (unidades)", pol, "int"], ["Mazapán o figuritas (g)", maz, "int"],
        ["Raciones de adulto por comida", eq / Math.floor(v.oc), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de una ración de sobremesa por adulto y por comida: <strong>50 g de turrón</strong> (dos o tres trocitos de varios tipos), <strong>2 polvorones o mantecados</strong> y <strong>25 g de mazapán</strong> o figuritas. Los niños cuentan como media ración. Luego se multiplica por las comidas en que se sacan los dulces y por lo golosos que sois (0,7 si poco, 1,4 si mucho).</p>
<code class="formula">Raciones = (adultos + niños / 2) × comidas × factor<br>Turrón (g) = raciones × 50 · Tabletas = turrón / peso de la tableta</code>
<p>Estas raciones son una referencia práctica de cocina, no una norma: ajústalas con el factor si en tu casa se come más o menos.</p>
<h2>Ejemplo</h2>
<p>8 adultos y 2 niños en Nochebuena y Navidad, apetito normal: (8 + 1) × 2 = 18 raciones. Turrón: 18 × 50 = 900 g, es decir, <strong>4 tabletas</strong> de 250 g; <strong>36 polvorones</strong> y unos <strong>450 g de mazapán</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo que sobre aguanta bien: el turrón duro y los polvorones se conservan semanas cerrados en un sitio fresco y seco. Mejor comprar variedad (duro, blando, chocolate) en tabletas pequeñas que pocas tabletas grandes: se come más de lo que más gusta y se abre menos de golpe.</p>
""",
        "faq": [
            ("¿Cuánto turrón se calcula por persona?", "Unos 50 g por adulto en cada comida o cena en la que se saca: una tableta de 250 g da para unas 5 personas en una sobremesa."),
            ("¿Cuántos polvorones por persona?", "Dos por adulto y comida suele bastar si hay también turrón y mazapán; si los polvorones son el único dulce, cuenta 3 o 4."),
            ("¿Cuánto dura el turrón abierto?", "El duro, unas semanas bien envuelto en film o en un táper; el blando y el de chocolate, algo menos, porque se resecan o cogen humedad. Mira siempre la fecha de consumo preferente."),
        ],
        "relacionadas": ["turron-casero-proporciones", "roscon-de-reyes-masa", "cantidad-comida-fiesta", "cantidad-cava-uvas-nochevieja"],
    },
    {
        "slug": "vinagreta-proporciones",
        "titulo": "Calculadora de vinagreta: aceite, vinagre, sal y mostaza",
        "titulo_seo": "Proporciones de una vinagreta: cuánto aceite y vinagre por comensal",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el aceite, el vinagre, la sal y la mostaza de una vinagreta según los comensales, en mililitros y en cucharadas, con la proporción que prefieras.",
        "palabras": ["vinagreta proporciones", "cuanto aceite y vinagre para una ensalada", "proporcion aceite vinagre", "vinagreta casera cantidades", "aliño ensalada cantidades", "vinagreta 3 a 1"],
        "intro": "Pon los comensales, cuánta vinagreta quieres por persona y la proporción de aceite y vinagre. La clásica es 3 partes de aceite por 1 de vinagre.",
        "campos": [
            {"id": "n", "etiqueta": "Comensales", "valor": 4, "paso": 1, "min": 1},
            {"id": "ml", "etiqueta": "Vinagreta por persona", "valor": 30, "paso": "any", "min": 0, "unidad": "ml",
             "ayuda": "30 ml son 2 cucharadas: lo normal para una ensalada de acompañamiento. Para una ensalada de plato único, 45 ml."},
            {"id": "pr", "etiqueta": "Proporción aceite : vinagre", "tipo": "opciones", "valor": "3",
             "opciones": [("4", "4 : 1, suave"), ("3", "3 : 1, clásica"), ("2", "2 : 1, más ácida")]},
            {"id": "mo", "etiqueta": "Mostaza", "tipo": "opciones", "valor": "1",
             "opciones": [("0", "Sin mostaza"), ("1", "Con mostaza (ayuda a que no se separe)")]},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon al menos un comensal.";
if (!(v.ml > 0)) return "Pon cuánta vinagreta quieres por persona.";
var tot = v.n * v.ml, p = Number(v.pr);
var ac = tot * p / (p + 1), vi = tot / (p + 1);
var sal = tot * 1.5 / 100, mo = v.mo === "1" ? tot * 5 / 100 : 0;
var cu = function (x) { return x / 15; };
var out = [["Aceite de oliva (ml)", ac, "int"], ["Aceite (cucharadas soperas)", cu(ac), "num"],
           ["Vinagre (ml)", vi, "int"], ["Vinagre (cucharadas soperas)", cu(vi), "num"],
           ["Sal (g)", sal, "num"]];
if (mo > 0) out.push(["Mostaza (g)", mo, "num"], ["Mostaza (cucharaditas)", mo / 5, "num"]);
out.push(["Vinagreta en total (ml)", tot, "int"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula la vinagreta total (comensales × mililitros por persona) y se reparte entre aceite y vinagre según la proporción. La clásica francesa es <strong>3 partes de aceite por 1 de vinagre</strong>.</p>
<code class="formula">Aceite = total × 3 / 4 · Vinagre = total × 1 / 4 (con la proporción 3 : 1)<br>Sal ≈ 1,5 g por cada 100 ml · Mostaza ≈ 1 cucharadita (5 g) por cada 100 ml</code>
<p>Una cucharada sopera rasa son unos 15 ml y una cucharadita, unos 5 ml.</p>
<h2>Ejemplo</h2>
<p>Para 4 personas a 30 ml cada una salen 120 ml: <strong>90 ml de aceite</strong> (6 cucharadas) y <strong>30 ml de vinagre</strong> (2 cucharadas), con unos 2 g de sal (una pizca generosa) y algo más de una cucharadita de mostaza.</p>
<h2>Cómo interpretarlo</h2>
<p>Disuelve primero la sal en el vinagre (en el aceite no se disuelve), añade la mostaza y después el aceite poco a poco mientras bates o agitas en un bote cerrado. Con vinagres suaves (de manzana, de Módena, de arroz) puedes bajar a 2 : 1; con vinagre de Jerez o de vino fuerte, mejor 4 : 1. Prueba siempre con una hoja de lechuga antes de aliñar toda la ensalada.</p>
""",
        "faq": [
            ("¿Cuál es la proporción de aceite y vinagre de una vinagreta?", "La clásica es 3 de aceite por 1 de vinagre. Si te gusta más ácida, 2 : 1; si el vinagre es fuerte, 4 : 1."),
            ("¿Cuánta vinagreta por persona?", "Unas 2 cucharadas (30 ml) para una ensalada de acompañamiento y unas 3 (45 ml) para una ensalada de plato único."),
            ("¿Por qué se separa la vinagreta?", "Porque el aceite y el vinagre no se mezclan. La mostaza y un poco de miel ayudan a que la emulsión aguante; si se separa, agítala otra vez justo antes de servir."),
        ],
        "relacionadas": ["escalar-receta", "calorias-receta", "coste-receta-racion", "bechamel-proporciones"],
    },
    {
        "slug": "cantidad-cava-uvas-nochevieja",
        "titulo": "Calculadora de cava y uvas para Nochevieja",
        "titulo_seo": "Cuántas botellas de cava y cuántos kilos de uvas comprar para Nochevieja",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántas botellas de cava o espumoso y cuántos kilos de uvas hacen falta para Nochevieja según los invitados y las copas que se toman.",
        "palabras": ["cuantas botellas de cava", "cava por persona", "uvas nochevieja kilos", "cuantas uvas por kilo", "copas por botella de cava", "cava para nochevieja"],
        "intro": "Pon cuántos adultos brindan, cuántos niños toman uvas, las copas de cava por persona y el peso medio de una uva.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos que toman cava", "valor": 10, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Personas que solo toman uvas (niños y quien no bebe)", "valor": 2, "paso": 1, "min": 0},
            {"id": "co", "etiqueta": "Copas de cava por adulto", "valor": 2, "paso": "any", "min": 0,
             "ayuda": "1 si es solo para el brindis; 3 o 4 si se toma también en la cena o en la fiesta."},
            {"id": "cl", "etiqueta": "Cantidad por copa", "tipo": "opciones", "valor": "12.5",
             "opciones": [("10", "Copa de brindis corta (10 cl)"), ("12.5", "Copa normal (12,5 cl)"), ("15", "Copa llena (15 cl)")]},
            {"id": "gu", "etiqueta": "Peso medio de una uva", "valor": 6, "paso": "any", "min": 1, "unidad": "g",
             "ayuda": "Las uvas de mesa suelen pesar de 4 a 8 g; pesa unas cuantas si quieres afinar."},
        ],
        "calculo": r"""
if (!(v.ad >= 0) || !(v.ni >= 0) || v.ad + v.ni <= 0) return "Pon cuántas personas sois.";
if (!(v.co >= 0)) return "Las copas no pueden ser negativas.";
if (!(v.gu > 0)) return "Pon el peso de una uva.";
var cl = Number(v.cl), litros = v.ad * v.co * cl / 100, bot = Math.ceil(litros / 0.75 - 1e-9);
var uvas = (v.ad + v.ni) * 12, kg = uvas * v.gu / 1000 * 1.1;
return [["Botellas de cava (75 cl)", bot, "int"], ["Cava necesario (litros)", litros, "num"],
        ["Copas por botella", 75 / cl, "num"], ["Uvas necesarias (12 por persona)", uvas, "int"],
        ["Uvas a comprar, con un 10 % de margen (kg)", kg, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una botella normal de cava tiene <strong>75 cl</strong>. Con copas de 12,5 cl salen 6 copas por botella; con copas de brindis cortas, 7 u 8, y con copas llenas, 5.</p>
<code class="formula">Botellas = adultos × copas × cl por copa / 75 (redondeando hacia arriba)<br>Uvas (kg) = personas × 12 × peso de una uva × 1,1</code>
<p>Para las uvas se cuentan 12 por persona y se añade un 10 % de margen por las que salen pochas, se caen o alguien repite.</p>
<h2>Ejemplo</h2>
<p>10 adultos que toman 2 copas normales: 10 × 2 × 12,5 = 250 cl, que son 3,3 botellas, así que hacen falta <strong>4 botellas</strong>. Para 12 personas, 144 uvas de 6 g pesan 864 g; con el margen, compra <strong>casi 1 kg</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Enfría el cava en la nevera unas horas antes (se sirve a unos 6–8 °C) y abre las botellas a medida que se necesiten: una botella abierta pierde la burbuja en pocas horas aunque le pongas tapón. Si las uvas son grandes o con pepitas, pélalas y quítalas antes, o compra las latas o vasitos de 12 uvas ya preparados.</p>
""",
        "faq": [
            ("¿Cuántas copas salen de una botella de cava?", "Seis copas de 12,5 cl. Si solo es para el brindis y se sirve poco, salen 7 u 8."),
            ("¿Cuántas uvas hay en un kilo?", "Depende del tamaño: con uvas de 6 g, unas 165; con uvas grandes de 8 g, unas 125. Un kilo da para unas 10–13 personas."),
            ("¿Cuánto cava por persona para toda la noche?", "Si el cava acompaña también la cena o la fiesta, calcula media botella por adulto. Para el brindis de las campanadas basta una copa."),
        ],
        "relacionadas": ["cantidad-turron-navidad-personas", "cantidad-comida-fiesta", "alcohol-en-sangre", "escalar-receta"],
    },
    {
        "slug": "masa-churros-cantidades",
        "titulo": "Calculadora de masa de churros: harina, agua y sal por personas",
        "titulo_seo": "Masa de churros caseros: cuánta harina y agua por persona, con chocolate",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua y la sal para hacer churros caseros según las personas, cuántos salen y, si quieres, el chocolate a la taza para acompañar.",
        "palabras": ["masa de churros cantidades", "churros caseros proporciones", "churros para 4 personas", "cuanta harina para churros", "chocolate a la taza para churros", "receta churros harina agua"],
        "intro": "Pon cuántas personas vais a merendar o desayunar y si quieres también chocolate a la taza. La masa es la clásica de churros: harina, agua hirviendo y sal.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "ap", "etiqueta": "Apetito", "tipo": "opciones", "valor": "1",
             "opciones": [("0.75", "Poco: unos 4 churros por persona"), ("1", "Normal: unos 6 churros por persona"), ("1.5", "Mucho: unos 9 churros por persona")]},
            {"id": "cho", "etiqueta": "Chocolate a la taza", "tipo": "opciones", "valor": "si",
             "opciones": [("si", "Sí, una taza por persona"), ("no", "No")]},
        ],
        "calculo": r"""
if (!(v.p >= 1)) return "Pon cuántas personas sois.";
var f = v.p * Number(v.ap), har = 62.5 * f;
var out = [["Harina de trigo (g)", har, "int"], ["Agua (ml)", har, "int"], ["Sal (g)", har * 0.02, "num"],
           ["Churros aproximados (de unos 12 cm)", Math.round(har * 2 / 20), "int"],
           ["Aceite de girasol u oliva en la sartén (L)", v.p <= 6 ? 1 : 1.5, "num"],
           ["Azúcar para espolvorear (g)", 10 * v.p, "int"]];
if (v.cho === "si") out.push(["Leche para el chocolate (ml)", 165 * v.p, "int"], ["Chocolate negro para fundir (g)", 33 * v.p, "int"],
                             ["Maicena (g)", 6 * v.p, "int"], ["Azúcar para el chocolate (g)", 8 * v.p, "int"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La masa de churros clásica lleva el mismo peso de harina que de agua, y un 2 % de sal sobre la harina. Se calcula a partir de unos 62,5 g de harina por persona con apetito normal (250 g para 4 personas), que dan unos 125 g de masa: unos 6 churros de 12 cm, de unos 20 g cada uno.</p>
<code class="formula">Harina (g) = 62,5 × personas × apetito · Agua (ml) = harina · Sal = 2 % de la harina</code>
<p>El chocolate a la taza se calcula con una taza de unos 165 ml por persona: por cada litro de leche, unos 200 g de chocolate negro, 35–40 g de maicena y 50 g de azúcar.</p>
<h2>Ejemplo</h2>
<p>Para 4 personas con apetito normal: <strong>250 g de harina</strong>, 250 ml de agua y 5 g de sal, que dan unos 25 churros. Para el chocolate, 660 ml de leche, 132 g de chocolate, 24 g de maicena y 32 g de azúcar.</p>
<h2>Cómo interpretarlo</h2>
<p>Hierve el agua con la sal, échala de golpe sobre la harina y remueve hasta que no queden grumos: la masa tiene que quedar firme y lisa. Rellena la churrera mientras está templada y fríe en aceite muy caliente (180–190 °C) hasta que estén dorados. Si la masa queda muy dura y cuesta pasarla por la churrera, añade una cucharada de agua caliente.</p>
""",
        "faq": [
            ("¿Cuánta harina se necesita para churros?", "Unos 60 g por persona, con el mismo peso de agua hirviendo. Para 4 personas, 250 g de harina y 250 ml de agua."),
            ("¿Por qué explotan los churros al freír?", "Suele ser por burbujas de aire en la masa. Llena bien la churrera, sin huecos, y pincha los churros con un palillo antes de freírlos si te pasa a menudo."),
            ("¿Qué diferencia hay entre churros y porras?", "Las porras son más gruesas y su masa lleva levadura o bicarbonato, así que quedan más esponjosas por dentro. Los churros de esta calculadora llevan solo harina, agua y sal."),
        ],
        "relacionadas": ["rendimiento-fritura-aceite", "escalar-receta", "masa-crepes-cantidades", "coste-receta-racion"],
    },
    {
        "slug": "masa-empanadillas-obleas",
        "titulo": "Calculadora de empanadillas: obleas y relleno por unidades",
        "titulo_seo": "Cuántas obleas y cuánto relleno para hacer empanadillas caseras",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula las obleas, los paquetes y el relleno de atún, tomate y huevo para hacer empanadillas, o la masa casera de harina, aceite y vino si las haces tú.",
        "palabras": ["empanadillas cantidades", "cuanto relleno por empanadilla", "obleas empanadillas cuantas", "masa casera empanadillas", "empanadillas de atun para 6", "relleno empanadillas atun tomate huevo"],
        "intro": "Pon cuántas empanadillas quieres hacer, de qué tamaño y si usas obleas compradas o haces la masa. El relleno se calcula con la receta clásica de atún, tomate y huevo.",
        "campos": [
            {"id": "n", "etiqueta": "Empanadillas que quieres hacer", "valor": 24, "paso": 1, "min": 1,
             "ayuda": "Como plato principal, unas 6 medianas por persona; de aperitivo, 2 o 3."},
            {"id": "tam", "etiqueta": "Tamaño", "tipo": "opciones", "valor": "m",
             "opciones": [("p", "Pequeñas (oblea de unos 10 cm)"), ("m", "Medianas (oblea de unos 12 cm)"), ("g", "Grandes o empanadas (oblea de unos 16 cm)")]},
            {"id": "mas", "etiqueta": "Masa", "tipo": "opciones", "valor": "com",
             "opciones": [("com", "Obleas compradas"), ("cas", "Masa casera")]},
            {"id": "paq", "etiqueta": "Obleas por paquete", "valor": 16, "paso": 1, "min": 1,
             "segun": {"mas": {"cas": None}}},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon cuántas empanadillas quieres hacer.";
var T = {p: [20, 0.7], m: [30, 1], g: [55, 1.8]}[v.tam], r = v.n * T[0];
var out = [["Relleno en total (g)", r, "int"], ["Atún en conserva escurrido (g)", r * 0.4, "int"],
           ["Tomate frito (g)", r * 0.4, "int"], ["Huevos duros", Math.max(1, Math.round(r * 0.2 / 50)), "int"]];
if (v.mas === "com") {
  if (!(v.paq >= 1)) return "Pon cuántas obleas trae cada paquete.";
  out.unshift(["Obleas", v.n, "int"], ["Paquetes de obleas", Math.ceil(v.n / v.paq), "int"]);
} else {
  var h = 12.5 * T[1] * v.n;
  out.unshift(["Harina de trigo (g)", h, "int"], ["Aceite de oliva (ml)", h * 0.2, "int"], ["Vino blanco (ml)", h * 0.2, "int"],
              ["Agua (ml)", h * 0.2, "int"], ["Sal (g)", h * 0.012, "num"]);
}
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada empanadilla lleva una cucharada de relleno que depende del tamaño de la oblea: unos 20 g en las pequeñas, 30 g en las medianas y 55 g en las grandes. Si llenas más, cuesta cerrarlas y se abren al freír. El relleno clásico lleva un 40 % de atún escurrido, un 40 % de tomate frito y un 20 % de huevo duro picado (un huevo duro pelado pesa unos 50 g).</p>
<p>La masa casera sigue la proporción de 250 g de harina, 50 ml de aceite, 50 ml de vino blanco, 50 ml de agua y una pizca de sal para unas 20 obleas medianas: 12,5 g de harina por oblea, un 30 % menos en las pequeñas y un 80 % más en las grandes (la superficie crece con el cuadrado del diámetro).</p>
<code class="formula">Relleno = empanadillas × gramos por empanadilla<br>Harina (masa casera) = 12,5 g × factor de tamaño × empanadillas</code>
<h2>Ejemplo</h2>
<p>24 empanadillas medianas con obleas compradas: 24 obleas, es decir, 2 paquetes de 16, y 24 × 30 = <strong>720 g de relleno</strong>: unos 288 g de atún escurrido (5 latas pequeñas), 288 g de tomate frito y 3 huevos duros.</p>
<h2>Cómo interpretarlo</h2>
<p>Deja enfriar el relleno antes de montar las empanadillas y cierra los bordes apretando con un tenedor. Fríelas en aceite abundante a unos 180 °C o, si las prefieres al horno, píntalas con huevo batido y hornéalas unos 15–20 minutos a 200 °C. Con la masa casera, estírala fina y deja reposar la bola media hora antes.</p>
""",
        "faq": [
            ("¿Cuánto relleno lleva cada empanadilla?", "Una oblea mediana de unos 12 cm admite unos 30 g de relleno, más o menos una cucharada colmada. Si te pasas, se abren al freír."),
            ("¿Cuántas empanadillas salen por persona?", "Como plato principal se suelen calcular unas 6 medianas por persona; como aperitivo, 2 o 3."),
            ("¿Para qué lleva vino la masa casera?", "El vino blanco y el aceite hacen la masa más crujiente y fácil de estirar. Se puede cambiar el vino por más agua, aunque queda algo menos crujiente."),
        ],
        "relacionadas": ["escalar-receta", "rendimiento-fritura-aceite", "coste-receta-racion", "tortilla-patatas-cantidades"],
    },
    {
        "slug": "cantidad-cordero-asado-personas",
        "titulo": "Calculadora de cordero o cochinillo asado por personas",
        "titulo_seo": "Cuánto cordero lechal o cochinillo comprar por persona para asar",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los kilos de cordero lechal, cordero recental o cochinillo que hay que comprar para asar según los adultos, los niños y si hay entrantes.",
        "palabras": ["cuanto cordero por persona", "cordero lechal para 6 personas", "cochinillo para cuantas personas", "kilos de cordero asado por persona", "cuartos de lechal cuantos", "cordero asado navidad cantidad"],
        "intro": "Pon cuántos adultos y niños comen, qué vas a asar y si el asado es el plato fuerte. Los pesos son en crudo y con hueso, que es como se compra.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 8, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 2, "paso": 1, "min": 0},
            {"id": "tipo", "etiqueta": "Qué vas a asar", "tipo": "opciones", "valor": "lech",
             "opciones": [("lech", "Cordero lechal (cuartos)"), ("rec", "Cordero recental o pascual (piernas y paletillas)"), ("coch", "Cochinillo entero")]},
            {"id": "ap", "etiqueta": "Comida", "tipo": "opciones", "valor": "1",
             "opciones": [("0.8", "Con muchos entrantes"), ("1", "Normal: el asado es el plato principal"), ("1.2", "El asado es casi lo único")]},
        ],
        "calculo": r"""
if (!(v.ad >= 0) || !(v.ni >= 0) || v.ad + v.ni <= 0) return "Pon cuántas personas comen.";
var D = {lech: [0.5, 1.5, "Cuartos de lechal (de unos 1,5 kg)", "1 h 30 min a 2 h a 170–180 °C, y un golpe de 200 °C al final para dorar"],
         rec: [0.4, 1.5, "Piernas o paletillas (de unos 1,5 kg)", "1 h 30 min a 2 h a 170 °C por pieza"],
         coch: [0.65, 4.5, "Cochinillos enteros (de unos 4,5 kg)", "unas 2 h a 180 °C y 20–30 min a 220 °C para que cruja la piel"]}[v.tipo];
var kg = (v.ad + v.ni / 2) * D[0] * Number(v.ap);
return [["Carne en crudo con hueso (kg)", kg, "num"], [D[2], Math.max(1, Math.ceil(kg / D[1])), "int"],
        ["Por adulto (g)", D[0] * Number(v.ap) * 1000, "int"], ["Raciones (los niños cuentan media)", v.ad + v.ni / 2, "num"],
        ["Tiempo de horno orientativo", D[3], "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuenta una cantidad de carne en crudo y con hueso por adulto y media por niño, y se ajusta según si hay muchos entrantes o el asado es casi lo único:</p>
<ul>
<li><strong>Cordero lechal</strong>: unos 500 g por adulto. Tiene mucho hueso y pierde bastante peso al asarse; un cuarto de lechal (1,3–1,8 kg) da para 2 o 3 personas.</li>
<li><strong>Cordero recental o pascual</strong>: unos 400 g por adulto, porque tiene más carne en proporción al hueso.</li>
<li><strong>Cochinillo</strong>: unos 650 g por adulto; uno de 4,5 kg da para unos 6–7 adultos.</li>
</ul>
<code class="formula">Kilos = (adultos + niños / 2) × kilos por adulto × ajuste de la comida</code>
<h2>Ejemplo</h2>
<p>Para 8 adultos y 2 niños con cordero lechal como plato principal: (8 + 1) × 0,5 = <strong>4,5 kg</strong>, es decir, 3 cuartos de lechal.</p>
<h2>Cómo interpretarlo</h2>
<p>Son cantidades generosas, pensadas para que no falte. Si el asador o la carnicería te dice que un cuarto es pequeño, ajusta con el peso total. Encarga la pieza con tiempo en Navidad y pide que te la partan si tu horno es pequeño. Los tiempos de horno son orientativos: dependen del tamaño de la pieza y de tu horno.</p>
""",
        "faq": [
            ("¿Para cuántas personas es un cuarto de lechal?", "Un cuarto de cordero lechal, de 1,3 a 1,8 kg, da para 2 o 3 personas si es el plato principal."),
            ("¿Para cuántos da un cochinillo?", "Un cochinillo de 4 a 5 kg da para unos 6 u 7 adultos, o para más si hay muchos entrantes."),
            ("¿Cuánto peso pierde el cordero al asarlo?", "Entre un 25 y un 35 % por el agua y la grasa que suelta. Además, una buena parte del peso es hueso, por eso se calcula tanto por persona."),
        ],
        "relacionadas": ["cantidad-carne-barbacoa-personas", "tiempo-coccion-carne", "temperatura-interna-carne", "tiempo-reposo-carne"],
    },
    {
        "slug": "bizcocho-molde-cantidades",
        "titulo": "Calculadora de cantidades de bizcocho según el tamaño del molde",
        "titulo_seo": "Cantidades de un bizcocho según el molde: huevos, harina, azúcar y levadura",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los huevos, la harina, el azúcar, el aceite, la leche y la levadura de un bizcocho para tu molde redondo, cuadrado, rectangular o de plum cake.",
        "palabras": ["cantidades bizcocho molde", "bizcocho molde 24 cm", "cuantos huevos bizcocho", "receta bizcocho segun molde", "bizcocho molde rectangular cantidades", "ingredientes bizcocho"],
        "intro": "Elige la forma del molde y pon sus medidas. La receta base es un bizcocho esponjoso sencillo de aceite y leche.",
        "campos": [
            {"id": "f", "etiqueta": "Forma del molde", "tipo": "opciones", "valor": "red",
             "opciones": [("red", "Redondo"), ("cua", "Cuadrado o rectangular"), ("plu", "Alargado de plum cake")]},
            {"id": "d", "etiqueta": "Diámetro", "valor": 24, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"f": {"red": "Diámetro", "cua": "Largo", "plu": "Largo"}}},
            {"id": "a", "etiqueta": "Ancho", "valor": 20, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"f": {"red": None, "cua": "Ancho", "plu": "Ancho"}}},
        ],
        "calculo": r"""
if (!(v.d > 0) || (v.f !== "red" && !(v.a > 0))) return "Pon las medidas del molde.";
var area = v.f === "red" ? Math.PI * Math.pow(v.d / 2, 2) : v.d * v.a;
var k = area / (Math.PI * 11 * 11);
if (v.f === "plu") k *= 1.5;
var h = 4 * k;
var hu = Math.max(1, Math.round(h));
return [["Huevos (medianos)", hu, "int"],
        ["Huevo exacto (g sin cáscara, 50 g por huevo)", h * 50, "num"],
        ["Harina de trigo (g)", 200 * k, "num"],
        ["Azúcar (g)", 200 * k, "num"],
        ["Aceite de girasol o de oliva suave (ml)", 100 * k, "num"],
        ["Leche (ml)", 120 * k, "num"],
        ["Levadura química (g)", 16 * k, "num"],
        ["Factor respecto a un molde redondo de 22 cm", k, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base es para un <strong>molde redondo de 22 cm</strong>: 4 huevos, 200 g de harina, 200 g de azúcar, 100 ml de aceite, 120 ml de leche y un sobre de levadura química (16 g). Para que el bizcocho salga con la misma altura, las cantidades se multiplican por la relación entre la superficie de tu molde y la del molde base:</p>
<code class="formula">Superficie del molde redondo = π × (diámetro / 2)²<br>Superficie del rectangular = largo × ancho<br>Factor = superficie de tu molde / 380 cm²</code>
<p>Los moldes de plum cake son estrechos y se llenan mucho más alto, así que su factor se multiplica por 1,5.</p>
<h2>Ejemplo</h2>
<p>Un molde redondo de 24 cm tiene π × 12² = 452 cm², un 19 % más que el de 22 cm. Lleva 4,8 huevos (en la práctica, <strong>5 huevos</strong>), 238 g de harina, 238 g de azúcar, 119 ml de aceite, 143 ml de leche y 19 g de levadura.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el número de huevos no sale redondo, redondea y ajusta un poco la leche: medio huevo más o menos no estropea el bizcocho. Llena el molde hasta la mitad o dos tercios como mucho, porque sube. Con un molde más grande el bizcocho tarda algo más en hacerse: pínchalo con un palillo en el centro y sácalo cuando salga limpio, normalmente a 180 °C entre 30 y 45 minutos.</p>
""",
        "faq": [
            ("¿Cuántos huevos lleva un bizcocho de molde de 24 cm?", "Con esta receta, unos 5 huevos, 240 g de harina y 240 g de azúcar. Un molde de 20 cm lleva unos 3 huevos."),
            ("¿Cómo adapto la receta a un molde rectangular?", "Calcula la superficie (largo × ancho) y compárala con la del molde de la receta. Un molde de 30 × 20 cm (600 cm²) lleva un 58 % más que uno redondo de 22 cm."),
            ("¿Cuánto tiempo de horno necesita un bizcocho?", "A 180 °C, con calor arriba y abajo, entre 30 y 45 minutos según el tamaño. Uno de plum cake, más alto, puede necesitar 50 o 60 minutos."),
        ],
        "relacionadas": ["cambiar-molde-receta", "escalar-receta", "sustituir-huevos", "horno-convencional-ventilador"],
    },
    {
        "slug": "caldo-huesos-proporciones",
        "titulo": "Calculadora de caldo casero: agua, huesos, carne y verduras",
        "titulo_seo": "Proporciones para hacer caldo casero de pollo, de huesos, de pescado o de verduras",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el agua, los huesos o la carne, las verduras y el tiempo para hacer los litros de caldo casero que quieres: pollo, ternera, pescado o verduras.",
        "palabras": ["proporcion caldo casero", "cuanta agua para caldo", "caldo de huesos cantidades", "caldo de pollo litros", "fumet pescado proporciones", "caldo de verduras cantidades"],
        "intro": "Elige el tipo de caldo y cuántos litros quieres que te queden al final.",
        "campos": [
            {"id": "l", "etiqueta": "Litros de caldo que quieres al final", "valor": 3, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "t", "etiqueta": "Tipo de caldo", "tipo": "opciones", "valor": "pol",
             "opciones": [("pol", "Pollo o gallina"), ("ter", "Huesos de ternera o cocido"), ("pes", "Pescado (fumet)"), ("ver", "Verduras")]},
            {"id": "olla", "etiqueta": "Cómo lo cueces", "tipo": "opciones", "valor": "nor",
             "opciones": [("nor", "Olla normal, a fuego suave"), ("exp", "Olla exprés")]},
        ],
        "calculo": r"""
if (!(v.l > 0)) return "Pon los litros de caldo que quieres.";
var D = {
  pol: {evap: 1.3, hu: 0.5, ver: 0.15, h: "2 a 3 horas", he: "40 minutos", nom: "Carcasas, alas o media gallina (kg)"},
  ter: {evap: 1.5, hu: 0.6, ver: 0.15, h: "4 a 6 horas", he: "1 hora y media", nom: "Huesos de ternera, rodilla y caña (kg)"},
  pes: {evap: 1.1, hu: 0.4, ver: 0.1, h: "25 a 30 minutos", he: "no recomendable (se enturbia)", nom: "Espinas y cabezas de pescado blanco (kg)"},
  ver: {evap: 1.2, hu: 0, ver: 0.5, h: "45 minutos a 1 hora", he: "15 minutos", nom: ""}
};
var d = D[v.t];
var evap = v.olla === "exp" ? 1.05 : d.evap;
var agua = v.l * evap;
var r = [["Agua al empezar (L)", agua, "num"]];
if (d.hu > 0) r.push([d.nom, agua * d.hu, "num"]);
var vk = agua * d.ver;
r.push(["Verduras en total (kg)", vk, "num"]);
r.push(["· Zanahoria (g)", vk * 1000 * 0.3, "num"]);
r.push(["· Puerro (g)", vk * 1000 * 0.3, "num"]);
r.push(["· Cebolla (g)", vk * 1000 * 0.25, "num"]);
r.push(["· Apio o chirivía (g)", vk * 1000 * 0.15, "num"]);
r.push(["Tiempo de cocción", v.olla === "exp" ? d.he : d.h, "texto"]);
r.push(["Sal al final, para probar (g, unos 6 g/L)", v.l * 6, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un caldo cocido a fuego suave pierde agua por evaporación, así que hay que empezar con más agua de la que quieres al final. Las proporciones de la calculadora son las habituales de la cocina casera:</p>
<ul>
<li><strong>Pollo o gallina</strong>: medio kilo de carcasas o carne con hueso por litro de agua; se empieza con un 30 % más de agua y se cuece de 2 a 3 horas.</li>
<li><strong>Huesos de ternera</strong>: 600 g de huesos por litro, un 50 % más de agua y de 4 a 6 horas, para sacar la gelatina.</li>
<li><strong>Pescado</strong>: 400 g de espinas y cabezas por litro y solo 25–30 minutos; si se cuece más, amarga.</li>
<li><strong>Verduras</strong>: medio kilo de verduras por litro y menos de una hora.</li>
</ul>
<p>En los caldos de carne y pescado se añaden unos 150 g de verduras por litro de agua (100 g en el de pescado), repartidos entre zanahoria, puerro, cebolla y apio. En la olla exprés casi no se evapora, así que basta con un 5 % más de agua.</p>
<h2>Ejemplo</h2>
<p>Para 3 litros de caldo de pollo en olla normal se empieza con 3 × 1,3 = <strong>3,9 L de agua</strong>, 1,95 kg de carcasas o gallina y unos 585 g de verduras (175 g de zanahoria, 175 g de puerro, 146 g de cebolla y 88 g de apio), y se cuece de 2 a 3 horas.</p>
<h2>Cómo interpretarlo</h2>
<p>Empieza siempre con agua fría y quita la espuma de los primeros minutos para que el caldo salga limpio. Que hierva muy suave, sin borbotones. Sala al final, cuando ya tengas los litros que querías, porque al reducirse se concentra la sal. Si queda menos caldo del previsto, añade agua caliente; si queda más, redúcelo a fuego vivo sin tapa.</p>
""",
        "faq": [
            ("¿Cuánta agua se pone para hacer caldo?", "Para un caldo de pollo en olla normal, alrededor de un 30 % más de los litros que quieres al final; para uno de huesos que cuece muchas horas, un 50 % más."),
            ("¿Cuántos huesos hacen falta por litro de caldo?", "Unos 500–600 g de huesos o carcasas por litro de agua. Con menos, el caldo queda flojo."),
            ("¿Cuánto tiempo se cuece un caldo de pescado?", "Entre 25 y 30 minutos desde que empieza a hervir. Más tiempo saca sabores amargos de las espinas."),
        ],
        "relacionadas": ["olla-express-tiempos", "coccion-legumbres", "salmuera-sal", "escalar-receta"],
    },
    {
        "slug": "masa-pan-hamburguesa",
        "titulo": "Calculadora de masa para panes de hamburguesa caseros",
        "titulo_seo": "Panes de hamburguesa caseros: harina, leche, mantequilla y levadura según las unidades",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, la mantequilla, el huevo, el azúcar, la sal y la levadura para hacer los panes de hamburguesa caseros que quieres.",
        "palabras": ["pan de hamburguesa casero", "masa pan hamburguesa cantidades", "pan brioche hamburguesa receta", "cuanta harina pan hamburguesa", "bollos hamburguesa caseros", "receta pan hamburguesa"],
        "intro": "Pon cuántos panes quieres y de qué tamaño. La receta es un pan tierno tipo brioche ligero.",
        "campos": [
            {"id": "n", "etiqueta": "Panes que quieres hacer", "valor": 8, "paso": 1, "min": 1},
            {"id": "g", "etiqueta": "Peso de cada bola de masa", "valor": 80, "paso": "any", "min": 20, "unidad": "g",
             "ayuda": "80 g da un pan normal de unos 10 cm; 60 g, uno pequeño; 100 g, uno grande."},
            {"id": "lev", "etiqueta": "Levadura", "tipo": "opciones", "valor": "fre",
             "opciones": [("fre", "Fresca de panadería"), ("sec", "Seca de panadería")]},
        ],
        "calculo": r"""
if (!(v.n >= 1) || !(v.g > 0)) return "Pon cuántos panes quieres y el peso de cada uno.";
var total = v.n * v.g;
var h = total / 1.82;
var r = [["Harina de fuerza (g)", h, "int"], ["Leche (ml)", h * 0.5, "int"], ["Mantequilla blanda (g)", h * 0.1, "int"],
         ["Huevo batido (g)", h * 0.1, "int"], ["Azúcar (g)", h * 0.06, "int"], ["Sal (g)", h * 0.02, "num"]];
r.push(v.lev === "fre" ? ["Levadura fresca (g)", h * 0.04, "num"] : ["Levadura seca (g)", h * 0.04 / 3, "num"]);
r.push(["Huevos (unos 50 g cada uno)", Math.max(1, Math.round(h * 0.1 / 50)), "int"]);
r.push(["Masa total (g)", total, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta se expresa en porcentaje sobre la harina, como hacen los panaderos: por cada 100 g de harina van 50 ml de leche, 10 g de mantequilla, 10 g de huevo, 6 g de azúcar, 2 g de sal y 4 g de levadura fresca. En total, 182 g de masa por cada 100 g de harina.</p>
<code class="formula">Masa total = panes × peso de cada bola<br>Harina = masa total / 1,82</code>
<p>La levadura seca es unas tres veces más concentrada que la fresca, así que se pone un tercio.</p>
<h2>Ejemplo</h2>
<p>Para 8 panes de 80 g hacen falta 640 g de masa: 640 / 1,82 = <strong>352 g de harina</strong>, 176 ml de leche, 35 g de mantequilla, 35 g de huevo (un huevo pequeño), 21 g de azúcar, 7 g de sal y 14 g de levadura fresca.</p>
<h2>Cómo interpretarlo</h2>
<p>Amasa la harina con la leche templada, el huevo, el azúcar y la levadura, y añade la sal y la mantequilla al final, hasta tener una masa fina y elástica. Deja que doble su volumen, divide en bolas del peso indicado, aplánalas un poco y déjalas fermentar de nuevo. Píntalas con huevo, pon sésamo si quieres y hornéalas a 190 °C unos 15 minutos. Si sobra parte del huevo, úsalo para pintar.</p>
""",
        "faq": [
            ("¿Cuánta harina hace falta para 6 panes de hamburguesa?", "Para 6 panes de 80 g, unos 264 g de harina de fuerza."),
            ("¿Cuánto pesa la masa de un pan de hamburguesa?", "Lo normal es entre 70 y 90 g por pan antes de hornear. Con 80 g sale un pan de unos 10 cm, que encaja con una hamburguesa de 150 g."),
            ("¿Puedo congelar los panes de hamburguesa?", "Sí: una vez fríos, congélalos en bolsa. Se descongelan en una hora a temperatura ambiente o unos minutos en el horno."),
        ],
        "relacionadas": ["porcentaje-panadero", "levadura-fresca-seca", "hidratacion-masa-pan", "cantidad-carne-barbacoa-personas"],
    },
    {
        "slug": "cantidad-arroz-con-leche",
        "titulo": "Calculadora de arroz con leche: cantidades por raciones",
        "titulo_seo": "Arroz con leche casero: cuánta leche, arroz y azúcar por persona",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la leche, el arroz, el azúcar, la canela y el limón para hacer arroz con leche casero según las raciones y si lo quieres más cremoso o más espeso.",
        "palabras": ["arroz con leche cantidades", "arroz con leche para 4 personas", "cuanto arroz por litro de leche", "proporcion arroz con leche", "arroz con leche cremoso", "receta arroz con leche asturiano"],
        "intro": "Pon cuántas raciones quieres y cómo te gusta la textura. La receta es la clásica: arroz redondo cocido despacio en leche entera con canela y piel de limón.",
        "campos": [
            {"id": "r", "etiqueta": "Raciones (cuencos de unos 180 g)", "valor": 6, "paso": 1, "min": 1},
            {"id": "tx", "etiqueta": "Textura", "tipo": "opciones", "valor": "100",
             "opciones": [("80", "Muy cremoso y caldoso (80 g de arroz por litro)"), ("100", "Cremoso clásico (100 g por litro)"), ("120", "Espeso, para cortar a cucharadas (120 g por litro)")]},
            {"id": "az", "etiqueta": "Dulzor", "tipo": "opciones", "valor": "100",
             "opciones": [("70", "Poco dulce (70 g de azúcar por litro)"), ("100", "Normal (100 g por litro)"), ("130", "Muy dulce (130 g por litro)")]},
        ],
        "calculo": r"""
if (!(v.r >= 1)) return "Pon cuántas raciones quieres.";
var L = v.r / 5.5, arroz = L * Number(v.tx), az = L * Number(v.az);
var min = 40 + Math.min(30, (L - 1) * 10);
return [["Leche entera (litros)", L, "num"], ["Arroz redondo (g)", arroz, "int"], ["Azúcar (g)", az, "int"],
        ["Ramas de canela", Math.max(1, Math.round(L)), "int"], ["Limones (solo la piel)", Math.max(0.5, Math.round(L) / 2), "num"],
        ["Mantequilla, opcional (g)", L * 15, "int"], ["Tiempo de cocción a fuego lento (min)", min, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de la proporción clásica: por cada <strong>litro de leche entera</strong>, 100 g de arroz redondo, 100 g de azúcar, una rama de canela y la piel de medio limón. Durante la cocción lenta la leche se reduce, y un litro da unas 5 o 6 raciones de 180 g.</p>
<code class="formula">Leche (l) = raciones / 5,5<br>Arroz (g) = leche × gramos por litro de la textura<br>Azúcar (g) = leche × gramos por litro del dulzor</code>
<p>El arroz espesa la leche al soltar almidón, así que con más arroz por litro queda más espeso. La mantequilla, que se añade al final, es opcional y le da más brillo y cremosidad.</p>
<h2>Ejemplo</h2>
<p>Para 6 raciones clásicas: 6 / 5,5 = <strong>1,1 litros de leche</strong>, 109 g de arroz, 109 g de azúcar, una rama de canela y la piel de medio limón. Cuece unos 40–45 minutos a fuego muy suave, removiendo a menudo.</p>
<h2>Cómo hacerlo</h2>
<p>Calienta la leche con la canela y la piel de limón (sin la parte blanca, que amarga). Cuando hierva, añade el arroz sin lavar y baja el fuego al mínimo. Remueve cada pocos minutos para que no se pegue. El azúcar va al final, en los últimos 5–10 minutos, porque si se pone al principio el grano se queda duro. Retira la canela y el limón, y deja templar: espesa bastante al enfriarse. Sirve con canela en polvo o con el azúcar quemado por encima.</p>
""",
        "faq": [
            ("¿Cuánto arroz se pone por litro de leche?", "Unos 100 g de arroz redondo por litro para un arroz con leche cremoso. Con 80 g queda más caldoso y con 120 g, espeso."),
            ("¿Por qué el azúcar se echa al final?", "Porque el azúcar dificulta que el grano absorba la leche: si se pone al principio, el arroz tarda más y puede quedar duro."),
            ("¿Qué arroz es mejor para arroz con leche?", "Un arroz redondo, que suelta almidón y queda meloso. El arroz largo o vaporizado queda suelto y no espesa la leche."),
        ],
        "relacionadas": ["escalar-receta", "arroz-agua-proporcion", "coste-receta-racion", "raciones-tarta"],
    },
    {
        "slug": "cantidad-gazpacho-salmorejo",
        "titulo": "Calculadora de gazpacho y salmorejo: ingredientes por litros",
        "titulo_seo": "Cuánto tomate, pan y aceite para un gazpacho o un salmorejo por litros",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el tomate, el pan, el aceite, el ajo, el vinagre y la sal para hacer gazpacho andaluz o salmorejo cordobés según los litros, y cuántas raciones salen.",
        "palabras": ["gazpacho cantidades", "salmorejo cantidades", "cuanto tomate para un litro de gazpacho", "salmorejo cordobes proporciones", "gazpacho para 10 personas", "cuantos kilos de tomate para salmorejo"],
        "intro": "Elige si es gazpacho o salmorejo y pon cuántos litros quieres. Si lo piensas por personas, cuenta un cuarto de litro por persona de gazpacho y 200 ml de salmorejo.",
        "campos": [
            {"id": "t", "etiqueta": "Qué vas a hacer", "tipo": "opciones", "valor": "gaz",
             "opciones": [("gaz", "Gazpacho andaluz"), ("sal", "Salmorejo cordobés")]},
            {"id": "l", "etiqueta": "Litros que quieres", "valor": 2, "paso": "any", "min": 0, "unidad": "l"},
        ],
        "calculo": r"""
if (!(v.l > 0)) return "Pon cuántos litros quieres.";
var L = v.l;
if (v.t === "sal") {
  var tom = L / 1.2;
  return [["Tomate maduro (kg)", tom, "num"], ["Pan de telera o de miga dura del día anterior (g)", tom * 200, "int"],
          ["Aceite de oliva virgen extra (ml)", tom * 100 / 0.916, "int"], ["Dientes de ajo", Math.max(1, Math.round(tom)), "int"],
          ["Sal (g)", tom * 5, "int"], ["Huevos duros para la guarnición", Math.ceil(L * 5 / 2), "int"],
          ["Jamón en taquitos para la guarnición (g)", L * 5 * 15, "int"], ["Raciones de 200 ml", L * 5, "num"]];
}
return [["Tomate maduro (kg)", L * 0.85, "num"], ["Pepino (g)", L * 100, "int"], ["Pimiento verde (g)", L * 50, "int"],
        ["Dientes de ajo", Math.max(1, Math.round(L * 0.5)), "int"], ["Pan del día anterior, opcional (g)", L * 30, "int"],
        ["Aceite de oliva virgen extra (ml)", L * 50, "int"], ["Vinagre de Jerez (ml)", L * 15, "int"], ["Sal (g)", L * 5, "int"],
        ["Agua fría, según la textura (ml)", L * 100, "int"], ["Vasos o platos de 250 ml", L * 4, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>salmorejo cordobés</strong> sigue la proporción tradicional de Córdoba: por cada kilo de tomate, 200 g de pan de telera, 100 g de aceite de oliva virgen extra, un diente de ajo y sal al gusto (aquí, 5 g). Con un kilo de tomate salen unos 1,2 litros.</p>
<p>Para el <strong>gazpacho andaluz</strong> se usa una proporción casera por litro: 850 g de tomate, 100 g de pepino, 50 g de pimiento verde, medio diente de ajo, 50 ml de aceite, 15 ml de vinagre, 5 g de sal y un poco de pan y agua para ajustar la textura.</p>
<code class="formula">Salmorejo: tomate (kg) = litros / 1,2<br>Gazpacho: tomate (kg) = litros × 0,85</code>
<h2>Ejemplo</h2>
<p>Para 2 litros de gazpacho: 1,7 kg de tomate, 200 g de pepino, 100 g de pimiento verde, un diente de ajo, 100 ml de aceite, 30 ml de vinagre y 10 g de sal. Salen 8 vasos. Para 2 litros de salmorejo: 1,67 kg de tomate, 333 g de pan, 182 ml de aceite, 2 dientes de ajo y 8 g de sal, para 10 cuencos.</p>
<h2>Cómo interpretarlo</h2>
<p>El sabor depende sobre todo del tomate: usa tomate muy maduro, de pera o de rama. Tritura primero el tomate con el ajo y la sal, añade el pan y, al final, el aceite en hilo para que emulsione. Pásalo por un colador fino si lo quieres sin pieles ni pepitas, y prueba al final el punto de sal y vinagre. Los dos están mejor después de unas horas en la nevera.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre gazpacho y salmorejo?", "El salmorejo lleva mucho más pan y aceite y no lleva pepino ni pimiento, así que queda espeso como una crema y se come con cuchara. El gazpacho es más líquido y se bebe."),
            ("¿Cuánto gazpacho por persona?", "Un vaso de 250 ml si es de entrante o para beber. Si es el plato principal en verano, calcula 350 ml."),
            ("¿Cuánto dura el gazpacho en la nevera?", "Unos 3 días bien tapado. El salmorejo, 2 o 3 días; la guarnición de huevo y jamón se añade al servir."),
        ],
        "relacionadas": ["escalar-receta", "salsa-tomate-reduccion", "cantidad-comida-fiesta", "coste-receta-racion"],
    },
    {
        "slug": "cantidad-cocido-madrileno-personas",
        "titulo": "Calculadora de cocido madrileño: ingredientes por personas",
        "titulo_seo": "Cuántos garbanzos y carne para un cocido madrileño según las personas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los garbanzos, las carnes, el chorizo, la morcilla, las verduras, los fideos y el agua para un cocido madrileño según las personas y el apetito.",
        "palabras": ["cocido madrileño cantidades", "cuantos garbanzos por persona cocido", "cocido para 6 personas", "ingredientes cocido madrileño", "cocido para 10 personas", "cuanta carne para un cocido"],
        "intro": "Pon cuántas personas vais a comer y si el cocido es el plato único de una comida de mucho apetito o una ración normal.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
            {"id": "ap", "etiqueta": "Apetito", "tipo": "opciones", "valor": "1",
             "opciones": [("0.8", "Poco apetito o hay más platos"), ("1", "Normal: sopa y vuelco"), ("1.25", "Mucho apetito o queréis que sobre")]},
        ],
        "calculo": r"""
var p = Math.round(v.p);
if (!(p >= 1)) return "Pon cuántas personas sois.";
var k = p * Number(v.ap);
return [["Garbanzos secos (g)", k * 80, "int"], ["Morcillo de ternera (g)", k * 100, "int"],
        ["Gallina o pollo (g)", k * 125, "int"], ["Tocino (g)", k * 30, "int"], ["Punta de jamón (g)", k * 25, "int"],
        ["Chorizo (g)", k * 40, "int"], ["Morcilla (g)", k * 30, "int"],
        ["Huesos de caña o de jamón", Math.max(1, Math.ceil(k / 4)), "int"],
        ["Patatas medianas", Math.ceil(k), "int"], ["Zanahorias", Math.max(1, Math.ceil(k / 2)), "int"],
        ["Repollo (g)", k * 100, "int"], ["Fideos finos para la sopa (g)", k * 20, "int"],
        ["Agua para empezar (litros)", k * 0.75, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan cantidades caseras por persona para un cocido completo, con sopa y vuelco: 80 g de garbanzos secos, 100 g de morcillo, 125 g de gallina o pollo, 30 g de tocino, 25 g de punta de jamón, 40 g de chorizo, 30 g de morcilla, una patata, media zanahoria, 100 g de repollo, 20 g de fideos y unos tres cuartos de litro de agua. Se pone un hueso de caña o de jamón por cada cuatro raciones. El apetito multiplica todo por 0,8, 1 o 1,25.</p>
<code class="formula">Cantidad = cantidad por persona × personas × apetito</code>
<h2>Ejemplo</h2>
<p>Para <strong>6 personas</strong> con apetito normal: 480 g de garbanzos, 600 g de morcillo, 750 g de gallina, 180 g de tocino, 150 g de punta de jamón, 240 g de chorizo, 180 g de morcilla, 2 huesos, 6 patatas, 3 zanahorias, 600 g de repollo, 120 g de fideos y unos 4,5 litros de agua.</p>
<h2>Cómo interpretarlo</h2>
<p>Los garbanzos se ponen en remojo la noche antes, con agua templada y una pizca de sal; al hidratarse pesan algo más del doble. El chorizo, la morcilla y el repollo se cuecen aparte para que el caldo no quede rojo ni amargue. Ve añadiendo agua caliente si se evapora mucha: lo que sobre de caldo se puede congelar para otra sopa.</p>
""",
        "faq": [
            ("¿Cuántos garbanzos se ponen por persona en un cocido?", "Unos 80 g de garbanzos secos por persona, que una vez remojados y cocidos son unos 200 g. Si hay mucho apetito, hasta 100 g."),
            ("¿Cuánta carne lleva un cocido para 4 personas?", "Con apetito normal, unos 400 g de morcillo, 500 g de gallina o pollo, 120 g de tocino y 100 g de punta de jamón, además de 160 g de chorizo y 120 g de morcilla."),
            ("¿Cuánto tarda en hacerse un cocido?", "Unas 3 horas a fuego lento en olla normal, y unos 40 o 45 minutos en olla rápida, más el tiempo de las verduras y la sopa."),
        ],
        "relacionadas": ["escalar-receta", "olla-express-tiempos", "cantidad-comida-fiesta", "coste-receta-racion"],
    },
    {
        "slug": "cantidad-alioli-mayonesa",
        "titulo": "Calculadora de mayonesa y alioli casero: huevo, aceite y ajo",
        "titulo_seo": "Cuánto aceite y cuántos huevos para una mayonesa o un alioli casero",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los huevos, el aceite, el ajo, el limón y la sal para una mayonesa, un alioli con huevo o un allioli tradicional según la cantidad que quieres.",
        "palabras": ["mayonesa casera cantidades", "cuanto aceite por huevo mayonesa", "alioli casero proporciones", "allioli tradicional ajo y aceite", "mayonesa para 10 personas", "cuantos huevos para mayonesa"],
        "intro": "Elige la salsa y pon cuánta quieres. Como referencia, una cucharada sopera colmada son unos 20 ml y para acompañar un plato se calculan unos 30 ml por persona.",
        "campos": [
            {"id": "t", "etiqueta": "Salsa", "tipo": "opciones", "valor": "may",
             "opciones": [("may", "Mayonesa"), ("ali", "Alioli con huevo"), ("tra", "Allioli tradicional, solo ajo y aceite")]},
            {"id": "ml", "etiqueta": "Cantidad de salsa", "valor": 250, "paso": "any", "min": 0, "unidad": "ml"},
        ],
        "calculo": r"""
if (!(v.ml > 0)) return "Pon cuánta salsa quieres.";
if (v.t === "tra") {
  var a = v.ml / 210 * 200;
  return [["Aceite de oliva (ml)", a, "int"], ["Dientes de ajo", Math.max(2, Math.round(a / 50)), "int"],
          ["Sal (g)", Math.max(1, a / 100), "num"], ["Raciones de 30 ml", v.ml / 30, "num"]];
}
var h = v.ml / 260, hu = Math.max(1, Math.ceil(h - 0.15));
var r = [["Huevos enteros (a temperatura ambiente)", hu, "int"], ["Aceite (ml)", v.ml / 260 * 200, "int"],
         ["Zumo de limón o vinagre (ml)", v.ml / 260 * 10, "int"], ["Sal (g)", Math.max(1, v.ml / 260 * 2), "num"]];
if (v.t === "ali") r.push(["Dientes de ajo", Math.max(1, Math.round(v.ml / 260 * 2)), "int"]);
r.push(["Raciones de 30 ml", v.ml / 30, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para la <strong>mayonesa</strong> se usa la proporción casera de un huevo entero (unos 50 g), 200 ml de aceite, 10 ml de zumo de limón o vinagre y 2 g de sal, que dan unos 260 ml de salsa. El <strong>alioli con huevo</strong> es lo mismo con dos dientes de ajo por huevo. El <strong>allioli tradicional</strong> se monta solo con ajo machacado y aceite: unos 4 dientes y 2 g de sal por cada 200 ml de aceite, para unos 210 ml de salsa.</p>
<code class="formula">Mayonesa: aceite (ml) = salsa (ml) × 200 / 260<br>Allioli: aceite (ml) = salsa (ml) × 200 / 210</code>
<h2>Ejemplo</h2>
<p>Para unos <strong>250 ml de mayonesa</strong>: un huevo, 192 ml de aceite, 10 ml de limón y 2 g de sal. Salen unas 8 raciones de 30 ml.</p>
<h2>Cómo interpretarlo</h2>
<p>Un solo huevo puede emulsionar mucho más aceite, pero la proporción de 200 ml queda estable y con buen sabor. Usa los ingredientes a la misma temperatura y añade el aceite poco a poco si la haces a mano; con batidora de vaso, deja la batidora en el fondo sin moverla hasta que espese. Con aceite de oliva suave o de girasol queda más fina; con virgen extra, más intensa y a veces amarga. La mayonesa casera lleva huevo crudo: guárdala en la nevera y tómala en el día.</p>
""",
        "faq": [
            ("¿Cuánto aceite se pone por huevo en una mayonesa?", "Unos 200 ml por huevo entero es una proporción segura. Con solo la yema, unos 150 ml."),
            ("¿Por qué se corta la mayonesa?", "Normalmente por echar el aceite demasiado rápido o por usar el huevo muy frío. Se arregla empezando con otro huevo y añadiendo la salsa cortada poco a poco."),
            ("¿Cuánto dura la mayonesa casera?", "Como lleva huevo crudo, lo recomendable es consumirla en el día y guardarla siempre en la nevera, sobre todo en verano."),
        ],
        "relacionadas": ["vinagreta-proporciones", "escalar-receta", "salsa-tomate-reduccion", "cantidad-comida-fiesta"],
    },
    {
        "slug": "masa-bunuelos-cantidades",
        "titulo": "Calculadora de buñuelos de viento: masa según las unidades",
        "titulo_seo": "Cuánta harina, leche, mantequilla y huevos para buñuelos de viento",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la leche, la harina, la mantequilla, los huevos, el azúcar y el relleno para hacer buñuelos de viento según cuántos quieres.",
        "palabras": ["buñuelos de viento receta cantidades", "masa de buñuelos proporciones", "cuantos buñuelos salen", "buñuelos de todos los santos", "buñuelos rellenos de crema cantidades", "masa choux cantidades"],
        "intro": "Pon cuántos buñuelos quieres. Las cantidades son para buñuelos pequeños, del tamaño de una nuez, hechos con dos cucharillas.",
        "campos": [
            {"id": "u", "etiqueta": "Buñuelos", "valor": 50, "paso": 1, "min": 1},
            {"id": "rel", "etiqueta": "Relleno", "tipo": "opciones", "valor": "cre",
             "opciones": [("no", "Sin relleno"), ("cre", "Crema pastelera"), ("nat", "Nata montada")]},
        ],
        "calculo": r"""
var u = Math.round(v.u);
if (!(u >= 1)) return "Pon cuántos buñuelos quieres.";
var k = u / 25;
var r = [["Leche o mitad leche y agua (ml)", k * 250, "int"], ["Harina de trigo (g)", k * 125, "int"],
         ["Mantequilla (g)", k * 50, "int"], ["Huevos L", Math.max(1, Math.round(k * 4)), "int"],
         ["Azúcar (g)", k * 12, "int"], ["Sal (g)", Math.max(1, k * 1), "num"],
         ["Aceite de girasol para freír (litros, mínimo)", Math.max(0.75, Math.min(1.5, 0.5 + k * 0.1)), "num"],
         ["Azúcar para rebozar (g)", k * 50, "int"]];
if (v.rel === "cre") { r.push(["Crema pastelera (g)", u * 12, "int"]); r.push(["Leche para la crema (ml)", u * 12 * 0.7, "int"]); }
if (v.rel === "nat") r.push(["Nata para montar (ml)", u * 12 / 2, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los buñuelos de viento se hacen con pasta choux. La receta base, para unos 25 buñuelos pequeños, lleva 250 ml de leche, 125 g de harina, 50 g de mantequilla, 4 huevos, 12 g de azúcar y una pizca de sal. Todo se multiplica por el número de buñuelos que quieres:</p>
<code class="formula">Factor = buñuelos / 25 → leche = 250 × factor; harina = 125 × factor; huevos = 4 × factor</code>
<p>Para el relleno se calculan unos 12 g de crema por buñuelo (la crema pastelera lleva unos 700 ml de leche por kilo). La nata montada dobla su volumen, así que basta la mitad de nata líquida.</p>
<h2>Ejemplo</h2>
<p>Para <strong>50 buñuelos</strong> rellenos de crema: 500 ml de leche, 250 g de harina, 100 g de mantequilla, 8 huevos, 24 g de azúcar y unos 600 g de crema pastelera, para la que hacen falta unos 420 ml de leche.</p>
<h2>Cómo interpretarlo</h2>
<p>Calienta la leche con la mantequilla, la sal y el azúcar; cuando hierva, echa la harina de golpe y remueve hasta que la masa se despegue del cazo. Deja templar y añade los huevos de uno en uno: la masa está lista cuando cae de la cuchara formando un pico. Puede que no necesites todos los huevos o que haga falta uno más, según su tamaño. Fríe en aceite no demasiado caliente (unos 160 °C) para que se inflen y se giren solos.</p>
""",
        "faq": [
            ("¿Cuántos buñuelos salen con un cuarto de litro de leche?", "Unos 25 buñuelos pequeños, del tamaño de una nuez."),
            ("¿Los buñuelos de viento llevan levadura?", "No hace falta: suben con el vapor del agua de la masa y los huevos. Algunas recetas añaden un poco de levadura química, pero la pasta choux bien hecha se infla sola."),
            ("¿Por qué mis buñuelos no se inflan?", "Suele ser por el aceite demasiado caliente, que dora la capa de fuera antes de que suba, o por una masa demasiado líquida por exceso de huevo."),
        ],
        "relacionadas": ["masa-churros-cantidades", "escalar-receta", "masa-crepes-cantidades", "coste-receta-racion"],
    },
    {
        "slug": "calcotada-cantidades-personas",
        "titulo": "Calculadora de calçotada: calçots, romesco, carne y pan por personas",
        "titulo_seo": "Cuántos calçots por persona: cantidades para una calçotada con salsa romesco y carne",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos calçots, manojos, salsa romesco, carne a la brasa, pan y vino hacen falta para una calçotada según las personas y el apetito.",
        "palabras": ["cuantos calçots por persona", "calçotada cantidades", "calçotada para 10 personas", "cuanta salsa romesco por persona", "manojo de calçots", "calcots por persona"],
        "intro": "Pon cuántos adultos y niños vienen, elige el apetito y si después de los calçots habrá carne a la brasa.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 10, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 0, "paso": 1, "min": 0},
            {"id": "ap", "etiqueta": "Apetito", "tipo": "opciones", "valor": "25",
             "opciones": [("15", "Poco: unos 15 calçots por adulto"), ("25", "Normal: unos 25 por adulto (un manojo)"), ("40", "Mucho: unos 40 por adulto")]},
            {"id": "carne", "etiqueta": "Segundo plato", "tipo": "opciones", "valor": "si",
             "opciones": [("si", "Sí: carne a la brasa (butifarra, cordero)"), ("no", "No: solo calçots y postre")]},
        ],
        "calculo": r"""
if (!(v.ad >= 0) || !(v.ni >= 0) || v.ad + v.ni <= 0) return "Pon cuántas personas vienen.";
var porAd = Number(v.ap), pers = v.ad + v.ni / 2;
var calcots = Math.ceil(v.ad * porAd + v.ni * porAd / 2);
var romesco = pers * (porAd * 4) / 1000;
var gCarne = v.carne === "si" ? (porAd >= 40 ? 200 : 300) : 0;
var r = [["Calçots", calcots, "int"], ["Manojos de 25 calçots", Math.ceil(calcots / 25), "int"],
         ["Salsa romesco o salvitxada (kg)", romesco, "num"],
         ["  Tomate maduro para asar (kg)", romesco * 0.45, "num"], ["  Almendra y avellana tostadas (g)", romesco * 150, "int"],
         ["  Aceite de oliva (litros)", romesco * 0.3, "num"], ["  Ñoras", Math.ceil(romesco * 8), "int"],
         ["  Cabezas de ajo para asar", Math.ceil(romesco * 2), "int"]];
if (gCarne) { r.push(["Carne en total (kg)", pers * gCarne / 1000, "num"]);
  r.push(["  Butifarra, 50 % (kg)", pers * gCarne / 2000, "num"]); r.push(["  Costillas o chuletas de cordero, 50 % (kg)", pers * gCarne / 2000, "num"]); }
r.push(["Pan (barras de 250 g)", Math.ceil(pers / 3), "int"]);
r.push(["Vino (botellas de 75 cl)", Math.ceil(v.ad * 0.4 / 0.75), "int"]);
return r;
""",
        "explicacion": """
<h2>Cuántos calçots por persona</h2>
<p>En una calçotada se calculan entre 15 y 40 calçots por adulto, y unos 25 en una comida normal, que es lo que trae un manojo. A los niños se les cuenta la mitad. Como los calçots se comen mojados en salsa, se cuentan unos 4 g de romesco por calçot:</p>
<code class="formula">Calçots = adultos × calçots por adulto + niños × la mitad<br>Romesco (kg) = personas × calçots por adulto × 4 g / 1.000</code>
<p>El desglose del romesco es orientativo (tomate asado, frutos secos, aceite, ñoras y ajo asado; se añade pan frito, vinagre y sal al gusto). Si hay carne después, se cuentan 300 g por adulto, o 200 g si el apetito es de muchos calçots, mitad butifarra y mitad cordero.</p>
<h2>Ejemplo</h2>
<p>10 adultos con apetito normal y carne: 250 calçots, es decir, <strong>10 manojos</strong>; 1 kg de romesco (unos 450 g de tomate, 150 g de almendra y avellana, 0,3 litros de aceite, 8 ñoras y 2 cabezas de ajo); 3 kg de carne a la brasa, 4 barras de pan y 6 botellas de vino.</p>
<h2>Cómo interpretarlo</h2>
<p>Los calçots se asan a fuego fuerte, mejor con sarmientos, hasta que la capa de fuera queda negra, y se envuelven en papel de periódico unos minutos para que acaben de hacerse. La temporada va de diciembre a abril, con el mejor momento en febrero y marzo.</p>
""",
        "faq": [
            ("¿Cuántos calçots se comen por persona?", "Unos 25 de media, un manojo por adulto. Los grandes aficionados llegan a 40 o más, y con mucha carne después bastan 15."),
            ("¿Cuánta salsa romesco por persona?", "Unos 100 g por adulto para 25 calçots. Haz algo más, porque también se usa con la carne."),
            ("¿Cuánta carne para una calçotada?", "Unos 300 g por adulto entre butifarra y cordero, o 200 g si se comen muchos calçots."),
        ],
        "relacionadas": ["cantidad-carne-barbacoa-personas", "cantidad-paella-personas", "escalar-receta", "coste-receta-racion"],
    },
    {
        "slug": "pulpo-a-la-gallega-cantidades",
        "titulo": "Calculadora de pulpo a la gallega: cantidad por persona y tiempo de cocción",
        "titulo_seo": "Pulpo a la gallega: cuánto pulpo por persona y cuánto tiempo cocerlo según el peso",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto pulpo crudo comprar por persona, el tiempo de cocción según el peso de cada pulpo y el pimentón, el aceite y los cachelos.",
        "palabras": ["cuanto pulpo por persona", "tiempo coccion pulpo", "cuanto tiempo cocer un pulpo de 2 kilos", "pulpo a la gallega cantidades", "cuanto merma el pulpo al cocer", "pulpo a feira"],
        "intro": "Pon cuántas personas comen, si es una tapa o el plato principal y cuánto pesa cada pulpo en crudo.",
        "campos": [
            {"id": "pers", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
            {"id": "rac", "etiqueta": "Tipo de ración", "tipo": "opciones", "valor": "150",
             "opciones": [("80", "Tapa o para compartir con otros platos"), ("150", "Ración normal"), ("250", "Plato principal y de buen comer")]},
            {"id": "kg", "etiqueta": "Peso de cada pulpo en crudo", "valor": 2, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "cach", "etiqueta": "Cachelos (patata cocida)", "tipo": "opciones", "valor": "si", "opciones": [("si", "Sí"), ("no", "No")]},
        ],
        "calculo": r"""
if (!(v.pers > 0)) return "Pon cuántas personas comen.";
if (!(v.kg > 0)) return "Pon cuánto pesa cada pulpo.";
if (v.kg > 6) return "Para pulpos de más de 6 kg el tiempo varía mucho: cuécelo por partes o pínchalo a menudo.";
var cocido = v.pers * Number(v.rac) / 1000, crudo = cocido / 0.55;
var n = Math.ceil(crudo / v.kg - 0.05);
var t = 10 + 13 * v.kg;
var r = [["Pulpo crudo necesario (kg)", crudo, "num"], ["Pulpos de ese peso", Math.max(1, n), "int"],
         ["Pulpo cocido que sale (kg)", cocido, "num"],
         ["Tiempo de cocción de cada pulpo (min)", t, "int"], ["Reposo en el agua tras apagar (min)", 10, "int"],
         ["Pimentón dulce y picante (g)", v.pers * 2, "int"], ["Aceite de oliva virgen extra (ml)", v.pers * 20, "int"],
         ["Sal gruesa (g)", v.pers * 3, "int"]];
if (v.cach === "si") r.push(["Patatas para cachelos (kg)", v.pers * 0.15, "num"]);
return r;
""",
        "explicacion": """
<h2>Cuánto pulpo por persona</h2>
<p>El pulpo pierde casi la mitad de su peso al cocerlo, porque suelta mucha agua. Aquí se cuenta que rinde un 55 % del peso en crudo: para servir 150 g de pulpo cocido por persona hay que comprar unos 270 g en crudo.</p>
<code class="formula">Pulpo crudo (kg) = personas × gramos cocidos por ración / 1.000 / 0,55</code>
<h2>Tiempo de cocción</h2>
<p>Como guía se usa unos 10 minutos más 13 minutos por kilo de cada pulpo, en agua hirviendo y después de «asustarlo» (meterlo y sacarlo tres veces): un pulpo de 1 kg, unos 23 minutos; uno de 2 kg, unos 36, y uno de 3 kg, unos 49. Después se deja reposar unos 10 minutos en el agua. Está hecho cuando un palillo entra con facilidad en la parte gruesa del tentáculo y la piel no se rompe. Si cueces varios pulpos a la vez en la misma olla, cuenta el tiempo del más grande.</p>
<h2>Ejemplo</h2>
<p>6 personas con ración normal: 0,9 kg de pulpo cocido, que salen de <strong>1,64 kg en crudo</strong>, es decir, un pulpo de 2 kg, que se cuece unos 36 minutos. Se sirve con unos 12 g de pimentón, 120 ml de aceite, sal gruesa y 900 g de patatas para los cachelos, cocidas en la misma agua del pulpo.</p>
""",
        "faq": [
            ("¿Cuánto tiempo hay que cocer un pulpo de 2 kilos?", "Unos 35–40 minutos en agua hirviendo y otros 10 de reposo. Pínchalo para comprobarlo: el palillo tiene que entrar sin resistencia."),
            ("¿Cuánto pulpo crudo por persona?", "Unos 150 g en crudo para una tapa, 270 g para una ración normal y 450 g si es el plato principal."),
            ("¿Hay que congelar el pulpo antes de cocerlo?", "Es lo habitual: congelarlo al menos 24–48 horas rompe las fibras y queda más tierno. El que se vende congelado ya viene así."),
        ],
        "relacionadas": ["coccion-marisco-tiempo", "escalar-receta", "coste-receta-racion", "cantidad-paella-personas"],
    },
    {
        "slug": "desalar-bacalao-tiempo",
        "titulo": "Calculadora para desalar bacalao: horas de remojo y cambios de agua",
        "titulo_seo": "Cuánto tiempo desalar el bacalao según el grosor: horas y cambios de agua",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántas horas hay que tener el bacalao en remojo para desalarlo según el grosor de la pieza, cuántas veces cambiar el agua y cuánta agua usar.",
        "palabras": ["cuanto tiempo desalar bacalao", "desalar bacalao", "horas desalar bacalao lomo", "cada cuanto cambiar agua bacalao", "desalar migas de bacalao", "remojo bacalao"],
        "intro": "Mide el grosor de la parte más gruesa de la pieza, elige el tipo de corte y pon los kilos de bacalao salado que vas a desalar.",
        "campos": [
            {"id": "corte", "etiqueta": "Tipo de pieza", "tipo": "opciones", "valor": "lomo",
             "opciones": [("lomo", "Lomo o morro (pieza gruesa)"), ("trozo", "Trozos o rodajas con espina"), ("migas", "Migas o desmigado")]},
            {"id": "cm", "etiqueta": "Grosor de la parte más gruesa", "valor": 3, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"corte": {"migas": None}}},
            {"id": "kg", "etiqueta": "Bacalao salado", "valor": 1, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Pon los kilos de bacalao.";
var h;
if (v.corte === "migas") h = 6;
else { if (!(v.cm > 0)) return "Pon el grosor de la pieza."; h = Math.max(12, Math.min(72, 16 * v.cm)); }
var cambios = Math.max(1, Math.ceil(h / 8) - 1);
return [["Horas de remojo en la nevera", h, "int"], ["Días aproximados", h / 24, "num"],
        ["Cambios de agua (uno cada 8 horas)", cambios, "int"], ["Agua fría en cada remojo (litros)", Math.max(2, v.kg * 4), "num"],
        ["Bacalao desalado y escurrido, aproximado (kg)", v.kg * 1.15, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La sal sale del bacalao por difusión, y tarda más cuanto más gruesa es la pieza. Como guía práctica se usan unas 16 horas por cada centímetro de grosor de la parte más gruesa, con un mínimo de 12 horas para piezas finas y un máximo de 72 horas. Las migas, al ser trozos pequeños, se desalan en unas 6 horas.</p>
<code class="formula">Horas de remojo ≈ 16 × grosor (cm), entre 12 y 72 horas</code>
<p>El agua se cambia cada 8 horas, porque cuando se carga de sal el bacalao deja de soltarla. Se usan al menos 4 litros de agua fría por kilo, con la pieza con la piel hacia arriba para que la sal caiga al fondo, y siempre dentro de la nevera. Al hidratarse, el bacalao gana algo de peso.</p>
<h2>Ejemplo</h2>
<p>1 kg de lomo de 3 cm de grosor: 16 × 3 = <strong>48 horas</strong>, es decir, 2 días, cambiando el agua 5 veces (cada 8 horas) y usando 4 litros cada vez.</p>
<h2>Cómo saber si está bien desalado</h2>
<p>Prueba un trocito crudo de la parte más gruesa antes de la última hora: debe tener un punto de sal suave. Si aún está salado, deja otro remojo de 6–8 horas. Si te pasas, queda soso, pero se puede corregir al cocinarlo con sal.</p>
""",
        "faq": [
            ("¿Cuánto tiempo hay que desalar el bacalao?", "Unas 48 horas para lomos gruesos de 3 cm, de 24 a 36 horas para piezas de 1,5 a 2 cm y unas 6 horas para las migas, cambiando el agua cada 8 horas."),
            ("¿Cada cuánto se cambia el agua del bacalao?", "Cada 8 horas aproximadamente, es decir, tres veces al día, siempre con agua fría y en la nevera."),
            ("¿Se puede desalar el bacalao más rápido?", "Cortándolo en trozos más pequeños se desala antes. No uses agua caliente: el bacalao se estropea y pierde textura."),
        ],
        "relacionadas": ["salmuera-sal", "escalar-receta", "conservacion-nevera", "coste-receta-racion"],
    },
    {
        "slug": "canapes-por-persona",
        "titulo": "Calculadora de canapés por persona para un cóctel o aperitivo",
        "titulo_seo": "Cuántos canapés por persona: aperitivo, cóctel o cena de picoteo según las horas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos canapés y aperitivos preparar por persona según si es un aperitivo antes de comer o un cóctel que sustituye a la comida, y su duración.",
        "palabras": ["cuantos canapes por persona", "canapes por persona coctel", "cuantos aperitivos por persona", "picoteo para 20 personas", "cuantas piezas por persona en un coctel", "canapes boda"],
        "intro": "Pon cuántos invitados vienen, si después habrá una comida o el cóctel es la comida, y cuántas horas dura.",
        "campos": [
            {"id": "pers", "etiqueta": "Invitados", "valor": 20, "paso": 1, "min": 1},
            {"id": "tipo", "etiqueta": "Tipo de evento", "tipo": "opciones", "valor": "cena",
             "opciones": [("aper", "Aperitivo antes de una comida o cena"), ("cena", "Cóctel o picoteo que sustituye a la comida")]},
            {"id": "horas", "etiqueta": "Duración", "valor": 2, "paso": "any", "min": 0, "unidad": "horas"},
        ],
        "calculo": r"""
if (!(v.pers > 0)) return "Pon cuántos invitados vienen.";
if (!(v.horas > 0)) return "Pon cuántas horas dura.";
var cena = v.tipo === "cena";
var h1 = Math.min(v.horas, 1), resto = Math.max(0, v.horas - 1);
var pp = cena ? 8 * h1 + 5 * resto : 5 * h1 + 2 * resto;
if (cena) pp = Math.max(pp, 12);
pp = Math.round(pp);
var dulces = cena ? 2 : 0, saladas = pp - dulces;
var r = [["Piezas por persona", pp, "int"], ["Piezas en total", pp * v.pers, "int"],
         ["  Frías (canapés, brochetas, tostas), 60 %", Math.round(saladas * 0.6 * v.pers), "int"],
         ["  Calientes (croquetas, empanadillas, minihamburguesas), 40 %", Math.round(saladas * 0.4 * v.pers), "int"]];
if (dulces) r.push(["  Dulces al final", dulces * v.pers, "int"]);
r.push(["Tipos distintos de pieza recomendados", cena ? Math.min(12, Math.max(6, Math.round(pp / 2))) : Math.min(6, Math.max(3, Math.round(pp / 2))), "int"]);
r.push(["Bebidas por persona (copas o vasos)", Math.ceil(2 + Math.max(0, v.horas - 1)), "int"]);
return r;
""",
        "explicacion": """
<h2>Cuántas piezas por persona</h2>
<p>La regla habitual en catering es contar más piezas en la primera hora, cuando los invitados llegan con hambre, y menos en las siguientes:</p>
<ul>
<li><strong>Aperitivo antes de comer:</strong> unas 5 piezas en la primera hora y 2 por cada hora más. No hay que llenar a nadie antes de sentarse.</li>
<li><strong>Cóctel que sustituye a la comida:</strong> unas 8 piezas en la primera hora y 5 por cada hora más, con un mínimo de 12 piezas, y un par de dulces al final.</li>
</ul>
<code class="formula">Piezas por persona = piezas de la 1.ª hora + piezas por hora extra × (horas − 1)</code>
<p>El reparto propuesto es un 60 % de piezas frías y un 40 % de calientes. Para las bebidas se cuentan dos copas en la primera hora y una por cada hora más.</p>
<h2>Ejemplo</h2>
<p>Un cóctel de 2 horas para 20 personas que sustituye a la cena: 8 + 5 = <strong>13 piezas por persona</strong> (más que el mínimo de 12), 260 en total. Son 11 saladas y 2 dulces por persona: unas 132 frías, 88 calientes y 40 dulces, con unos 7 tipos distintos.</p>
<h2>Cómo interpretarlo</h2>
<p>Si los canapés son grandes (minibocadillos, cucharitas con guiso) cuenta menos piezas; si son de un bocado, alguna más. En bodas y eventos con barra libre después, suele quedar corto el salado: compensa con una mesa de quesos o embutidos.</p>
""",
        "faq": [
            ("¿Cuántos canapés por persona en un aperitivo?", "De 4 a 6 piezas por persona si después hay comida o cena, y no más de 8 aunque dure algo más de una hora."),
            ("¿Cuántos canapés por persona si no hay cena?", "Entre 12 y 18 piezas por persona para un cóctel de 2 a 3 horas que sustituye a la cena."),
            ("¿Cuántos tipos de canapés hay que preparar?", "De 3 a 6 tipos para un aperitivo y de 6 a 12 para un cóctel completo, mezclando frío, caliente y algún dulce."),
        ],
        "relacionadas": ["cantidad-carne-barbacoa-personas", "escalar-receta", "coste-receta-racion", "cantidad-cava-uvas-nochevieja"],
    },
    {
        "slug": "cantidad-sangria-jarra",
        "titulo": "Calculadora de sangría: vino, fruta, azúcar y refresco según los litros",
        "titulo_seo": "Cómo hacer sangría para X personas: litros de vino, refresco, fruta y azúcar",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el vino, la gaseosa, el licor, la fruta y el azúcar para una sangría según los invitados o los litros, y cuántos grados de alcohol tendrá.",
        "palabras": ["como hacer sangria", "sangria para 10 personas", "cantidades sangria", "receta sangria litros", "cuanto vino para sangria", "grados sangria casera"],
        "intro": "Pon cuántas personas beben y cuántos vasos tomará cada una, o pon directamente los litros. Elige si lleva licor.",
        "campos": [
            {"id": "modo", "etiqueta": "Calcular por", "tipo": "opciones", "valor": "pers", "opciones": [("pers", "Personas"), ("litros", "Litros de sangría")]},
            {"id": "pers", "etiqueta": "Personas", "valor": 10, "paso": 1, "min": 0, "segun": {"modo": {"litros": None}}},
            {"id": "vasos", "etiqueta": "Vasos de 200 ml por persona", "valor": 2, "paso": "any", "min": 0, "segun": {"modo": {"litros": None}}},
            {"id": "litros", "etiqueta": "Litros de sangría", "valor": 3, "paso": "any", "min": 0, "segun": {"modo": {"pers": None}}},
            {"id": "licor", "etiqueta": "Licor", "tipo": "opciones", "valor": "si",
             "opciones": [("si", "Con un chorrito de brandy, ron o licor de naranja"), ("no", "Sin licor")]},
            {"id": "gv", "etiqueta": "Graduación del vino", "valor": 13, "paso": "any", "min": 0, "max": 20, "unidad": "% vol"},
        ],
        "calculo": r"""
var L = v.modo === "pers" ? v.pers * v.vasos * 0.2 : v.litros;
if (!(L > 0)) return v.modo === "pers" ? "Pon las personas y los vasos por persona." : "Pon los litros de sangría.";
var lic = v.licor === "si" ? 0.05 : 0;
var vino = L * 0.62, gas = L * (0.25 + (0.05 - lic)), zumo = L * 0.08, licor = L * lic;
var grados = (vino * v.gv + licor * 38) / L;
var r = [["Sangría (litros)", L, "num"], ["Vino tinto joven (litros)", vino, "num"], ["Botellas de vino de 75 cl", Math.ceil(vino / 0.75 - 0.05), "int"],
         ["Gaseosa o refresco de limón (litros)", gas, "num"], ["Zumo de naranja (litros)", zumo, "num"]];
if (lic) r.push(["Brandy, ron o licor de naranja (ml)", licor * 1000, "int"]);
r.push(["Azúcar (g)", L * 35, "int"]);
r.push(["Naranjas", Math.ceil(L * 0.7), "int"], ["Limones", Math.ceil(L * 0.5), "int"],
       ["Melocotones o manzanas", Math.ceil(L * 0.7), "int"], ["Ramas de canela", Math.ceil(L / 2), "int"],
       ["Graduación aproximada", grados, "pct"]);
return r;
""",
        "explicacion": """
<h2>Las proporciones</h2>
<p>Una sangría equilibrada lleva, por cada litro, unos 620 ml de vino tinto joven, 250 ml de gaseosa o refresco de limón, 80 ml de zumo de naranja y 50 ml de un licor como brandy, ron o licor de naranja (o 50 ml más de gaseosa si no lleva licor). Se endulza con unos 35 g de azúcar por litro y se añade fruta troceada y canela.</p>
<code class="formula">Litros = personas × vasos × 0,2<br>Graduación ≈ (vino × grados del vino + licor × 38) / litros totales</code>
<h2>Ejemplo</h2>
<p>10 personas que toman 2 vasos cada una necesitan 4 litros de sangría: <strong>2,48 litros de vino</strong> (4 botellas, con algo de sobra), 1 litro de gaseosa, 0,32 litros de zumo, 200 ml de licor, 140 g de azúcar, 3 naranjas, 2 limones, 3 melocotones o manzanas y 2 ramas de canela. Con un vino de 13 %, la sangría queda en torno al 10 %.</p>
<h2>Cómo prepararla</h2>
<p>Disuelve el azúcar en el vino con el zumo, el licor, la fruta y la canela, y déjala macerar en la nevera al menos 2 horas. Añade la gaseosa y el hielo justo antes de servir, para que no pierda el gas ni se agüe. Aunque sea fresca y dulce, tiene casi tanto alcohol como el vino: no se la sirvas a menores ni a quien vaya a conducir.</p>
""",
        "faq": [
            ("¿Cuánta sangría por persona?", "Unos 400 ml, dos vasos, en una comida. En una fiesta larga en verano, cuenta de 3 a 4 vasos por persona."),
            ("¿Cuántas botellas de vino para 5 litros de sangría?", "Unos 3,1 litros de vino: 4 botellas de 75 cl y un poco de una quinta. Si usas solo 4 botellas, queda algo más suave."),
            ("¿Cuántos grados tiene la sangría?", "Una sangría casera con vino de 13 % y un chorrito de licor tiene alrededor de 9–10 % vol; sin licor, unos 8 %."),
        ],
        "relacionadas": ["cantidad-cava-uvas-nochevieja", "canapes-por-persona", "escalar-receta", "alcohol-en-sangre"],
    },
    {
        "slug": "cantidad-marisco-personas",
        "titulo": "Calculadora de marisco por persona",
        "titulo_seo": "Cuánto marisco por persona: gambas, langostinos, mejillones y más para Navidad o una mariscada",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos kilos de gambas, langostinos, mejillones, almejas y cigalas o nécoras comprar según las personas y si el marisco es entrante o plato principal.",
        "palabras": ["cuanto marisco por persona", "gambas por persona", "langostinos por persona navidad", "mariscada para 6 personas", "cuantos kilos de marisco", "marisco nochebuena cantidades"],
        "intro": "Pon cuántos adultos y niños comen, y elige si el marisco es un entrante, el plato fuerte o una mariscada completa.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 6, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 0, "paso": 1, "min": 0},
            {"id": "tipo", "etiqueta": "El marisco es…", "tipo": "opciones", "valor": "350",
             "opciones": [("200", "Un entrante entre otros platos (200 g por adulto)"), ("350", "El plato principal (350 g por adulto)"), ("600", "Una mariscada: casi lo único (600 g por adulto)")]},
        ],
        "calculo": r"""
if (!(v.ad >= 0) || !(v.ni >= 0) || v.ad + v.ni <= 0) return "Pon cuántas personas comen.";
var g = Number(v.tipo), kg = (v.ad * g + v.ni * g / 2) / 1000;
return [["Marisco en total, con cáscara (kg)", kg, "num"],
        ["Gambas y langostinos, 40 % (kg)", kg * 0.40, "num"],
        ["Mejillones, 25 % (kg)", kg * 0.25, "num"],
        ["Almejas, berberechos o navajas, 15 % (kg)", kg * 0.15, "num"],
        ["Cigalas, nécoras o bogavante, 20 % (kg)", kg * 0.20, "num"],
        ["Parte comestible aproximada (kg)", kg * 0.35, "num"],
        ["Sal para cocer en agua (g por litro)", 35, "int"]];
""",
        "explicacion": """
<h2>Cuánto marisco por persona</h2>
<p>El marisco se compra con cáscara, y la parte que se come es poca: en gambas y langostinos alrededor de la mitad, y en mejillones, almejas y crustáceos grandes, bastante menos. Por eso se cuenta en peso bruto por adulto, y la mitad por niño:</p>
<ul>
<li><strong>200 g</strong> si es un entrante y después hay más platos.</li>
<li><strong>350 g</strong> si es el plato principal.</li>
<li><strong>600 g</strong> en una mariscada en la que el marisco es casi lo único.</li>
</ul>
<code class="formula">Marisco (kg) = (adultos × gramos + niños × la mitad) / 1.000</code>
<p>El reparto (40 % de gambas y langostinos, 25 % de mejillones, 15 % de almejas o similares y 20 % de cigalas, nécoras o bogavante) es una propuesta variada; ajústalo a lo que os guste manteniendo el total. Para cocerlo se usan unos 35 g de sal por litro de agua, como el agua de mar.</p>
<h2>Ejemplo</h2>
<p>6 adultos con el marisco como plato principal: 6 × 350 = <strong>2,1 kg de marisco</strong>: 840 g de gambas y langostinos, 525 g de mejillones, 315 g de almejas y 420 g de cigalas o nécoras. Se comen unos 735 g.</p>
<h2>Consejos</h2>
<p>Antes de Navidad los precios suben mucho: el marisco congelado o cocido en origen, comprado con antelación, suele salir más barato y da buen resultado. Descongélalo en la nevera, sin agua, la víspera.</p>
""",
        "faq": [
            ("¿Cuántas gambas o langostinos por persona?", "Como entrante, unos 100 g por persona, de 4 a 6 langostinos medianos. Si es el plato fuerte, unos 150 g o más."),
            ("¿Cuánto marisco por persona en Nochebuena?", "Si hay más platos, unos 200–250 g por adulto con cáscara. Si es la cena principal, unos 350 g."),
            ("¿Cuántos mejillones por persona?", "Como entrante, unos 250 g por persona, una docena larga. Como plato principal, unos 500 g."),
        ],
        "relacionadas": ["coccion-marisco-tiempo", "canapes-por-persona", "cantidad-cava-uvas-nochevieja", "cantidad-carne-barbacoa-personas"],
    },
    {
        "slug": "galletas-caseras-cantidades",
        "titulo": "Calculadora de galletas de mantequilla caseras: cantidades por número de galletas",
        "titulo_seo": "Galletas de mantequilla caseras: harina, mantequilla, azúcar y huevo para X galletas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la mantequilla, el azúcar y el huevo para hacer las galletas de mantequilla que quieras, según su tamaño, con el tiempo de horno.",
        "palabras": ["galletas de mantequilla receta cantidades", "galletas caseras para 50", "masa de galletas proporciones", "receta galletas 3 2 1", "cuantas galletas salen de 500 g de harina", "galletas navidad caseras"],
        "intro": "Pon cuántas galletas quieres y su tamaño. La receta es la clásica de mantequilla: sirve para cortar con moldes o hacer bolitas aplastadas.",
        "campos": [
            {"id": "n", "etiqueta": "Número de galletas", "valor": 40, "paso": 1, "min": 1},
            {"id": "tam", "etiqueta": "Tamaño de cada galleta", "tipo": "opciones", "valor": "15",
             "opciones": [("10", "Pequeña: unos 4 cm (10 g de masa)"), ("15", "Mediana: unos 6 cm (15 g de masa)"), ("25", "Grande: unos 8 cm (25 g de masa)")]},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas galletas quieres.";
var masa = v.n * Number(v.tam);
var huevos = masa * 0.077 / 50;
return [["Masa total (g)", masa, "int"], ["Harina de trigo normal (g)", masa * 0.46, "int"],
        ["Mantequilla blanda (g)", masa * 0.307, "int"], ["Azúcar glas o normal (g)", masa * 0.154, "int"],
        ["Huevo (g)", masa * 0.077, "int"], ["Huevos de 50 g sin cáscara, aproximado", huevos < 0.75 ? "Menos de 1: bate un huevo y usa los gramos de arriba" : Math.round(huevos * 2) / 2 + "", "texto"],
        ["Sal (g)", Math.max(1, Math.round(masa * 0.002)), "int"],
        ["Horno", "180 °C, de " + (Number(v.tam) >= 25 ? "13 a 16" : Number(v.tam) <= 10 ? "8 a 10" : "10 a 13") + " minutos, hasta que se doren los bordes", "texto"]];
""",
        "explicacion": """
<h2>Las proporciones</h2>
<p>La galleta de mantequilla clásica sigue la regla 3-2-1: 3 partes de harina, 2 de mantequilla y 1 de azúcar, más un huevo por cada 300 g de harina para ligar la masa. En peso, la masa queda así:</p>
<code class="formula">Harina 46 % · Mantequilla 30,7 % · Azúcar 15,4 % · Huevo 7,7 %</code>
<p>La cantidad de masa es el número de galletas por los gramos de cada una: 10 g para una galleta pequeña, 15 g para una mediana y 25 g para una grande. El huevo se redondea a medios huevos; si sale menos de uno, bate un huevo y usa solo los gramos indicados.</p>
<h2>Ejemplo</h2>
<p>40 galletas medianas: 40 × 15 = 600 g de masa, con <strong>276 g de harina</strong>, 184 g de mantequilla, 92 g de azúcar y 46 g de huevo, es decir, un huevo. Se hornean a 180 °C unos 10–13 minutos.</p>
<h2>Cómo hacerlas</h2>
<p>Bate la mantequilla blanda con el azúcar, añade el huevo y la sal, y después la harina, sin amasar demasiado. Deja la masa 30 minutos en la nevera, estírala a unos 5 mm y corta las galletas. Recién salidas del horno están blandas: déjalas enfriar en la bandeja unos minutos para que endurezcan.</p>
""",
        "faq": [
            ("¿Cuántas galletas salen con 500 g de harina?", "Con esta receta, unos 1.090 g de masa: unas 72 galletas medianas de 15 g o unas 43 grandes."),
            ("¿Qué es la receta de galletas 3-2-1?", "Una proporción clásica: 3 partes de harina, 2 de mantequilla y 1 de azúcar, en peso. Es la base de las galletas de mantequilla y de la masa sablé."),
            ("¿Por qué se me extienden las galletas en el horno?", "Normalmente porque la mantequilla estaba demasiado blanda o la masa no se enfrió. Mete las galletas cortadas 15 minutos en la nevera antes de hornearlas."),
        ],
        "relacionadas": ["escalar-receta", "gramos-tazas-cocina", "sustituir-huevos", "mantequilla-aceite"],
    },
    {
        "slug": "cantidad-fideua-personas",
        "titulo": "Calculadora de fideuá por personas: fideos, caldo, marisco y paellera",
        "titulo_seo": "Cuántos fideos para una fideuá: cantidades por persona, caldo y tamaño de paellera",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los fideos, el caldo de pescado, las gambas, la sepia y el tamaño de la paellera para una fideuá según las personas.",
        "palabras": ["fideua para 4 personas", "cuantos fideos por persona fideua", "cantidades fideua", "caldo para fideua", "fideua paellera tamaño", "fideua para 10 personas"],
        "intro": "Pon cuántas personas comen y los gramos de fideos por persona. Te damos la lista de la compra y la paellera que necesitas.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "gp", "etiqueta": "Fideos por persona", "valor": 90, "paso": "any", "min": 0, "unidad": "g", "ayuda": "90–100 g si es el plato principal; 60–70 g si hay entrantes."},
            {"id": "fid", "etiqueta": "Fideo", "tipo": "opciones", "valor": "2.5",
             "opciones": [("2.5", "Fideo de fideuá (n.º 2, fino)"), ("2.8", "Fideo grueso con agujero (n.º 4)")]},
        ],
        "calculo": r"""
if (!(v.p > 0) || !(v.gp > 0)) return "Pon las personas y los fideos por persona.";
var p = v.p, f = p * v.gp, caldo = f * Number(v.fid) / 1000;
var P = [[30, 2], [34, 3], [38, 4], [42, 5], [46, 6], [50, 8], [55, 10], [60, 12], [65, 15], [70, 18], [80, 25], [90, 32], [100, 40]];
var d = "más de 100 cm (o dos paelleras)";
for (var i = 0; i < P.length; i++) if (P[i][1] >= p) { d = P[i][0] + " cm"; break; }
return [["Fideos (g)", Math.round(f), "int"], ["Caldo de pescado o fumet (litros)", caldo, "num"], ["Paellera recomendada (diámetro)", d, "texto"],
        ["Gambas o langostinos (g)", p * 75, "int"], ["Sepia o calamar (g)", p * 75, "int"], ["Rape o pescado blanco, opcional (g)", p * 50, "int"],
        ["Tomate rallado (g)", p * 25, "int"], ["Aceite de oliva (ml)", p * 20, "int"], ["Ajos", Math.max(1, Math.ceil(p / 2)), "int"],
        ["Alioli para acompañar (g)", p * 30, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de los gramos de fideos por persona. El caldo de pescado es unas 2,5 veces el peso de los fideos finos de fideuá y algo más con el fideo grueso de agujero, que absorbe más. Es menos caldo que en una paella, porque el fideo se hace antes y debe quedar seco y tostado.</p>
<code class="formula">Fideos = personas × gramos por persona<br>Caldo (L) = fideos (g) × 2,5 / 1.000</code>
<p>Por persona se cuentan 75 g de gambas, 75 g de sepia o calamar, 50 g de rape opcional, 25 g de tomate, 20 ml de aceite y 30 g de alioli. La paellera crece con las personas, igual que en la paella, para que los fideos queden en una capa fina.</p>
<h2>Ejemplo</h2>
<p>Para 4 personas con 90 g de fideo fino: 360 g de fideos, <strong>0,9 litros de caldo</strong> y una paellera de 38 cm, con 300 g de gambas y 300 g de sepia.</p>
<h2>Consejos</h2>
<p>Tuesta los fideos en el aceite antes de añadir el caldo: así no se empastan. Cuando se haya consumido el caldo, deja la paellera unos minutos en el horno o bajo el grill para que los fideos se levanten y queden de punta, como en Gandia.</p>
""",
        "faq": [
            ("¿Cuántos fideos por persona para una fideuá?", "Unos 90–100 g por persona si es el plato principal y 60–70 g si hay entrantes."),
            ("¿Cuánto caldo lleva una fideuá para 4?", "Con 360–400 g de fideo fino, entre 0,9 y 1 litro de caldo de pescado, añadido caliente."),
            ("¿Qué fideo se usa para la fideuá?", "El tradicional es el fideo n.º 2, fino y corto. El fideo grueso con agujero (n.º 4) también se usa y necesita algo más de caldo."),
        ],
        "relacionadas": ["cantidad-paella-personas", "cantidad-marisco-personas", "cantidad-pasta-arroz-por-persona", "arroz-agua-proporcion"],
    },
    {
        "slug": "yogur-casero-proporciones",
        "titulo": "Calculadora de yogur casero: leche, yogur y tarros",
        "titulo_seo": "Yogur casero: cuánta leche, cuánto yogur de inicio y cuántos tarros salen",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto yogur de inicio, leche en polvo y azúcar necesitas para hacer yogur casero con los litros de leche que tengas, y cuántos tarros salen.",
        "palabras": ["yogur casero proporciones", "cuanto yogur por litro de leche", "yogur casero yogurtera", "como hacer yogur casero cantidades", "yogur casero espeso leche en polvo", "tarros de yogur con un litro"],
        "intro": "Pon la leche que vas a usar, el tamaño de los tarros y cómo te gusta el yogur. El azúcar es opcional (también puedes endulzarlo al comerlo).",
        "campos": [
            {"id": "l", "etiqueta": "Leche", "valor": 1, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "tar", "etiqueta": "Capacidad de cada tarro", "valor": 125, "paso": "any", "min": 0, "unidad": "ml"},
            {"id": "tex", "etiqueta": "Textura", "tipo": "opciones", "valor": "0", "opciones": [("0", "Normal, solo leche y yogur"), ("30", "Más espeso, con leche en polvo"), ("50", "Muy espeso, tipo griego, con más leche en polvo")]},
            {"id": "az", "etiqueta": "Azúcar por litro (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.l > 0)) return "Pon los litros de leche.";
if (!(v.tar > 0)) return "Pon la capacidad de los tarros.";
var yog = 125 * v.l, lp = Number(v.tex) * v.l, az = (v.az || 0) * v.l;
var vol = v.l * 1000 + yog;
return [["Yogur natural de inicio (g)", yog, "int"],
        ["Yogures naturales de 125 g", Math.ceil(v.l - 1e-9), "int"],
        ["Leche en polvo (g)", lp, "int"],
        ["Azúcar (g)", az, "int"],
        ["Tarros que salen", Math.floor(vol / v.tar), "int"],
        ["Yogur que sale (ml, aprox.)", vol, "int"],
        ["Temperatura para fermentar", "40–45 °C", "texto"],
        ["Tiempo de fermentación", "6 a 10 horas (8 h en yogurtera)", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La proporción clásica es <strong>un yogur natural de 125 g por cada litro de leche</strong>. El yogur aporta las bacterias (Lactobacillus bulgaricus y Streptococcus thermophilus) que convierten la lactosa en ácido láctico y espesan la leche.</p>
<code class="formula">yogur de inicio = 125 g × litros<br>leche en polvo = 30 a 50 g × litros (opcional)<br>tarros = (leche + yogur) / capacidad del tarro</code>
<h2>Ejemplo</h2>
<p>Con 1 litro de leche y un yogur natural salen unos 1.125 ml de yogur: <strong>9 tarros de 125 ml</strong>. Para hacerlo más espeso, añade 30 g de leche en polvo (unas 3 cucharadas).</p>
<h2>Cómo se hace</h2>
<p>Templa la leche a unos 40–45 °C (si es leche fresca, hiérvela antes y déjala enfriar), mezcla bien el yogur y, si quieres, la leche en polvo y el azúcar, reparte en los tarros y mantenlos a esa temperatura de 6 a 10 horas, en yogurtera o en el horno apagado con la luz encendida. Cuanto más tiempo, más ácido y firme queda. Después, a la nevera; aguanta bien unos 7 a 10 días. Guarda un yogur de cada tanda para la siguiente.</p>
""",
        "faq": [
            ("¿Cuánto yogur se pone por litro de leche?", "Un yogur natural de 125 g por litro. Poner más no lo hace mejor: a veces queda más ácido y con suero."),
            ("¿Por qué mi yogur casero queda líquido?", "Normalmente porque la temperatura fue demasiado baja o alta (por encima de 50 °C las bacterias mueren), porque el yogur de inicio no tenía bacterias vivas o porque fermentó poco tiempo."),
            ("¿Se puede hacer con leche desnatada?", "Sí, pero queda más líquido. Añadir 30 a 50 g de leche en polvo por litro ayuda a que espese."),
        ],
        "relacionadas": ["escalar-receta", "coste-receta-racion", "conservacion-nevera", "calorias-receta"],
    },
    {
        "slug": "kombucha-casera-proporciones",
        "titulo": "Calculadora de kombucha casera: té, azúcar y líquido de arranque",
        "titulo_seo": "Kombucha casera: cuánto té, azúcar y kombucha madre por litro",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el té, el azúcar y la kombucha de arranque para hacer kombucha casera con los litros que quieras, y cuántas botellas salen para la segunda fermentación.",
        "palabras": ["kombucha casera proporciones", "cuanto azucar lleva la kombucha", "kombucha por litro te azucar", "como hacer kombucha cantidades", "scoby kombucha liquido iniciador", "segunda fermentacion kombucha"],
        "intro": "Pon los litros de kombucha que quieres preparar y el tamaño de las botellas. Necesitas un scoby (la «madre») con algo de kombucha ya fermentada.",
        "campos": [
            {"id": "l", "etiqueta": "Kombucha que vas a preparar", "valor": 2, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "te", "etiqueta": "Té", "tipo": "opciones", "valor": "5", "opciones": [("5", "Té negro o verde normal (5 g por litro)"), ("7", "Más intenso (7 g por litro)"), ("4", "Suave (4 g por litro)")]},
            {"id": "az", "etiqueta": "Azúcar por litro", "valor": 70, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "ar", "etiqueta": "Kombucha de arranque", "valor": 10, "paso": "any", "min": 0, "max": 50, "unidad": "%"},
            {"id": "bot", "etiqueta": "Capacidad de cada botella", "valor": 500, "paso": "any", "min": 0, "unidad": "ml"},
        ],
        "calculo": r"""
if (!(v.l > 0)) return "Pon los litros que quieres preparar.";
if (!(v.bot > 0)) return "Pon la capacidad de las botellas.";
if (!(v.ar >= 5 && v.ar <= 50)) return "Usa entre un 5 y un 50 % de kombucha de arranque (lo normal es un 10 %).";
var ml = v.l * 1000, arr = ml * v.ar / 100, agua = ml - arr;
var r = [["Agua (ml)", agua, "int"],
         ["Kombucha de arranque (ml)", arr, "int"],
         ["Té (g)", Number(v.te) * agua / 1000, "num"],
         ["Bolsitas de té de 2 g", Math.ceil(Number(v.te) * agua / 1000 / 2 - 1e-9), "int"],
         ["Azúcar (g)", v.az * agua / 1000, "int"],
         ["Botellas para la segunda fermentación", Math.floor((ml - arr) / v.bot), "int"],
         ["Kombucha que guardas para la siguiente tanda (ml)", arr, "int"],
         ["Primera fermentación", "7 a 14 días a 20–26 °C", "texto"]];
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La kombucha es té azucarado fermentado por un cultivo de levaduras y bacterias (el scoby). Las proporciones más habituales por litro son unos 5 g de té (2 o 3 bolsitas), unos 70 g de azúcar y un 10 % de kombucha ya fermentada, que acidifica el té desde el principio y lo protege de mohos.</p>
<code class="formula">kombucha de arranque = litros × 10 %<br>agua = litros − arranque<br>té = 5 g × litros de agua · azúcar = 70 g × litros de agua</code>
<h2>Ejemplo</h2>
<p>Para 2 litros: 200 ml de kombucha de arranque, 1.800 ml de agua, 9 g de té (5 bolsitas de 2 g) y <strong>126 g de azúcar</strong>. Al terminar guardas 200 ml con el scoby para la siguiente tanda y embotellas el resto: 3 botellas de 500 ml.</p>
<h2>Cómo se hace</h2>
<p>Haz una infusión con parte del agua caliente, disuelve el azúcar, completa con agua fría y espera a que esté a temperatura ambiente (el calor mata el cultivo). Añade la kombucha de arranque y el scoby, tapa con una tela y deja fermentar de 7 a 14 días; pruébala desde el séptimo: cuanto más tiempo, menos dulce y más ácida. Para que tenga gas, embotéllala con un poco de fruta o zumo (un 10 %) y déjala 2 a 4 días cerrada antes de meterla en la nevera. Abre las botellas con cuidado: el gas acumulado puede hacerlas reventar.</p>
""",
        "faq": [
            ("¿Cuánto azúcar lleva la kombucha?", "Unos 70 g por litro (entre 50 y 100 g). Las levaduras se comen buena parte durante la fermentación, así que la bebida acaba con mucho menos."),
            ("¿Se puede hacer kombucha con miel o edulcorante?", "Los edulcorantes no sirven porque el cultivo no puede fermentarlos. La miel puede usarse, pero cambia el sabor y la fermentación; el azúcar blanco es lo más fiable."),
            ("¿Cuándo está lista la kombucha?", "Cuando tiene un punto ácido que te guste, normalmente entre 7 y 14 días. Si huele a vinagre fuerte, se ha pasado: puedes usarla como arranque."),
        ],
        "relacionadas": ["yogur-casero-proporciones", "licor-casero-graduacion", "cerveza-casera-densidad", "escalar-receta"],
    },
    {
        "slug": "masa-tempura-rebozado",
        "titulo": "Calculadora de masa de tempura y rebozado",
        "titulo_seo": "Masa de tempura, rebozado con cerveza o a la romana: cantidades por persona",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua helada, la cerveza o los huevos para rebozar verduras, gambas, calamares o pescado en tempura, con cerveza o a la romana.",
        "palabras": ["masa de tempura proporciones", "tempura casera cantidades", "rebozado con cerveza proporciones", "calamares a la romana masa", "cuanta harina para rebozar", "masa para rebozar verduras"],
        "intro": "Pon cuántos sois, los gramos de verdura, marisco o pescado por persona y el tipo de masa que quieres hacer.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "g", "etiqueta": "Verdura, marisco o pescado por persona", "valor": 150, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "t", "etiqueta": "Tipo de masa", "tipo": "opciones", "valor": "tempura", "opciones": [("tempura", "Tempura japonesa (agua helada y huevo)"), ("cerveza", "Rebozado con cerveza"), ("romana", "A la romana (harina y huevo batido)")]},
        ],
        "calculo": r"""
if (!(v.p > 0) || !(v.g > 0)) return "Pon las personas y los gramos por persona.";
var prod = v.p * v.g, h = prod * 0.3;
var r = [["Producto para rebozar (g)", prod, "int"], ["Harina (g)", h, "int"]];
if (v.t === "tempura") {
  r.push(["Agua muy fría (ml)", h * 1.5, "int"]);
  r.push(["Huevos", Math.max(1, Math.round(h / 120)), "int"]);
} else if (v.t === "cerveza") {
  r.push(["Cerveza muy fría (ml)", h * 1.4, "int"]);
  r.push(["Huevos (opcional)", Math.max(1, Math.round(h / 150)), "int"]);
  r.push(["Levadura química (g)", h * 0.03, "num"]);
} else {
  r.push(["Huevos para el baño", Math.max(1, Math.ceil(prod / 200 - 1e-9)), "int"]);
}
r.push(["Sal (g)", h * 0.01 + (v.t === "romana" ? prod * 0.005 : 0), "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Como referencia, se cuentan unos <strong>30 g de harina por cada 100 g</strong> de producto, que da para una capa fina y un poco de margen. A partir de la harina, cada masa tiene su proporción:</p>
<ul>
<li><strong>Tempura:</strong> por cada 100 g de harina, unos 150 ml de agua muy fría y alrededor de un huevo por cada 120 g de harina. La harina floja (de repostería) o mezclada con un poco de maicena da una tempura más crujiente.</li>
<li><strong>Con cerveza:</strong> por cada 100 g de harina, unos 140 ml de cerveza fría y una pizca de levadura química (3 %). El gas la hace más esponjosa.</li>
<li><strong>A la romana:</strong> se pasa el producto por harina y después por huevo batido; un huevo da para unos 200 g de producto.</li>
</ul>
<code class="formula">harina = personas × gramos por persona × 0,3<br>agua de la tempura = harina × 1,5 · cerveza = harina × 1,4</code>
<h2>Ejemplo</h2>
<p>Para 4 personas con 150 g de verdura o gambas cada una (600 g), la tempura lleva unos <strong>180 g de harina, 270 ml de agua muy fría y 2 huevos</strong>.</p>
<h2>Consejos</h2>
<p>Mezcla la tempura justo antes de freír, con palillos y sin batir demasiado: los grumos son buenos, porque si se desarrolla el gluten queda gomosa. El agua tiene que estar helada (puedes poner cubitos). Fríe en tandas pequeñas con el aceite a 170–180 °C y escurre sobre rejilla o papel.</p>
""",
        "faq": [
            ("¿Cuál es la proporción de la masa de tempura?", "Más o menos 1 parte de harina por 1,5 de agua muy fría, en volumen parecido, con un huevo por cada 120 g de harina. Debe quedar como una nata líquida con grumos."),
            ("¿Por qué la tempura no queda crujiente?", "Suele ser porque el agua no estaba fría, se batió demasiado o el aceite no estaba bastante caliente. Freír demasiadas piezas a la vez también enfría el aceite."),
            ("¿Cuánta harina necesito para rebozar calamares?", "Unos 30 g por cada 100 g de calamar. Para 600 g, unos 180 g de harina y 3 huevos si los haces a la romana."),
        ],
        "relacionadas": ["rendimiento-fritura-aceite", "cantidad-marisco-personas", "escalar-receta", "sustituir-huevos"],
    },
    {
        "slug": "cafe-gramos-por-taza",
        "titulo": "Calculadora de gramos de café por taza",
        "titulo_seo": "Cuántos gramos de café por taza: cafetera italiana, de filtro, prensa o espresso",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos gramos de café molido y cuánta agua necesitas según la cafetera (italiana, de filtro, prensa francesa, espresso o V60) y las tazas.",
        "palabras": ["cuantos gramos de cafe por taza", "proporcion cafe agua", "cafe cafetera italiana gramos", "ratio cafe filtro", "prensa francesa proporcion", "gramos cafe espresso"],
        "intro": "Elige cómo preparas el café, cuántas tazas y de qué tamaño. Puedes ajustar la intensidad si te gusta más suave o más fuerte.",
        "campos": [
            {"id": "m", "etiqueta": "Método", "tipo": "opciones", "valor": "60", "opciones": [("60", "Cafetera de goteo o de filtro (60 g por litro)"), ("62.5", "Filtro manual V60 o Chemex (1:16)"), ("66.7", "Prensa francesa (1:15)"), ("110", "Cafetera italiana o moka (unos 110 g por litro)"), ("espresso", "Espresso (un café de unos 30 ml)")]},
            {"id": "n", "etiqueta": "Tazas", "valor": 4, "paso": 1, "min": 1},
            {"id": "ml", "etiqueta": "Tamaño de cada taza", "valor": 150, "paso": "any", "min": 0, "unidad": "ml", "segun": {"m": {"60": "Tamaño de cada taza", "62.5": "Tamaño de cada taza", "66.7": "Tamaño de cada taza", "110": "Tamaño de cada taza", "espresso": None}}},
            {"id": "i", "etiqueta": "Intensidad", "tipo": "opciones", "valor": "1", "opciones": [("0.85", "Más suave"), ("1", "Normal"), ("1.15", "Más fuerte")]},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas tazas quieres.";
var i = Number(v.i);
if (v.m === "espresso") {
  var g = 8 * i * v.n;
  return [["Café molido (g)", g, "num"], ["Café por taza (g)", 8 * i, "num"], ["Café en la taza (ml)", 30 * v.n, "int"],
          ["Cucharadas soperas rasas (aprox.)", g / 7, "num"], ["Proporción", "1:2 (café : bebida)", "texto"]];
}
if (!(v.ml > 0)) return "Pon el tamaño de las tazas.";
var agua = v.n * v.ml, gr = agua / 1000 * Number(v.m) * i;
return [["Café molido (g)", gr, "num"], ["Agua (ml)", agua, "int"], ["Café por taza (g)", gr / v.n, "num"],
        ["Cucharadas soperas rasas (aprox.)", gr / 7, "num"], ["Proporción café : agua", "1:" + (agua / gr).toFixed(1).replace(".", ","), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada método tiene una proporción de café y agua con la que suele salir equilibrado:</p>
<ul>
<li><strong>Goteo o filtro:</strong> unos 60 g de café por litro de agua (alrededor de 1:17), una de las proporciones más habituales para el café de filtro.</li>
<li><strong>V60 o Chemex:</strong> 1:16, unos 62 g por litro.</li>
<li><strong>Prensa francesa:</strong> 1:15, unos 67 g por litro, con molienda gruesa y 4 minutos de infusión.</li>
<li><strong>Italiana o moka:</strong> el filtro se llena hasta arriba sin apretar, y sale bastante más concentrado: unos 110 g por litro de agua del depósito.</li>
<li><strong>Espresso:</strong> unos 8 g por café (16 a 18 g para uno doble), con una bebida del doble de peso.</li>
</ul>
<code class="formula">gramos = litros de agua × gramos por litro × intensidad</code>
<h2>Ejemplo</h2>
<p>4 tazas de 150 ml en una cafetera de filtro son 600 ml de agua: 0,6 × 60 = <strong>36 g de café</strong>, unas 5 cucharadas soperas rasas.</p>
<h2>Cómo interpretarlo</h2>
<p>Una cucharada sopera rasa de café molido pesa unos 7 g, pero cambia con la molienda. Si el café sale amargo y áspero, prueba a molerlo más grueso; si sale ácido y aguado, más fino o con algo más de café. Lo más preciso es pesarlo.</p>
""",
        "faq": [
            ("¿Cuántos gramos de café se ponen por taza?", "En cafetera de filtro, unos 9 g por taza de 150 ml. En espresso, de 7 a 9 g por café."),
            ("¿Cuánto café lleva una cafetera italiana de 6 tazas?", "Una de 6 tazas tiene un depósito de unos 300 ml y su filtro admite unos 30 a 33 g de café molido. Se llena sin apretar."),
            ("¿Cuántos gramos tiene una cucharada de café?", "Una cucharada sopera rasa de café molido tiene unos 7 g, y colmada, unos 10 g."),
        ],
        "relacionadas": ["cafe-cold-brew", "escalar-receta", "coste-receta-racion", "tiempo-hervir-agua"],
    },
    {
        "slug": "masa-croissant-hojaldre",
        "titulo": "Calculadora de masa para croissants u hojaldre",
        "titulo_seo": "Cantidades para croissants u hojaldre casero: harina, mantequilla y pliegues",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua, la mantequilla de plegado y el resto de ingredientes para hacer croissants u hojaldre casero según las piezas que quieras.",
        "palabras": ["masa croissant cantidades", "receta croissant proporciones", "hojaldre casero cantidades", "mantequilla para hojaldre", "cuantos pliegues hojaldre", "masa hojaldrada"],
        "intro": "Elige si haces croissants u hojaldre, cuántas piezas y lo que pesa cada una en crudo. Se añade un 10 % para los recortes.",
        "campos": [
            {"id": "t", "etiqueta": "Qué vas a hacer", "tipo": "opciones", "valor": "croissant",
             "opciones": [("croissant", "Croissants (masa fermentada con levadura)"), ("hojaldre", "Hojaldre clásico (sin levadura)")]},
            {"id": "n", "etiqueta": "Número de piezas", "valor": 12, "paso": 1, "min": 1,
             "segun": {"t": {"croissant": "Número de croissants", "hojaldre": "Número de piezas o de láminas"}}},
            {"id": "p", "etiqueta": "Peso de cada pieza en crudo", "valor": 60, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas piezas quieres hacer.";
if (!(v.p > 0)) return "Pon lo que pesa cada pieza en crudo.";
var total = v.n * v.p * 1.1;
if (v.t === "croissant") {
  var h = total / 2.29;
  return [["Harina de fuerza (g)", h, "int"], ["Leche o agua fría (ml)", h * 0.55, "int"], ["Azúcar (g)", h * 0.10, "int"],
          ["Sal (g)", h * 0.02, "num"], ["Levadura fresca (g)", h * 0.04, "num"], ["Mantequilla en la masa (g)", h * 0.08, "int"],
          ["Mantequilla para plegar (g)", h * 0.50, "int"], ["Masa total (g)", total, "int"],
          ["Pliegues", "3 vueltas sencillas (27 capas de mantequilla)", "texto"]];
}
var h2 = total / 2.42;
return [["Harina floja o de todo uso (g)", h2, "int"], ["Agua fría (ml)", h2 * 0.50, "int"], ["Sal (g)", h2 * 0.02, "num"],
        ["Mantequilla en la masa (g)", h2 * 0.10, "int"], ["Mantequilla para plegar (g)", h2 * 0.80, "int"], ["Masa total (g)", total, "int"],
        ["Pliegues", "6 vueltas sencillas (729 capas de mantequilla)", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suma el peso de todas las piezas en crudo y se añade un 10 % por los recortes que quedan al cortar los triángulos o las láminas. Ese total se reparte con las proporciones de panadero, que van referidas a la harina (100 %):</p>
<ul>
<li><strong>Croissant:</strong> harina 100 %, leche o agua 55 %, azúcar 10 %, levadura fresca 4 %, mantequilla en la masa 8 %, sal 2 % y mantequilla para plegar 50 %. En total, 229 %.</li>
<li><strong>Hojaldre clásico:</strong> harina 100 %, agua 50 %, mantequilla en la masa 10 %, sal 2 % y mantequilla para plegar 80 %. En total, 242 %.</li>
</ul>
<code class="formula">masa total = piezas × peso × 1,1<br>harina = masa total ÷ suma de porcentajes</code>
<p>Cada vuelta sencilla (plegar en tres, como una carta) multiplica por 3 las capas: 3 vueltas dan 27 capas y 6 vueltas, 729.</p>
<h2>Ejemplo</h2>
<p>12 croissants de 60 g son 720 g; con el 10 % de recortes, 792 g de masa. La harina es 792 ÷ 2,29 = <strong>346 g</strong>, con 190 ml de leche, 35 g de azúcar, 14 g de levadura fresca, 28 g de mantequilla en la masa y 173 g de mantequilla para plegar.</p>
<h2>Consejos</h2>
<p>La mantequilla de plegar y la masa deben estar a una temperatura parecida (unos 10–14 °C): si la mantequilla está muy dura se rompe en trozos, y si está blanda se mezcla con la masa y no se forman capas. Deja reposar en la nevera 20–30 minutos entre vueltas.</p>
""",
        "faq": [
            ("¿Cuánta mantequilla lleva el hojaldre?", "En el hojaldre clásico, la mantequilla de plegar es del 70 al 100 % del peso de la harina. Con 500 g de harina, unos 400 g."),
            ("¿Cuántas vueltas se le dan a la masa de croissant?", "Lo habitual son 3 vueltas sencillas, o una doble y una sencilla. Más vueltas dan capas tan finas que el croissant pierde el hojaldrado."),
            ("¿Cuánto pesa un croissant en crudo?", "Uno normal pesa de 50 a 70 g antes de fermentar y hornear. Los mini croissants, unos 25 a 30 g."),
        ],
        "relacionadas": ["porcentaje-panadero", "levadura-fresca-seca", "fermentacion-masa-tiempo", "escalar-receta"],
    },
    {
        "slug": "cantidad-cochinillo-lechazo-personas",
        "titulo": "Calculadora de cochinillo o lechazo por persona",
        "titulo_seo": "Cuántos kilos de cochinillo o lechazo asado comprar según los comensales",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos kilos de cochinillo o de lechazo asado comprar según los comensales y el apetito, cuántas piezas son y lo que cuestan.",
        "palabras": ["cochinillo para cuantas personas", "cuanto lechazo por persona", "kilos de cochinillo por persona", "cuarto de lechazo para cuantos", "cordero lechal por persona", "cochinillo asado cantidad"],
        "intro": "Elige el asado, cuántos sois y si es el plato principal o hay mucho más para comer. El precio es opcional.",
        "campos": [
            {"id": "t", "etiqueta": "Asado", "tipo": "opciones", "valor": "cochinillo",
             "opciones": [("cochinillo", "Cochinillo (lechón)"), ("lechazo", "Lechazo o cordero lechal")]},
            {"id": "n", "etiqueta": "Comensales adultos", "valor": 8, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños (comen la mitad)", "valor": 0, "paso": 1, "min": 0},
            {"id": "a", "etiqueta": "Apetito y resto del menú", "tipo": "opciones", "valor": "1",
             "opciones": [("0.8", "Hay muchos entrantes"), ("1", "Normal, es el plato principal"), ("1.25", "Buen apetito o pocos acompañamientos")]},
            {"id": "pr", "etiqueta": "Precio por kilo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
var pers = v.n + v.ni / 2;
if (!(pers > 0)) return "Pon cuántos comensales sois.";
var a = Number(v.a);
if (v.t === "cochinillo") {
  var kg = pers * 0.75 * a;
  var r = [["Cochinillo en crudo (kg)", kg, "num"], ["Cochinillos enteros de unos 4,5 kg", kg / 4.5, "num"],
           ["Cuartos de cochinillo (de 1,1 kg aprox.)", Math.ceil(kg / 1.125 - 1e-9), "int"], ["Por persona (kg)", 0.75 * a, "num"]];
} else {
  var kg = pers * 0.5 * a;
  var r = [["Lechazo en crudo (kg)", kg, "num"], ["Lechazos enteros de unos 6 kg", kg / 6, "num"],
           ["Cuartos de lechazo (de 1,5 kg aprox.)", Math.ceil(kg / 1.5 - 1e-9), "int"], ["Por persona (kg)", 0.5 * a, "num"]];
}
if (v.pr > 0) r.push(["Coste aproximado", kg * v.pr, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuenta el peso en crudo con hueso, que es como se compran. El cochinillo tiene mucho hueso y piel y poca carne por kilo, así que se calculan unos <strong>750 g por persona</strong>: un cochinillo de 4,5 kg da para unas 6 personas. El lechazo o cordero lechal rinde algo más; se cuentan unos <strong>500 g por persona</strong>, y un cuarto de 1,5 kg da para 3.</p>
<code class="formula">kilos = (adultos + niños ÷ 2) × kg por persona × apetito</code>
<p>El apetito multiplica por 0,8 si hay muchos entrantes y por 1,25 si coméis mucho o el asado va casi solo.</p>
<h2>Ejemplo</h2>
<p>8 adultos con cochinillo como plato principal: 8 × 0,75 = <strong>6 kg</strong>, algo más de un cochinillo entero (1,3) o 6 cuartos. Si fuera lechazo, 8 × 0,5 = 4 kg, unos 3 cuartos.</p>
<h2>Cómo interpretarlo</h2>
<p>Los cochinillos para asar suelen pesar entre 4 y 6 kg en canal, y los lechazos de 4,5 a 7 kg. Pregunta al carnicero cuánto pesa la pieza: si el número de piezas sale con decimales, redondea hacia arriba o completa con cuartos.</p>
""",
        "faq": [
            ("¿Para cuántas personas es un cochinillo?", "Uno de 4 a 5 kg da para 5 o 6 personas como plato principal, y hasta 8 si hay muchos entrantes."),
            ("¿Para cuántos da un cuarto de lechazo?", "Un cuarto de unos 1,5 kg da para 2 o 3 personas. Un lechazo entero, para 10 o 12."),
            ("¿Cuánto tarda en asarse un cochinillo?", "Entero, unas 2 horas a 180 °C, más un último golpe de calor a 220 °C para que la piel quede crujiente. Un cuarto de lechazo tarda de 1,5 a 2 horas a 170 °C."),
        ],
        "relacionadas": ["cantidad-cordero-asado-personas", "tiempo-coccion-carne", "temperatura-interna-carne", "cantidad-carne-barbacoa-personas"],
    },
    {
        "slug": "masa-pasta-choux-profiteroles",
        "titulo": "Calculadora de masa choux para profiteroles, lionesas o éclairs",
        "titulo_seo": "Cantidades de pasta choux: huevos, harina y mantequilla para profiteroles",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el agua, la mantequilla, la harina y los huevos de la pasta choux para profiteroles, lionesas o éclairs, y el relleno que necesitas.",
        "palabras": ["pasta choux cantidades", "receta profiteroles cantidades", "masa lionesas", "cuantos huevos pasta choux", "masa eclairs", "masa bocaditos de nata"],
        "intro": "Elige qué vas a hacer y cuántas piezas. El peso en crudo de cada una ya viene puesto según el tipo.",
        "campos": [
            {"id": "t", "etiqueta": "Qué vas a hacer", "tipo": "opciones", "valor": "15",
             "opciones": [("15", "Profiteroles o bocaditos (unos 15 g de masa)"), ("25", "Lionesas o choux grandes (unos 25 g)"), ("40", "Éclairs o pepitos (unos 40 g)")]},
            {"id": "n", "etiqueta": "Número de piezas", "valor": 30, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas piezas quieres hacer.";
var g = Number(v.t), masa = v.n * g, f = masa / 600;
return [["Agua o mitad agua y mitad leche (ml)", 250 * f, "int"], ["Mantequilla (g)", 100 * f, "int"], ["Harina (g)", 150 * f, "int"],
        ["Huevos medianos", Math.max(1, Math.round(4 * f)), "int"], ["Sal (g)", 3 * f, "num"], ["Azúcar (g, opcional)", 5 * f, "num"],
        ["Masa total (g)", masa, "int"], ["Relleno de nata o crema (g)", masa * 1.5, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base de pasta choux lleva <strong>250 ml de agua, 100 g de mantequilla, 150 g de harina y 4 huevos</strong> (unos 200 g), con una pizca de sal. Al cocer la masa en el fuego se evapora parte del agua y quedan unos 600 g de masa. Se multiplica esa receta por las veces que cabe la masa que necesitas.</p>
<code class="formula">masa = piezas × gramos por pieza<br>factor = masa ÷ 600</code>
<p>Para el relleno se cuenta una vez y media el peso de la masa cruda, porque la pieza se hincha y queda hueca.</p>
<h2>Ejemplo</h2>
<p>30 profiteroles de 15 g son 450 g de masa; el factor es 0,75. Necesitas <strong>188 ml de agua, 75 g de mantequilla, 113 g de harina y 3 huevos</strong>, y unos 675 g de nata montada o crema pastelera para rellenarlos.</p>
<h2>Consejos</h2>
<p>Añade los huevos de uno en uno y para cuando la masa caiga de la espátula formando un pico en forma de V: según el tamaño de los huevos y lo que se haya secado la masa, puede sobrar parte del último. Hornea a 190–200 °C sin abrir el horno los primeros 15 minutos, o se bajan.</p>
""",
        "faq": [
            ("¿Cuántos profiteroles salen con 4 huevos?", "Con la receta de 4 huevos (150 g de harina) salen unos 40 profiteroles pequeños, unas 24 lionesas o 15 éclairs."),
            ("¿Por qué se bajan los profiteroles?", "Casi siempre porque se abrió el horno pronto o se sacaron sin estar secos por dentro. También porque la masa quedó demasiado blanda por exceso de huevo."),
            ("¿Se puede congelar la pasta choux?", "Sí: congela las piezas crudas ya formadas en la bandeja y hornéalas después sin descongelar, con unos minutos más."),
        ],
        "relacionadas": ["merengue-proporciones", "ganache-proporciones", "masa-churros-cantidades", "escalar-receta"],
    },
    {
        "slug": "fermentacion-chucrut-kimchi-sal",
        "titulo": "Calculadora de sal y tiempo para fermentar chucrut o kimchi",
        "titulo_seo": "Cuánta sal poner al chucrut o al kimchi y cuánto tiempo fermenta",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los gramos de sal para fermentar chucrut o kimchi según los kilos de col, cuántos días fermenta a tu temperatura y el tamaño de los tarros.",
        "palabras": ["cuanta sal chucrut", "chucrut casero proporciones", "sal para kimchi", "cuanto tiempo fermenta el chucrut", "fermentar col", "porcentaje sal fermentacion"],
        "intro": "Pon los kilos de col ya limpia y cortada, el porcentaje de sal y la temperatura de la habitación donde va a fermentar.",
        "campos": [
            {"id": "t", "etiqueta": "Fermentado", "tipo": "opciones", "valor": "chucrut",
             "opciones": [("chucrut", "Chucrut (col blanca o lombarda)"), ("kimchi", "Kimchi (col china)")]},
            {"id": "kg", "etiqueta": "Col limpia y cortada", "valor": 2, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "s", "etiqueta": "Sal sobre el peso de la col", "valor": 2, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "temp", "etiqueta": "Temperatura de la habitación", "valor": 20, "paso": "any", "unidad": "°C"},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Pon los kilos de col.";
if (!(v.s > 0)) return "Pon el porcentaje de sal.";
if (v.temp < 10 || v.temp > 30) return "Pon una temperatura entre 10 y 30 °C: fuera de ese rango la fermentación no es segura o casi se para.";
var base = v.t === "chucrut" ? 28 : 2;
var dias = base * Math.pow(2, (20 - v.temp) / 10);
var r = [["Sal (g)", v.kg * v.s * 10, "num"], ["Días de fermentación aprox.", dias, "num"],
         ["Capacidad de los tarros (l)", v.kg * 1.2, "num"], ["Salmuera para cubrir, por litro de agua (g de sal)", v.s * 10, "num"]];
if (v.s < 1.5) r.push(["Aviso", "Con menos del 1,5 % de sal pueden crecer mohos y bacterias no deseadas", "texto"]);
if (v.s > 3.5) r.push(["Aviso", "Con más del 3,5 % fermenta muy despacio y queda muy salado", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La sal se calcula como un porcentaje del peso de la col: para el chucrut lo habitual es el <strong>2 %</strong> (20 g por kilo), y se suele trabajar entre el 1,5 y el 2,5 %. La sal saca el agua de la col y frena los microbios no deseados, mientras que las bacterias lácticas sí la toleran.</p>
<code class="formula">sal (g) = kg de col × % × 10<br>días ≈ días a 20 °C × 2^((20 − T) ÷ 10)</code>
<p>El tiempo es una estimación: a 20 °C el chucrut tarda unas 4 semanas y el kimchi se deja de 1 a 3 días fuera antes de pasarlo a la nevera. Cada 10 °C menos, la fermentación va más o menos a la mitad de velocidad.</p>
<h2>Ejemplo</h2>
<p>2 kg de col al 2 % llevan <strong>40 g de sal</strong>. A 20 °C, el chucrut estará listo en unos 28 días, y hacen falta tarros de unos 2,4 litros en total.</p>
<h2>Cómo interpretarlo</h2>
<p>La col tiene que quedar siempre cubierta por su propio líquido; si no suelta bastante, cubre con salmuera de la misma concentración. Pruébalo a partir de la segunda semana: está listo cuando tiene el punto ácido que te gusta. Si aparece moho de colores o huele a podrido, tíralo.</p>
""",
        "faq": [
            ("¿Cuánta sal lleva el chucrut?", "Unos 20 g por kilo de col (el 2 %). Entre 15 y 25 g por kilo funciona bien."),
            ("¿Cuánto tiempo tiene que fermentar el chucrut?", "De 3 a 6 semanas a temperatura ambiente (18–22 °C). Con más calor va más rápido pero queda más blando."),
            ("¿Qué sal se usa para fermentar?", "Sal sin yodo ni antiaglomerantes, como la sal marina o la sal gruesa normal. El yodo puede frenar las bacterias de la fermentación."),
        ],
        "relacionadas": ["salmuera-sal", "kombucha-casera-proporciones", "yogur-casero-proporciones", "conservacion-nevera"],
    },
    {
        "slug": "masa-tortitas-pancakes",
        "titulo": "Calculadora de masa de tortitas americanas (pancakes)",
        "titulo_seo": "Cantidades para tortitas americanas: harina, leche, huevos y levadura",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, los huevos, la levadura y el azúcar para hacer tortitas americanas o pancakes según cuántas quieras y su tamaño.",
        "palabras": ["receta tortitas cantidades", "masa pancakes proporciones", "tortitas americanas para 4", "cuanta harina para tortitas", "pancakes caseros", "masa tortitas cuantas salen"],
        "intro": "Pon cuántas tortitas quieres y de qué tamaño. Un desayuno normal son 3 o 4 tortitas medianas por persona.",
        "campos": [
            {"id": "n", "etiqueta": "Número de tortitas", "valor": 12, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tamaño", "tipo": "opciones", "valor": "1",
             "opciones": [("0.6", "Pequeñas, de unos 8 cm (30 ml de masa)"), ("1", "Medianas, de unos 12 cm (50 ml)"), ("1.8", "Grandes, de unos 18 cm (90 ml)")]},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas tortitas quieres.";
var f = v.n * Number(v.t) / 12;
return [["Harina (g)", 250 * f, "int"], ["Leche (ml)", 300 * f, "int"], ["Huevos", Math.max(1, Math.round(2 * f)), "int"],
        ["Mantequilla derretida (g)", 30 * f, "int"], ["Azúcar (g)", 30 * f, "int"], ["Levadura química (g)", 10 * f, "num"],
        ["Sal (g)", 2 * f, "num"], ["Masa total (ml aprox.)", 50 * Number(v.t) * v.n, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base da para unas <strong>12 tortitas medianas</strong> de 12 cm: 250 g de harina, 300 ml de leche, 2 huevos, 30 g de mantequilla derretida, 30 g de azúcar, 10 g de levadura química (polvo de hornear) y una pizca de sal. Son unos 600 ml de masa, 50 ml por tortita.</p>
<code class="formula">factor = tortitas × tamaño ÷ 12<br>cada ingrediente = receta base × factor</code>
<p>Una tortita pequeña lleva el 60 % de la masa de una mediana, y una grande, 1,8 veces.</p>
<h2>Ejemplo</h2>
<p>Para 12 tortitas medianas (4 personas a 3 cada una) el factor es 1: <strong>250 g de harina, 300 ml de leche y 2 huevos</strong>. Para 20 pequeñas, el factor es 20 × 0,6 ÷ 12 = 1 también.</p>
<h2>Consejos</h2>
<p>Mezcla lo seco por un lado y lo líquido por otro y júntalos sin batir demasiado: unos grumos pequeños no importan y la tortita queda más esponjosa. Deja reposar la masa 10 minutos. Cocina en sartén a fuego medio con muy poca mantequilla y dales la vuelta cuando salgan burbujas en la superficie.</p>
""",
        "faq": [
            ("¿Cuántas tortitas salen con 250 g de harina?", "Unas 12 medianas, de 12 cm, o unas 20 pequeñas."),
            ("¿Cuántas tortitas por persona?", "Para desayunar, 3 o 4 medianas por adulto y 2 por niño, según lo que acompañe."),
            ("¿Se pueden hacer sin huevo?", "Sí: cambia cada huevo por 50 ml más de leche y una cucharadita más de levadura, o por medio plátano chafado."),
        ],
        "relacionadas": ["masa-crepes-cantidades", "sustituir-huevos", "escalar-receta", "calorias-receta"],
    },
    {
        "slug": "cantidad-croquetas-bechamel",
        "titulo": "Calculadora de croquetas caseras: leche, harina y relleno",
        "titulo_seo": "Cuánta leche, harina y jamón para hacer croquetas caseras",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la leche, la harina, la mantequilla, el relleno, el huevo y el pan rallado para hacer croquetas caseras según cuántas quieras y su tamaño.",
        "palabras": ["cuanta leche para croquetas", "croquetas caseras cantidades", "bechamel para croquetas proporciones", "cuantas croquetas salen con un litro de leche", "croquetas de jamon receta cantidades", "masa de croquetas"],
        "intro": "Pon cuántas croquetas quieres y su tamaño. El relleno puede ser jamón, pollo, bacalao, setas o lo que quieras picado fino.",
        "campos": [
            {"id": "n", "etiqueta": "Número de croquetas", "valor": 40, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tamaño", "tipo": "opciones", "valor": "30",
             "opciones": [("20", "Pequeñas, de aperitivo (unos 20 g)"), ("30", "Medianas (unos 30 g)"), ("45", "Grandes (unos 45 g)")]},
            {"id": "x", "etiqueta": "Textura de la masa", "tipo": "opciones", "valor": "100",
             "opciones": [("85", "Muy cremosa (85 g de harina por litro)"), ("100", "Cremosa clásica (100 g por litro)"), ("120", "Firme, fácil de formar (120 g por litro)")]},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas croquetas quieres.";
var masa = v.n * Number(v.t), litros = masa / 1300, h = Number(v.x);
return [["Leche entera (ml)", litros * 1000, "int"], ["Harina de trigo (g)", litros * h, "int"], ["Mantequilla (g)", litros * h, "int"],
        ["Relleno picado: jamón, pollo… (g)", litros * 200, "int"], ["Cebolla (g, opcional)", litros * 100, "int"],
        ["Huevos para rebozar", Math.max(1, Math.ceil(v.n / 20)), "int"], ["Pan rallado (g)", v.n * Number(v.t) * 0.12, "int"],
        ["Masa total (g)", masa, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La masa de las croquetas es una bechamel espesa con el relleno. Por cada <strong>litro de leche</strong> se ponen unos <strong>100 g de harina y 100 g de mantequilla</strong> (o mitad mantequilla y mitad aceite de oliva) y unos 200 g de relleno picado. Al cocerla pierde parte del agua y salen unos 1.300 g de masa.</p>
<code class="formula">litros de leche = croquetas × peso de cada una ÷ 1.300 g<br>harina = mantequilla = litros × 85–120 g</code>
<p>Para rebozar se cuenta un huevo por cada 20 croquetas y un pan rallado que pesa más o menos el 12 % de la masa. Con menos harina quedan más cremosas pero cuesta más formarlas; con más, son fáciles de bolear pero más densas.</p>
<h2>Ejemplo</h2>
<p>40 croquetas medianas de 30 g son 1.200 g de masa: unos <strong>923 ml de leche</strong>, 92 g de harina, 92 g de mantequilla y 185 g de jamón picado. Para rebozarlas, 2 huevos y unos 144 g de pan rallado.</p>
<h2>Consejos</h2>
<p>Rehoga la harina en la mantequilla un par de minutos antes de añadir la leche caliente poco a poco, y cuece la masa sin dejar de remover 10–15 minutos, hasta que se despegue de las paredes. Déjala enfriar en la nevera tapada con film en contacto al menos 4 horas antes de formar las croquetas. Fríelas en aceite abundante a 180 °C.</p>
""",
        "faq": [
            ("¿Cuántas croquetas salen con un litro de leche?", "Unas 40–45 croquetas medianas de 30 g, o unas 65 pequeñas de aperitivo."),
            ("¿Cuánta harina lleva la bechamel de las croquetas?", "Entre 85 y 120 g por litro de leche, y la misma cantidad de mantequilla. Con 100 g por litro salen cremosas y se pueden formar bien."),
            ("¿Se pueden congelar las croquetas?", "Sí, mejor ya rebozadas y sin freír, separadas en una bandeja y luego en bolsa. Se fríen directamente congeladas, sin descongelar."),
        ],
        "relacionadas": ["bechamel-proporciones", "rendimiento-fritura-aceite", "escalar-receta", "canapes-por-persona"],
    },
    {
        "slug": "polvorones-mantecados-cantidades",
        "titulo": "Calculadora de polvorones y mantecados caseros",
        "titulo_seo": "Cantidades para polvorones o mantecados caseros según las piezas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la manteca, el azúcar glas y la almendra para hacer polvorones o mantecados caseros de Navidad según cuántas piezas quieras.",
        "palabras": ["polvorones caseros receta cantidades", "mantecados caseros proporciones", "cuanta harina para polvorones", "polvorones de almendra cantidades", "mantecados de manteca de cerdo", "cuantos polvorones salen"],
        "intro": "Elige si quieres polvorones de almendra o mantecados de canela, cuántas piezas y el tamaño. La harina se tuesta antes en el horno o en la sartén.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo", "tipo": "opciones", "valor": "pol",
             "opciones": [("pol", "Polvorones de almendra"), ("man", "Mantecados de canela")]},
            {"id": "n", "etiqueta": "Número de piezas", "valor": 30, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tamaño de cada pieza", "tipo": "opciones", "valor": "35",
             "opciones": [("25", "Pequeño (unos 25 g)"), ("35", "Normal (unos 35 g)"), ("45", "Grande (unos 45 g)")]},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas piezas quieres.";
var masa = v.n * Number(v.t) * 1.05, base = v.tipo === "pol" ? 1050 : 970, f = masa / base;
var r = [["Harina de trigo (g, antes de tostar)", 500 * f, "int"], ["Manteca de cerdo (g)", 250 * f, "int"], ["Azúcar glas (g)", 200 * f, "int"]];
if (v.tipo === "pol") r.push(["Almendra molida tostada (g)", 100 * f, "int"]);
else { r.push(["Canela molida (g)", 6 * f, "num"]); r.push(["Ajonjolí tostado (g, opcional)", 15 * f, "int"]); }
r.push(["Masa total (g)", masa, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de una receta tradicional andaluza. Para <strong>polvorones de almendra</strong>: 500 g de harina tostada, 250 g de manteca de cerdo, 200 g de azúcar glas y 100 g de almendra molida tostada, unos 1.050 g de masa. Para <strong>mantecados de canela</strong>: la misma harina, manteca y azúcar, con canela y ajonjolí en lugar de almendra, unos 970 g.</p>
<code class="formula">masa = piezas × peso × 1,05<br>cada ingrediente = receta base × masa ÷ masa de la receta</code>
<p>Se añade un 5 % más de masa por los recortes al cortar las piezas con el molde.</p>
<h2>Ejemplo</h2>
<p>30 polvorones normales de 35 g necesitan 1.103 g de masa: <strong>525 g de harina</strong>, 263 g de manteca, 210 g de azúcar glas y 105 g de almendra molida.</p>
<h2>Consejos</h2>
<p>Tuesta la harina extendida en una bandeja a 150 °C unos 30–40 minutos, removiéndola cada 10, hasta que tenga un color crema; déjala enfriar del todo y tamízala. Mezcla la manteca a temperatura ambiente con el azúcar, añade la harina y la almendra, estira la masa a 1,5 cm, corta y hornea a 180 °C unos 15 minutos. Recién hechos se rompen: déjalos enfriar del todo antes de tocarlos.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre polvorón y mantecado?", "Los dos se hacen con harina, manteca de cerdo y azúcar. El polvorón lleva almendra y se rocía con azúcar glas, y es más quebradizo; el mantecado puede llevar canela, ajonjolí, limón u otros sabores."),
            ("¿Por qué hay que tostar la harina?", "Para quitarle la humedad y el sabor a crudo. Así el polvorón queda seco y se deshace en la boca."),
            ("¿Se puede hacer sin manteca de cerdo?", "Sí, con manteca vegetal o mantequilla, pero cambia el sabor y la textura: con mantequilla quedan más parecidos a una galleta de mantequilla."),
        ],
        "relacionadas": ["turron-casero-proporciones", "galletas-caseras-cantidades", "cantidad-turron-navidad-personas", "escalar-receta"],
    },
    {
        "slug": "cantidad-tapas-por-persona",
        "titulo": "Calculadora de tapas y raciones por persona",
        "titulo_seo": "Cuántas tapas o raciones pedir o preparar según los comensales",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántas tapas o raciones pedir en el bar o preparar en casa según los adultos, los niños y si es un aperitivo o toda la comida o cena.",
        "palabras": ["cuantas tapas por persona", "cuantas raciones pedir para 4", "cena de tapas cantidades", "raciones para compartir por persona", "picoteo para invitados cantidad", "tapeo cuantas raciones"],
        "intro": "Pon cuántos adultos y niños sois y si las tapas son un aperitivo antes de comer o la comida o cena entera. Una ración para compartir equivale más o menos a 4 tapas.",
        "campos": [
            {"id": "a", "etiqueta": "Adultos", "valor": 6, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 0, "paso": 1, "min": 0},
            {"id": "m", "etiqueta": "Tipo de comida", "tipo": "opciones", "valor": "7",
             "opciones": [("3", "Aperitivo antes de comer (3 tapas por adulto)"), ("5", "Picoteo ligero (5 tapas)"), ("7", "Comida o cena de tapas (7 tapas)"), ("9", "Comida o cena con mucho apetito (9 tapas)")]},
        ],
        "calculo": r"""
if (!(v.a >= 0) || !(v.ni >= 0) || v.a + v.ni <= 0) return "Pon cuántas personas sois.";
var tpa = Number(v.m), eq = v.a + v.ni * 0.5, tapas = Math.ceil(eq * tpa), rac = Math.ceil(tapas / 4);
var variedad = Math.min(12, Math.max(3, Math.ceil(rac * 0.8)));
return [["Tapas en total", tapas, "int"], ["Raciones para compartir", rac, "int"], ["Platos distintos recomendados", variedad, "int"],
        ["Barras de pan", Math.ceil(eq * (tpa >= 7 ? 0.25 : 0.15)), "int"], ["Tapas por adulto", tpa, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuenta cuántas tapas come cada adulto según el tipo de comida: unas <strong>3 en un aperitivo</strong> antes de comer, 5 en un picoteo ligero y <strong>unas 7 si las tapas son la comida o la cena</strong> (9 si hay mucho apetito o gente joven). Cada niño cuenta como medio adulto.</p>
<code class="formula">tapas = (adultos + niños × 0,5) × tapas por adulto<br>raciones = tapas ÷ 4 (redondeando hacia arriba)</code>
<p>Una ración para compartir (un plato de patatas bravas, de calamares, de croquetas…) equivale a unas 4 tapas. Se recomienda que haya variedad: más o menos tantos platos distintos como el 80 % de las raciones, hasta 12.</p>
<h2>Ejemplo</h2>
<p>6 adultos que cenan de tapas: 6 × 7 = <strong>42 tapas</strong>, que son unas 11 raciones para compartir. Con 9 platos distintos y 2 barras de pan iréis bien.</p>
<h2>Cómo interpretarlo</h2>
<p>En el bar es mejor pedir en dos tandas: primero el 70 % de las raciones y luego lo que apetezca. Si hay platos contundentes (huevos rotos, carne, tortilla), quita alguna ración; si casi todo es ligero (ensaladilla, pimientos, aceitunas), añade una o dos.</p>
""",
        "faq": [
            ("¿Cuántas raciones se piden para 4 personas?", "Si es la cena, unas 7 raciones para compartir; si es un aperitivo antes de comer, 3 raciones bastan."),
            ("¿Cuántas tapas come una persona?", "En un aperitivo, 2 o 3. Si las tapas son la comida o la cena, entre 6 y 8 por adulto."),
            ("¿Qué diferencia hay entre tapa, media ración y ración?", "La tapa es una porción para una persona; la media ración, para dos o tres, y la ración, para compartir entre tres o cuatro."),
        ],
        "relacionadas": ["canapes-por-persona", "cantidad-croquetas-bechamel", "coste-receta-racion", "cantidad-sangria-jarra"],
    },
    {
        "slug": "cantidad-legumbres-por-persona",
        "titulo": "Calculadora de legumbres por persona: lentejas, garbanzos y alubias",
        "titulo_seo": "Cuántos gramos de lentejas, garbanzos o alubias por persona",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos gramos de lentejas, garbanzos o alubias en seco poner por persona, lo que pesarán cocidas y cuántos botes de conserva equivalen.",
        "palabras": ["cuantos gramos de lentejas por persona", "garbanzos por persona en seco", "alubias por persona gramos", "cuanto pesan las lentejas cocidas", "legumbres en seco cuanto crecen", "botes de garbanzos por persona"],
        "intro": "Elige la legumbre, cuántas personas sois y si es el plato principal o una guarnición o ensalada.",
        "campos": [
            {"id": "l", "etiqueta": "Legumbre", "tipo": "opciones", "valor": "len",
             "opciones": [("len", "Lentejas"), ("gar", "Garbanzos"), ("alu", "Alubias o judías"), ("gui", "Guisantes secos o habas secas")]},
            {"id": "p", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "u", "etiqueta": "Cómo se sirven", "tipo": "opciones", "valor": "80",
             "opciones": [("80", "Plato principal, guiso o potaje (80 g en seco)"), ("60", "Primer plato ligero (60 g)"), ("40", "Guarnición, ensalada o hummus (40 g)")]},
        ],
        "calculo": r"""
if (!(v.p > 0)) return "Pon cuántas personas sois.";
var x = {len: 2.5, gar: 2.3, alu: 2.5, gui: 2.2}[v.l], seco = v.p * Number(v.u), coc = seco * x;
return [["Legumbre en seco (g)", seco, "int"], ["Peso ya cocida (g)", coc, "int"], ["Cocida por persona (g)", coc / v.p, "int"],
        ["Botes de conserva de 400 g (240 g escurridos)", Math.ceil(coc / 240), "int"], ["Agua para el remojo (litros)", v.l === "len" ? 0 : seco * 3 / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo habitual es poner <strong>80 g de legumbre en seco por persona</strong> en un guiso o potaje que es el plato principal (de 70 a 100 g según el apetito), unos 60 g en un primer plato y 40 g en una guarnición, una ensalada o un hummus.</p>
<p>Al cocerse absorben agua y pesan más: las lentejas y las alubias, unas <strong>2,5 veces</strong> lo que pesaban en seco; los garbanzos, unas 2,3 veces, y los guisantes o habas secas, unas 2,2.</p>
<code class="formula">seco = personas × gramos por persona<br>cocida = seco × factor de la legumbre</code>
<p>Un bote de conserva de 400 g trae unos 240 g de legumbre escurrida. El remojo (8–12 horas para garbanzos y alubias) se hace con unas 3 veces su peso de agua; las lentejas no lo necesitan.</p>
<h2>Ejemplo</h2>
<p>Unas lentejas para 4 como plato principal: 4 × 80 = <strong>320 g en seco</strong>, que cocidas pesan unos 800 g, 200 g por persona. Equivalen a 4 botes de conserva.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el guiso lleva mucha verdura, chorizo o patata, puedes bajar a 60–70 g por persona. Las legumbres cocidas se conservan 3 o 4 días en la nevera y se pueden congelar con su caldo.</p>
""",
        "faq": [
            ("¿Cuántos gramos de lentejas por persona?", "Unos 80 g en seco si son el plato principal, y de 40 a 60 g si son un primero ligero o una guarnición."),
            ("¿Cuánto pesan 100 g de garbanzos cocidos?", "100 g de garbanzos secos pesan unos 230 g una vez cocidos."),
            ("¿Cuántas personas comen con un bote de garbanzos?", "Un bote de 400 g trae unos 240 g escurridos: da para 1 o 2 personas como plato principal, o para 3 o 4 en ensalada."),
        ],
        "relacionadas": ["coccion-legumbres", "olla-express-tiempos", "cantidad-cocido-madrileno-personas", "escalar-receta"],
    },
    {
        "slug": "cantidad-pollo-asado-personas",
        "titulo": "Calculadora de pollos asados por personas",
        "titulo_seo": "Cuántos pollos asados comprar o hacer según los comensales",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos pollos asados hay que comprar o hacer al horno según los adultos, los niños, el tamaño del pollo y si hay guarniciones o entrantes.",
        "palabras": ["cuantos pollos asados para 10 personas", "pollo asado para cuantas personas", "cuanto pollo por persona", "pollo asado cantidad", "un pollo para cuantos", "tiempo horno pollo entero"],
        "intro": "Pon cuántos adultos y niños comen, el tamaño de los pollos y si hay muchas guarniciones o entrantes. Los pesos son de pollo entero en crudo, que es como se compra.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 6, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 2, "paso": 1, "min": 0},
            {"id": "t", "etiqueta": "Tamaño del pollo", "tipo": "opciones", "valor": "1.5",
             "opciones": [("1.2", "Pequeño, de unos 1,2 kg"), ("1.5", "Mediano, de unos 1,5 kg"), ("2", "Grande, de unos 2 kg"), ("2.5", "Pollo de corral o capón pequeño, de unos 2,5 kg")]},
            {"id": "ap", "etiqueta": "Comida", "tipo": "opciones", "valor": "1",
             "opciones": [("0.75", "Con muchos entrantes o guarniciones"), ("1", "Normal: pollo con patatas o ensalada"), ("1.25", "El pollo es casi lo único")]},
        ],
        "calculo": r"""
if (!(v.ad >= 0) || !(v.ni >= 0) || v.ad + v.ni <= 0) return "Pon cuántas personas comen.";
var t = Number(v.t), porAd = 0.4 * Number(v.ap), rac = v.ad + v.ni / 2, kg = rac * porAd;
var n = Math.max(1, Math.ceil(kg / t - 0.05)), min = Math.round(t * 45 + 20);
return [["Pollos que hay que comprar", n, "int"], ["Pollo en crudo necesario (kg)", kg, "num"], ["Personas por pollo (adultos)", t / porAd, "num"],
        ["Por adulto, en crudo (g)", porAd * 1000, "int"], ["Tiempo de horno de cada pollo a 180 °C", Math.floor(min / 60) + " h " + (min % 60) + " min", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un pollo entero tiene mucho hueso y pierde peso al asarse, así que se cuentan unos <strong>400 g de pollo en crudo por adulto</strong> si va con una guarnición normal, y la mitad por niño. Si hay muchos entrantes basta con unos 300 g, y si el pollo es casi lo único, con unos 500 g.</p>
<code class="formula">kg de pollo = (adultos + niños ÷ 2) × 0,4 × ajuste de la comida<br>pollos = kg ÷ peso de cada pollo, redondeado hacia arriba</code>
<p>El tiempo de horno es la regla habitual para aves enteras a 180 °C: 45 minutos por kilo más 20 minutos.</p>
<h2>Ejemplo</h2>
<p>Para 6 adultos y 2 niños con patatas: (6 + 1) × 0,4 = 2,8 kg de pollo, es decir, <strong>2 pollos medianos</strong> de 1,5 kg. Cada uno tarda unos 1 h 28 min a 180 °C.</p>
<h2>Cómo interpretarlo</h2>
<p>Un pollo mediano da para 3 o 4 personas. Si compras los pollos ya asados en un asador, el peso que te dicen suele ser en crudo; un pollo asado de asador da para unas 3 personas con guarnición. El pollo está hecho cuando la parte más gruesa del muslo llega a 74 °C, que es la temperatura que recomienda el Departamento de Agricultura de EE. UU. (USDA-FSIS) para las aves, y el jugo sale transparente.</p>
""",
        "faq": [
            ("¿Para cuántas personas da un pollo asado?", "Un pollo de 1,5 kg da para 3 o 4 adultos con una guarnición. Si hay muchos entrantes, para 5."),
            ("¿Cuántos pollos asados necesito para 10 personas?", "Para 10 adultos con patatas o ensalada hacen falta unos 4 kg de pollo en crudo: 3 pollos medianos de 1,5 kg."),
            ("¿Cuánto tarda un pollo entero en el horno?", "A 180 °C, unos 45 minutos por kilo más 20 minutos: un pollo de 1,5 kg tarda alrededor de 1 h 30 min."),
        ],
        "relacionadas": ["cantidad-cordero-asado-personas", "tiempo-coccion-carne", "temperatura-interna-carne", "freidora-de-aire"],
    },
    {
        "slug": "masa-pan-de-molde-cantidades",
        "titulo": "Calculadora de cantidades de pan de molde según el molde",
        "titulo_seo": "Cuánta harina, agua, levadura y mantequilla poner en un pan de molde según el tamaño del molde",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la masa, la harina, el agua o la leche, la mantequilla, el azúcar, la sal y la levadura de un pan de molde según las medidas de tu molde.",
        "palabras": ["pan de molde cantidades", "cuanta masa para un molde de pan", "pan de molde casero receta cantidades", "harina para molde de 25 cm", "pan de molde con tapa cantidad masa", "shokupan cantidad masa molde"],
        "intro": "Mide tu molde por dentro (largo, ancho y alto) y di si lo vas a cerrar con tapa. Te salen los gramos de cada ingrediente para que la masa llene el molde sin quedarse corta ni desbordarse.",
        "campos": [
            {"id": "l", "etiqueta": "Largo del molde", "valor": 26, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "a", "etiqueta": "Ancho del molde", "valor": 11, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h", "etiqueta": "Alto del molde", "valor": 8, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "tapa", "etiqueta": "Tipo de pan", "tipo": "opciones", "valor": "3.5",
             "opciones": [("3.5", "Sin tapa: pan de molde que sube por encima del molde"), ("3.8", "Con tapa: pan de molde cuadrado")]},
            {"id": "lev", "etiqueta": "Levadura", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadero"), ("fresca", "Levadura fresca de panadero")]},
        ],
        "calculo": r"""
if (!(v.l > 0) || !(v.a > 0) || !(v.h > 0)) return "Pon el largo, el ancho y el alto del molde.";
var vol = v.l * v.a * v.h, masa = vol / Number(v.tapa), har = masa / 1.79;
return [["Masa total (g)", masa, "int"], ["Harina de fuerza (g)", har, "int"], ["Agua o leche (g)", har * 0.62, "int"],
        ["Mantequilla blanda (g)", har * 0.08, "int"], ["Azúcar (g)", har * 0.06, "int"], ["Sal (g)", har * 0.02, "num"],
        [v.lev === "seca" ? "Levadura seca (g)" : "Levadura fresca (g)", har * (v.lev === "seca" ? 0.01 : 0.03), "num"],
        ["Volumen del molde (litros)", vol / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La masa de pan de molde crece unas tres veces y media en el horno, así que la cantidad de masa sale del volumen del molde:</p>
<code class="formula">masa (g) = largo × ancho × alto (cm³) ÷ 3,5 sin tapa (÷ 3,8 con tapa)<br>harina = masa ÷ 1,79</code>
<p>Con tapa se pone algo menos de masa para que no empuje la tapa y la miga quede tierna. La receta es la de un pan de molde tierno, en porcentaje sobre la harina (porcentaje del panadero): <strong>100 % de harina de fuerza, 62 % de agua o leche, 8 % de mantequilla, 6 % de azúcar, 2 % de sal y 1 % de levadura seca</strong> (o 3 % de levadura fresca). Todo suma el 179 % de la harina.</p>
<h2>Ejemplo</h2>
<p>Un molde de 26 × 11 × 8 cm tiene 2.288 cm³. Sin tapa lleva 2.288 ÷ 3,5 = 654 g de masa: <strong>365 g de harina</strong>, 226 g de agua o leche, 29 g de mantequilla, 22 g de azúcar, 7 g de sal y 4 g de levadura seca.</p>
<h2>Cómo interpretarlo</h2>
<p>Los moldes suelen ser algo más estrechos por abajo: si mides por arriba, el resultado se pasa un poco, lo que viene bien para un pan alto. Deja fermentar en el molde hasta que la masa llegue al borde (sin tapa) o a un dedo de la tapa (con tapa). Hornea a 180 °C unos 30–35 minutos sin tapa, o a 190 °C unos 35–40 minutos con tapa.</p>
""",
        "faq": [
            ("¿Cuánta harina lleva un molde de pan de 25 cm?", "Un molde de unos 25 × 11 × 8 cm lleva unos 350 g de harina si es sin tapa y unos 320 g si es con tapa."),
            ("¿Por qué mi pan de molde se desborda?", "Porque hay demasiada masa para el molde o ha fermentado de más. Ajusta la masa al volumen del molde y hornea cuando llegue al borde."),
            ("¿Puedo usar leche en lugar de agua?", "Sí: con leche la miga sale más tierna y la corteza más dorada. Usa la misma cantidad en gramos."),
        ],
        "relacionadas": ["porcentaje-panadero", "hidratacion-masa-pan", "levadura-fresca-seca", "masa-pan-hamburguesa"],
    },
    {
        "slug": "cantidad-hielo-fiesta",
        "titulo": "Calculadora de hielo para una fiesta",
        "titulo_seo": "Cuántos kilos de hielo comprar para una fiesta según los invitados y las horas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos kilos y bolsas de hielo comprar para una fiesta según los invitados, las horas, la bebida, el calor y si hay que enfriar las bebidas.",
        "palabras": ["cuanto hielo para una fiesta", "kilos de hielo por persona", "hielo para 50 personas", "bolsas de hielo cuantas", "hielo para enfriar bebidas", "cubitos por persona boda"],
        "intro": "Pon cuántos invitados vienen, cuántas horas dura la fiesta, qué se va a beber y si tienes que enfriar las bebidas con hielo en barreños o neveras.",
        "campos": [
            {"id": "inv", "etiqueta": "Invitados", "valor": 30, "paso": 1, "min": 0},
            {"id": "hr", "etiqueta": "Duración de la fiesta", "valor": 4, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "beb", "etiqueta": "Qué se bebe", "tipo": "opciones", "valor": "0.2",
             "opciones": [("0.1", "Sobre todo cerveza, vino y refrescos (poco hielo en el vaso)"), ("0.2", "Copas, cubatas o cócteles"), ("0", "Nada con hielo en el vaso")]},
            {"id": "enf", "etiqueta": "¿Hay que enfriar las bebidas con hielo?", "tipo": "opciones", "valor": "si",
             "opciones": [("si", "Sí, en barreños o neveras"), ("no", "No, están en la nevera")]},
            {"id": "cal", "etiqueta": "Calor", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Dentro de casa o tiempo templado"), ("1.3", "Calor"), ("1.6", "Mucho calor, al aire libre en verano")]},
        ],
        "calculo": r"""
if (!(v.inv > 0)) return "Pon cuántos invitados vienen.";
if (!(v.hr > 0)) return "Pon cuántas horas dura la fiesta.";
var c = Number(v.cal), cub = v.inv * v.hr * Number(v.beb) * c, lit = v.inv * v.hr * 0.4;
var enf = v.enf === "si" ? lit / 3 * c : 0, tot = cub + enf;
if (tot <= 0) return "Con esas opciones no hace falta hielo.";
return [["Hielo en total (kg)", tot, "int"], ["Bolsas de 2 kg", Math.ceil(tot / 2), "int"], ["Cubitos para los vasos (kg)", cub, "int"],
        ["Hielo para enfriar las bebidas (kg)", enf, "int"], ["Por invitado (kg)", tot / v.inv, "num"], ["Bebida que se calcula (litros)", lit, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman dos cosas: los cubitos que van en los vasos y el hielo que se pone en barreños o neveras para enfriar las bebidas.</p>
<code class="formula">cubitos = invitados × horas × kg por persona y hora × calor<br>bebida = invitados × horas × 0,4 litros<br>hielo para enfriar = litros de bebida ÷ 3 × calor</code>
<p>Con copas y cócteles se cuentan unos 200 g de cubitos por persona y hora, y con cerveza, vino y refrescos, unos 100 g. Para enfriar, 1 kg de hielo al derretirse absorbe el calor necesario para bajar unos 3 litros de bebida de 25 °C a 5 °C, con un margen para lo que se pierde. Con calor se multiplica por 1,3 o 1,6 porque el hielo se derrite antes.</p>
<h2>Ejemplo</h2>
<p>Una fiesta de 30 invitados durante 4 horas con copas: 30 × 4 × 0,2 = 24 kg de cubitos. Para enfriar los 48 litros de bebida hacen falta 16 kg más. En total, <strong>40 kg de hielo</strong>, es decir, 20 bolsas de 2 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Es mejor que sobre a que falte: el hielo que sobra se derrite y no cuesta mucho. Guarda los cubitos en una nevera de playa cerrada y sin agua, y para enfriar usa hielo picado o en bloques con agua y un puñado de sal, que enfría las latas mucho más deprisa.</p>
""",
        "faq": [
            ("¿Cuánto hielo hace falta por persona en una fiesta?", "Para una fiesta de 4 horas con copas, alrededor de 1,3 kg por persona contando el hielo para enfriar las bebidas; solo con cerveza y refrescos, cerca de 1 kg. Si las bebidas ya están frías, bastante menos."),
            ("¿Cuántas bolsas de hielo compro para 50 personas?", "Para 50 personas y 4 horas con copas y bebidas que enfriar, unos 67 kg: unas 34 bolsas de 2 kg. Con calor, bastantes más."),
            ("¿Cómo enfrío las bebidas más rápido?", "Mete las latas y botellas en agua con hielo y un puñado de sal: el agua toca toda la superficie y enfría mucho más que el hielo solo."),
        ],
        "relacionadas": ["cantidad-sangria-jarra", "canapes-por-persona", "cantidad-cava-uvas-nochevieja", "cantidad-tapas-por-persona"],
    },
    {
        "slug": "cantidad-pescado-horno-personas",
        "titulo": "Calculadora de pescado al horno por persona",
        "titulo_seo": "Cuánto pescado por persona para hacer al horno: entero, en rodajas o en lomos",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos kilos de pescado comprar para hacer al horno según los comensales y si es pescado entero, en rodajas o en lomos, y cuánto tiempo hornearlo.",
        "palabras": ["cuanto pescado por persona", "dorada al horno para cuantas personas", "gramos de pescado por persona", "lubina para 4 personas", "pescado entero por persona", "tiempo pescado al horno"],
        "intro": "Pon cuántos adultos y niños comen, cómo es el pescado y si hay entrantes. Si es pescado entero, pon cuánto pesa cada pieza para saber cuántas comprar, y el grosor para saber el tiempo de horno.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 4, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 2, "paso": 1, "min": 0},
            {"id": "tipo", "etiqueta": "Cómo es el pescado", "tipo": "opciones", "valor": "0.4",
             "opciones": [("0.4", "Entero, con cabeza y espinas (dorada, lubina, besugo)"), ("0.25", "En rodajas o tranchas con espina (merluza, rape, corvina)"), ("0.18", "En lomos o filetes sin espina")]},
            {"id": "ap", "etiqueta": "Comida", "tipo": "opciones", "valor": "1",
             "opciones": [("0.8", "Con entrantes"), ("1", "Normal: el pescado es el plato principal"), ("1.2", "El pescado es casi lo único")]},
            {"id": "p", "etiqueta": "Peso de cada pieza (opcional)", "valor": 0.5, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "g", "etiqueta": "Grosor de la pieza en la parte más gruesa (opcional)", "valor": 4, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
if (!(v.ad >= 0) || !(v.ni >= 0) || v.ad + v.ni <= 0) return "Pon cuántas personas comen.";
var porAd = Number(v.tipo) * Number(v.ap), kg = (v.ad + v.ni / 2) * porAd;
var r = [["Pescado que hay que comprar (kg)", kg, "num"], ["Por adulto (g)", porAd * 1000, "int"]];
if (v.p > 0) r.push(["Piezas que hay que comprar", Math.max(1, Math.ceil(kg / v.p - 0.05)), "int"]);
if (v.g > 0) r.push(["Tiempo de horno a 200 °C (min)", v.g / 2.5 * 10, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cantidad por persona depende de cuánto desperdicio tiene el pescado. Se cuentan, en crudo y por adulto:</p>
<ul>
<li><strong>Pescado entero</strong> con cabeza y espinas: unos 400 g, porque la cabeza, la piel y las espinas son casi la mitad del peso. Una dorada o una lubina de ración (400–500 g) es para una persona.</li>
<li><strong>Rodajas o tranchas</strong> con espina central: unos 250 g.</li>
<li><strong>Lomos o filetes</strong> sin espina: unos 180 g.</li>
</ul>
<code class="formula">kg = (adultos + niños ÷ 2) × kg por adulto × ajuste de la comida<br>tiempo de horno ≈ 10 min por cada 2,5 cm de grosor a 200 °C</code>
<p>El tiempo de horno sigue la regla clásica de 10 minutos por cada 2,5 cm de grosor, medido en la parte más gruesa.</p>
<h2>Ejemplo</h2>
<p>Para 4 adultos y 2 niños con pescado entero como plato principal: (4 + 1) × 0,4 = <strong>2 kg</strong>, es decir, 4 doradas de 500 g. Si tienen 4 cm de grosor, tardan unos 16 minutos a 200 °C.</p>
<h2>Cómo interpretarlo</h2>
<p>El pescado está hecho cuando la carne se ve opaca y se separa fácil de la espina; si llega a 63 °C en el centro, que es lo que recomienda el Departamento de Agricultura de EE. UU. (USDA-FSIS), está seguro. Pide en la pescadería que te lo limpien y te lo preparen para el horno, y si es para muchos, mejor una pieza grande que muchas pequeñas: se hace más jugosa.</p>
""",
        "faq": [
            ("¿Cuánto pescado hay que comprar por persona?", "Unos 400 g por persona si es entero, 250 g si es en rodajas con espina y 180 g si son lomos limpios."),
            ("¿Para cuántas personas es una lubina de 1 kg?", "Una lubina o una dorada de 1 kg da para 2 o 3 personas si es el plato principal."),
            ("¿Cuánto tarda una dorada en el horno?", "Una dorada de ración, de unos 3–4 cm de grosor, tarda de 12 a 16 minutos a 200 °C. Si es más grande y gruesa, unos 20–25 minutos."),
        ],
        "relacionadas": ["cantidad-marisco-personas", "temperatura-interna-carne", "desalar-bacalao-tiempo", "horno-convencional-ventilador"],
    },
    {
        "slug": "cantidad-ensaladilla-rusa-personas",
        "titulo": "Calculadora de ensaladilla rusa por personas",
        "titulo_seo": "Cuántas patatas, huevos, atún y mayonesa para una ensaladilla rusa según los comensales",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula las patatas, zanahorias, huevos, latas de atún, guisantes, aceitunas y mayonesa para una ensaladilla rusa según las personas.",
        "palabras": ["ensaladilla rusa para 10 personas", "cantidades ensaladilla rusa", "cuantas patatas para ensaladilla", "ensaladilla rusa por persona", "ingredientes ensaladilla rusa", "mayonesa para ensaladilla"],
        "intro": "Pon cuántas personas sois y si la ensaladilla es un primer plato o una tapa para picar con otras cosas.",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
            {"id": "ra", "etiqueta": "Cómo se sirve", "tipo": "opciones", "valor": "1", "opciones": [("1", "Primer plato o plato único de verano"), ("0.4", "Tapa o aperitivo con más cosas")]},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas personas sois.";
var f = v.n * Number(v.ra), may = f * 60;
return [["Patatas (kg)", f * 0.2, "num"], ["Zanahorias (g)", f * 30, "int"], ["Huevos cocidos", Math.ceil(f * 0.75), "int"],
        ["Atún escurrido (g)", f * 30, "int"], ["Latas de atún de unos 52 g escurrido", Math.ceil(f * 30 / 52), "int"],
        ["Guisantes cocidos (g)", f * 20, "int"], ["Aceitunas (g)", f * 15, "int"], ["Mayonesa (g)", may, "int"],
        ["Para mayonesa casera: huevos", Math.ceil(may / 250), "int"], ["Para mayonesa casera: aceite (ml)", may * 0.8, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica una ración de cada ingrediente por las personas. Como primer plato se cuentan por persona:</p>
<ul>
<li>200 g de patata (pesada cruda y con piel).</li>
<li>30 g de zanahoria y 20 g de guisantes cocidos.</li>
<li>Tres cuartos de huevo cocido, redondeando hacia arriba.</li>
<li>30 g de atún escurrido y 15 g de aceitunas.</li>
<li>60 g de mayonesa.</li>
</ul>
<p>Como tapa, con más cosas para picar, se cuenta un 40 % de esa ración. Para la mayonesa casera, 1 huevo da para unos 250 g de mayonesa con 200 ml de aceite.</p>
<code class="formula">ingrediente = personas × ración por persona × (1 si es primer plato o 0,4 si es tapa)</code>
<h2>Ejemplo</h2>
<p>Para 6 personas como primer plato: <strong>1,2 kg de patatas</strong>, 180 g de zanahoria, 5 huevos, 180 g de atún (4 latas pequeñas), 120 g de guisantes, 90 g de aceitunas y 360 g de mayonesa, que en casa se hacen con 2 huevos y unos 290 ml de aceite.</p>
<h2>Cómo interpretarlo</h2>
<p>Las cantidades son para una ensaladilla clásica, con bastante patata. Si os gusta más cremosa, añade mayonesa poco a poco hasta el punto que queráis. Cuece la patata con piel para que no se empape de agua y deja que se enfríe antes de mezclar. La mayonesa casera lleva huevo crudo: guarda la ensaladilla en la nevera, consúmela en el día y no la dejes al sol en las comidas de verano.</p>
""",
        "faq": [
            ("¿Cuántas patatas hacen falta para una ensaladilla rusa para 10 personas?", "Unos 2 kg de patatas como primer plato, o unos 800 g si es una tapa con más cosas para picar."),
            ("¿Cuánta mayonesa lleva una ensaladilla por persona?", "Unos 60 g por ración de primer plato: para 6 personas, unos 360 g, un bote mediano."),
            ("¿Cuánto dura la ensaladilla rusa en la nevera?", "Con mayonesa casera, mejor consumirla en el día. Con mayonesa comercial, uno o dos días en la nevera bien tapada."),
        ],
        "relacionadas": ["cantidad-alioli-mayonesa", "tiempo-coccion-huevos", "tortilla-patatas-cantidades", "cantidad-tapas-por-persona"],
    },
    {
        "slug": "cantidad-chocolate-churros-personas",
        "titulo": "Calculadora de chocolate con churros por personas",
        "titulo_seo": "Cuánto chocolate a la taza y cuántos churros hacen falta para una chocolatada",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los litros de chocolate a la taza, la leche, el chocolate y la maicena, y los churros o porras para una chocolatada según las personas.",
        "palabras": ["chocolate con churros para 20 personas", "cuantos churros por persona", "chocolatada cantidades", "chocolate a la taza litros por persona", "cuantos litros de chocolate para una fiesta", "porras por persona"],
        "intro": "Pon cuántas personas vienen, el tamaño de las tazas, cuántas tazas toma cada uno y si habrá churros finos, porras o de los dos.",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 10, "paso": 1, "min": 1},
            {"id": "ta", "etiqueta": "Tamaño de la taza", "tipo": "opciones", "valor": "0.2", "opciones": [("0.15", "Pequeña (150 ml)"), ("0.2", "Normal (200 ml)"), ("0.25", "Grande o tazón (250 ml)")]},
            {"id": "nt", "etiqueta": "Tazas por persona", "valor": 1, "paso": "any", "min": 0},
            {"id": "ch", "etiqueta": "Qué se come", "tipo": "opciones", "valor": "finos", "opciones": [("finos", "Churros finos (5 por persona)"), ("porras", "Porras (2 por persona)"), ("mixto", "De los dos (3 churros y 1 porra por persona)"), ("ninguno", "Solo chocolate")]},
            {"id": "ap", "etiqueta": "Apetito", "tipo": "opciones", "valor": "1", "opciones": [("0.7", "Merienda ligera"), ("1", "Normal"), ("1.4", "Mucho apetito o desayuno fuerte")], "segun": {"ch": {"finos": "Apetito", "porras": "Apetito", "mixto": "Apetito", "ninguno": None}}},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas personas vienen.";
if (!(v.nt >= 0)) return "Pon las tazas por persona.";
var l = v.n * Number(v.ta) * v.nt, r = [];
if (l > 0) {
  r.push(["Chocolate a la taza (litros)", l, "num"]); r.push(["Leche (litros)", l * 1.05, "num"]);
  r.push(["Chocolate negro para fundir (g)", l * 200, "int"]); r.push(["Maicena para espesar (g)", l * 20, "int"]); r.push(["Azúcar, al gusto (g)", l * 50, "int"]);
}
var a = Number(v.ap), cf = 0, po = 0;
if (v.ch === "finos") cf = Math.ceil(v.n * 5 * a);
if (v.ch === "porras") po = Math.ceil(v.n * 2 * a);
if (v.ch === "mixto") { cf = Math.ceil(v.n * 3 * a); po = Math.ceil(v.n * a); }
if (cf > 0) r.push(["Churros finos", cf, "int"]);
if (po > 0) r.push(["Porras", po, "int"]);
if (cf + po > 0) { var kg = (cf * 25 + po * 60) / 1000; r.push(["Peso de churros y porras (kg)", kg, "num"]); r.push(["Harina para hacerlos en casa (g)", kg * 450, "int"]); }
if (r.length === 0) return "Con esas opciones no hay nada que preparar.";
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El chocolate es el número de personas por las tazas que toma cada una y por el tamaño de la taza. Para un chocolate a la taza espeso hecho en casa se cuentan, por cada litro: un poco más de un litro de leche (parte se evapora al hervir), 200 g de chocolate negro, 20 g de maicena y unos 50 g de azúcar si el chocolate no es muy dulce.</p>
<code class="formula">litros de chocolate = personas × tazas por persona × tamaño de la taza<br>churros = personas × churros por persona × apetito</code>
<p>Con apetito normal se cuentan 5 churros finos o 2 porras por persona. Un churro fino pesa unos 25 g y una porra unos 60 g. Para hacerlos en casa, la harina es más o menos el 45 % del peso de los churros fritos, porque la masa lleva agua y absorbe algo de aceite.</p>
<h2>Ejemplo</h2>
<p>10 personas con una taza normal cada una y churros finos: <strong>2 litros de chocolate</strong>, con 2,1 litros de leche, 400 g de chocolate negro y 40 g de maicena, y 50 churros, que pesan 1,25 kg y llevan unos 563 g de harina.</p>
<h2>Cómo interpretarlo</h2>
<p>Si usas una tableta de chocolate a la taza, sigue las proporciones del paquete, que ya lleva el espesante. Para una chocolatada popular, mejor pedir los churros a una churrería y calcular un poco más por si repiten. El chocolate se mantiene caliente en una olla al baño maría o en un termo grande.</p>
""",
        "faq": [
            ("¿Cuántos churros se calculan por persona?", "Unos 5 churros finos o 2 porras por persona para una merienda normal; para un desayuno fuerte, 7 churros o 3 porras."),
            ("¿Cuánto chocolate hace falta para 20 personas?", "Con una taza de 200 ml por persona, 4 litros de chocolate: unos 4,2 litros de leche y 800 g de chocolate negro."),
            ("¿Cuánta maicena lleva el chocolate a la taza?", "Unos 20 g por litro, disueltos en un poco de leche fría antes de añadirlos. Con más maicena queda más espeso."),
        ],
        "relacionadas": ["masa-churros-cantidades", "templar-chocolate", "cantidad-arroz-con-leche", "escalar-receta"],
    },
    {
        "slug": "cantidad-sushi-personas",
        "titulo": "Calculadora de sushi por personas",
        "titulo_seo": "Cuántas piezas de sushi, arroz y pescado por persona para una cena",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula las piezas de sushi, el arroz crudo, el pescado, las hojas de alga nori y el vinagre de arroz para una cena según las personas.",
        "palabras": ["cuantas piezas de sushi por persona", "sushi para 4 personas cantidades", "cuanto arroz para sushi por persona", "pescado para sushi por persona", "hojas de nori cuantas", "hacer sushi en casa cantidades"],
        "intro": "Pon cuántas personas cenan, si el sushi es el plato principal o un entrante y qué parte serán nigiris (bolitas de arroz con el pescado encima); el resto se calcula como makis (rollos con alga).",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "ra", "etiqueta": "Cómo se sirve", "tipo": "opciones", "valor": "12", "opciones": [("6", "Entrante (6 piezas por persona)"), ("12", "Cena normal (12 piezas)"), ("18", "Mucho apetito (18 piezas)")]},
            {"id": "pn", "etiqueta": "Parte de nigiris", "valor": 30, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas personas cenan.";
if (!(v.pn >= 0 && v.pn <= 100)) return "Pon la parte de nigiris entre 0 y 100 %.";
var t = v.n * Number(v.ra), ni = Math.round(t * v.pn / 100), ma = t - ni;
var ac = ni * 15 + ma * 18, cr = ac / 2.2, pe = ni * 12 + ma * 6;
return [["Piezas en total", t, "int"], ["Nigiris", ni, "int"], ["Piezas de maki", ma, "int"],
        ["Arroz para sushi crudo (g)", cr, "int"], ["Arroz ya cocido (g)", ac, "int"], ["Pescado limpio (g)", pe, "int"],
        ["Pescado a comprar, con un 15 % de merma (g)", pe / 0.85, "int"], ["Hojas de alga nori", Math.ceil(ma / 12), "int"],
        ["Vinagre de arroz sazonado (ml)", cr * 0.15, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calculan las piezas: unas 12 por persona en una cena, 6 como entrante y 18 con mucho apetito. Después se reparten entre nigiris y makis y se cuenta lo que lleva cada pieza:</p>
<ul>
<li>Un nigiri: unos 15 g de arroz cocido y 12 g de pescado.</li>
<li>Una pieza de maki: unos 18 g de arroz cocido y 6 g de pescado (el resto es verdura, aguacate o queso).</li>
<li>Una hoja de nori da para unas 12 piezas de maki, en dos rollos finos.</li>
</ul>
<code class="formula">arroz crudo = arroz cocido ÷ 2,2<br>vinagre sazonado = 15 ml por cada 100 g de arroz crudo</code>
<h2>Ejemplo</h2>
<p>Para 4 personas, cena normal, con un 30 % de nigiris: 48 piezas, 14 nigiris y 34 piezas de maki. Hacen falta 822 g de arroz cocido, es decir, <strong>374 g de arroz crudo</strong>, 372 g de pescado limpio (unos 438 g comprados), 3 hojas de nori y unos 56 ml de vinagre sazonado.</p>
<h2>Cómo interpretarlo</h2>
<p>Usa arroz de grano corto para sushi y lávalo hasta que el agua salga clara. El pescado que se come crudo tiene que haberse congelado antes para evitar el anisakis: la Agencia Española de Seguridad Alimentaria (AESAN) y el Ministerio de Consumo recomiendan congelarlo al menos 5 días en un congelador doméstico de tres estrellas o más, a −20 °C, si no lo compras ya congelado. El salmón y el atún son los más habituales; las gambas y el surimi se usan cocidos.</p>
""",
        "faq": [
            ("¿Cuántas piezas de sushi se calculan por persona?", "Unas 12 piezas si es la cena principal, 6 si es un entrante y de 15 a 18 si sois de mucho comer."),
            ("¿Cuánto arroz de sushi por persona?", "Para 12 piezas, unos 200 g de arroz cocido, que son unos 90 o 95 g de arroz crudo."),
            ("¿Hay que congelar el pescado para hacer sushi?", "Sí, si no viene ya congelado. La AESAN recomienda congelarlo al menos 5 días a −20 °C para eliminar el anisakis."),
        ],
        "relacionadas": ["arroz-agua-proporcion", "cantidad-pasta-arroz-por-persona", "cantidad-pescado-horno-personas", "escalar-receta"],
    },
    {
        "slug": "cantidad-canelones-personas",
        "titulo": "Calculadora de canelones por personas",
        "titulo_seo": "Cuántas placas, carne y bechamel para canelones según los comensales",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula las placas de canelones, la carne del relleno, la cebolla, la bechamel (leche, harina y mantequilla) y el queso según las personas.",
        "palabras": ["canelones para 10 personas", "cuantos canelones por persona", "cantidades canelones", "cuanta bechamel para canelones", "carne para canelones por persona", "canelones de sant esteve cantidades"],
        "intro": "Pon cuántas personas sois y cuántos canelones vais a servir a cada una: 4 o 5 si son plato principal y 3 si van de primero con otro plato detrás.",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
            {"id": "c", "etiqueta": "Canelones por persona", "valor": 4, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas personas sois.";
if (!(v.c > 0)) return "Pon cuántos canelones por persona.";
var t = v.n * v.c, b = t * 40;
return [["Canelones en total", t, "int"], ["Cajas de 20 placas", Math.ceil(t / 20), "int"],
        ["Carne para el relleno (g)", t * 30, "int"], ["Cebolla (g)", t * 10, "int"],
        ["Bechamel (ml)", b, "int"], ["Para la bechamel: leche (ml)", b, "int"], ["Para la bechamel: harina (g)", b * 0.05, "int"], ["Para la bechamel: mantequilla (g)", b * 0.05, "int"],
        ["Queso rallado para gratinar (g)", t * 6, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplican las personas por los canelones de cada una, y cada canelón lleva:</p>
<ul>
<li>Una placa de pasta (las cajas suelen traer 20).</li>
<li>30 g de carne para el relleno (mezcla de cerdo, ternera y pollo, o lo que sobró del asado o del cocido) y 10 g de cebolla.</li>
<li>40 ml de bechamel para cubrirlo, hecha con 50 g de harina y 50 g de mantequilla por litro de leche: más ligera que la de las croquetas.</li>
<li>6 g de queso rallado para gratinar.</li>
</ul>
<code class="formula">canelones = personas × canelones por persona<br>ingrediente = canelones × cantidad por canelón</code>
<h2>Ejemplo</h2>
<p>Para 6 personas a 4 canelones: 24 canelones, <strong>2 cajas de placas</strong>, 720 g de carne, 240 g de cebolla, casi 1 litro de bechamel (960 ml de leche con 48 g de harina y 48 g de mantequilla) y unos 145 g de queso rallado.</p>
<h2>Cómo interpretarlo</h2>
<p>Compra alguna placa de más, porque al cocerlas siempre se rompe alguna. Si el relleno lleva también foie, setas o espinacas, puedes bajar un poco la carne. Pon una capa fina de bechamel o de tomate en el fondo de la fuente para que no se peguen. Los canelones se congelan bien sin gratinar.</p>
""",
        "faq": [
            ("¿Cuántos canelones se ponen por persona?", "De 4 a 5 si son el plato principal y 3 si van de primero con otro plato después."),
            ("¿Cuánta carne hace falta para 24 canelones?", "Unos 720 g de carne, a 30 g por canelón, más la cebolla del sofrito."),
            ("¿Cuánta bechamel lleva una fuente de canelones?", "Unos 40 ml por canelón: para 24 canelones, casi 1 litro de leche."),
        ],
        "relacionadas": ["bechamel-proporciones", "cantidad-lasana-personas", "cantidad-croquetas-bechamel", "cantidad-pasta-arroz-por-persona"],
    },
    {
        "slug": "cantidad-lasana-personas",
        "titulo": "Calculadora de lasaña por personas y fuente",
        "titulo_seo": "Cuántas placas, carne, tomate y bechamel para una lasaña según la fuente",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula las placas, la carne, el tomate, la bechamel y el queso para una lasaña según el tamaño de la fuente, las capas y los comensales.",
        "palabras": ["lasaña para 6 personas", "cuantas placas de lasaña", "cantidades lasaña", "lasaña fuente 30x20", "cuanta bechamel para lasaña", "carne para lasaña por persona"],
        "intro": "Pon las medidas de tu fuente por dentro, cuántas capas de relleno quieres y cuántas personas sois. Si en una fuente no cabe para todos, se calcula cuántas fuentes hacen falta.",
        "campos": [
            {"id": "la", "etiqueta": "Largo de la fuente", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "an", "etiqueta": "Ancho de la fuente", "valor": 20, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "cp", "etiqueta": "Capas de relleno", "valor": 3, "paso": 1, "min": 1, "max": 6},
            {"id": "n", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.la > 0) || !(v.an > 0)) return "Pon el largo y el ancho de la fuente.";
if (!(v.cp >= 1)) return "Pon al menos una capa de relleno.";
if (!(v.n > 0)) return "Pon cuántas personas sois.";
var a = v.la * v.an, rac = a * v.cp / 300;
if (rac < 1) return "La fuente es demasiado pequeña: no llega a una ración.";
var f = Math.ceil(v.n / Math.floor(rac)), cpl = Math.ceil(a / 150);
return [["Fuentes necesarias", f, "int"], ["Raciones por fuente", Math.floor(rac), "int"], ["Placas de lasaña", f * cpl * (v.cp + 1), "int"],
        ["Carne picada (g)", f * a * v.cp * 0.278, "int"], ["Cebolla (g)", f * a * v.cp * 0.083, "int"], ["Tomate triturado o frito (g)", f * a * v.cp * 0.222, "int"],
        ["Bechamel (ml)", f * a * (v.cp + 1) * 0.3125, "int"], ["Queso rallado para gratinar (g)", f * a * 0.167, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las cantidades dependen de la superficie de la fuente (largo por ancho) y del número de capas. Una lasaña lleva una capa de placas más que de relleno: abajo y arriba siempre va pasta. Por cada centímetro cuadrado de fuente se cuentan:</p>
<ul>
<li>En cada capa de relleno: 0,28 g de carne picada, 0,08 g de cebolla y 0,22 g de tomate.</li>
<li>En cada capa de placas: 0,31 ml de bechamel.</li>
<li>Arriba: 0,17 g de queso rallado.</li>
<li>Una placa cubre unos 150 cm², contando que se solapan un poco o se recortan.</li>
</ul>
<code class="formula">superficie = largo × ancho<br>raciones por fuente ≈ superficie × capas ÷ 300<br>placas = superficie ÷ 150 (redondeado hacia arriba) × (capas + 1)</code>
<h2>Ejemplo</h2>
<p>Una fuente de 30 × 20 cm (600 cm²) con 3 capas da para <strong>6 raciones</strong> y lleva 16 placas, 500 g de carne picada, 150 g de cebolla, 400 g de tomate, 750 ml de bechamel y 100 g de queso.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una lasaña de carne clásica, de unos 5 a 6 cm de alto con 3 capas. Si la fuente es poco honda, no cabrán tantas capas: baja el número. Las placas que no necesitan cocción previa piden más líquido, así que no escatimes la bechamel ni el tomate. Deja reposar la lasaña 10 minutos al sacarla del horno para cortarla en raciones limpias.</p>
""",
        "faq": [
            ("¿Cuántas placas de lasaña lleva una fuente de 30 x 20?", "Unas 4 placas por capa: con 3 capas de relleno, 16 placas en total."),
            ("¿Para cuántas personas da una lasaña en una fuente de 30 x 20?", "Con 3 capas de relleno, para unas 6 raciones de plato principal."),
            ("¿Cuánta carne lleva una lasaña para 6 personas?", "Unos 500 g de carne picada, que se sofríe con la cebolla y el tomate."),
        ],
        "relacionadas": ["cantidad-canelones-personas", "bechamel-proporciones", "cantidad-pasta-arroz-por-persona", "cantidad-croquetas-bechamel"],
    },
    {
        "slug": "cantidad-migas-personas",
        "titulo": "Calculadora de migas por personas",
        "titulo_seo": "Cuánto pan, chorizo, panceta y ajos para unas migas según las personas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el pan, el agua, el chorizo, la panceta, los ajos y el aceite para unas migas de pastor o manchegas según las personas.",
        "palabras": ["migas para 10 personas", "cantidades migas de pastor", "cuanto pan para migas por persona", "migas manchegas ingredientes", "migas extremeñas cantidades", "chorizo para migas"],
        "intro": "Pon cuántas personas sois y si las migas son el plato principal o una tapa para picar con otras cosas.",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
            {"id": "ra", "etiqueta": "Cómo se sirven", "tipo": "opciones", "valor": "1", "opciones": [("1", "Plato principal"), ("0.4", "Tapa o aperitivo con más cosas")]},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas personas sois.";
var f = v.n * Number(v.ra);
return [["Pan del día anterior (g)", f * 150, "int"], ["Barras de pan de unos 250 g", Math.ceil(f * 150 / 250), "int"], ["Agua con sal para humedecer (ml)", f * 75, "int"],
        ["Chorizo (g)", f * 50, "int"], ["Panceta (g)", f * 50, "int"], ["Dientes de ajo", Math.ceil(f * 2), "int"], ["Aceite de oliva (ml)", f * 30, "int"],
        ["Pimientos verdes (opcional)", Math.ceil(f / 3), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica una ración de cada ingrediente por las personas. Como plato principal se cuentan por persona:</p>
<ul>
<li>150 g de pan duro del día anterior, cortado en trozos pequeños o en láminas finas.</li>
<li>75 ml de agua con sal para humedecerlo (la mitad del peso del pan).</li>
<li>50 g de chorizo y 50 g de panceta.</li>
<li>2 dientes de ajo y 30 ml de aceite de oliva.</li>
<li>Un pimiento verde frito por cada 3 personas, si os gusta acompañarlas.</li>
</ul>
<p>Como tapa, con más cosas para picar, se cuenta un 40 % de esa ración.</p>
<code class="formula">ingrediente = personas × ración por persona × (1 si es plato principal o 0,4 si es tapa)</code>
<h2>Ejemplo</h2>
<p>Para 6 personas como plato principal: <strong>900 g de pan</strong> (4 barras), 450 ml de agua, 300 g de chorizo, 300 g de panceta, 12 dientes de ajo, 180 ml de aceite y 2 pimientos verdes.</p>
<h2>Cómo interpretarlo</h2>
<p>El pan se humedece con el agua la noche antes o un par de horas antes, tapado con un paño, para que quede húmedo pero no empapado. Primero se fríen los ajos y la carne, se apartan y en esa grasa se van moviendo las migas a fuego medio hasta que quedan sueltas y doradas. En muchos sitios se sirven con uvas, melón, huevo frito o sardinas.</p>
""",
        "faq": [
            ("¿Cuánto pan hace falta para unas migas para 4 personas?", "Unos 600 g de pan duro, más o menos dos barras y media de 250 g."),
            ("¿Cuánta agua se echa al pan de las migas?", "Más o menos la mitad de su peso: para 1 kg de pan, medio litro de agua con sal, añadida poco a poco."),
            ("¿Qué pan es mejor para las migas?", "Un pan de miga prieta del día anterior, como la hogaza o el pan candeal. El pan de barra muy aireado se deshace."),
        ],
        "relacionadas": ["cantidad-tapas-por-persona", "cantidad-cocido-madrileno-personas", "cantidad-carne-barbacoa-personas"],
    },
    {
        "slug": "cantidad-pizzas-personas",
        "titulo": "Calculadora de pizzas por personas",
        "titulo_seo": "Cuántas pizzas pedir o hacer según las personas y el tamaño",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántas pizzas pedir o hacer para una cena o una fiesta según los adultos, los niños, el hambre y el tamaño de la pizza, y lo que cuesta.",
        "palabras": ["cuantas pizzas para 10 personas", "cuantas pizzas pedir", "pizzas por persona", "cuantas porciones de pizza por persona", "pizza familiar para cuantas personas", "pizzas para una fiesta"],
        "intro": "Pon cuántos adultos y niños sois, el hambre que hay, el tamaño de las pizzas y si hay más comida. El resultado se redondea hacia arriba.",
        "campos": [
            {"id": "a", "etiqueta": "Adultos", "valor": 6, "paso": 1, "min": 0},
            {"id": "n", "etiqueta": "Niños", "valor": 2, "paso": 1, "min": 0},
            {"id": "ap", "etiqueta": "Hambre", "tipo": "opciones", "valor": "3", "opciones": [("2", "Poca: 2 porciones de pizza mediana por adulto"), ("3", "Normal: 3 porciones"), ("4", "Mucha: 4 porciones")]},
            {"id": "t", "etiqueta": "Tamaño de la pizza", "tipo": "opciones", "valor": "1",
             "opciones": [("0.64", "Pequeña o individual (unos 24 cm)"), ("1", "Mediana (unos 30 cm, 8 porciones)"), ("1.36", "Grande (unos 35 cm)"), ("1.78", "Familiar (unos 40 cm)")]},
            {"id": "e", "etiqueta": "Otra comida", "tipo": "opciones", "valor": "1", "opciones": [("1", "Solo pizza"), ("0.75", "Con entrantes, ensalada o picoteo")]},
            {"id": "pr", "etiqueta": "Precio por pizza (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var a = v.a > 0 ? v.a : 0, n = v.n > 0 ? v.n : 0;
if (!(a + n > 0)) return "Pon cuántas personas sois.";
var ap = Number(v.ap), t = Number(v.t), e = Number(v.e);
var porc = (a * ap + n * ap / 2) * e;
var pizzas = Math.ceil(porc / 8 / t - 0.05);
if (pizzas < 1) pizzas = 1;
var r = [["Pizzas", pizzas, "int"], ["Porciones de pizza mediana que hacen falta", porc, "num"],
         ["Superficie de pizza por adulto (cm²)", ap * e * 706.9 / 8, "int"],
         ["Pizza que sobra (en pizzas)", Math.max(0, pizzas - porc / 8 / t), "num"],
         ["Harina si las haces en casa (g)", Math.round(pizzas * 150 * t / 10) * 10, "int"]];
if (v.pr > 0) { r.push(["Coste total", pizzas * v.pr, "eur"]); r.push(["Coste por persona", pizzas * v.pr / (a + n), "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuenta en porciones de pizza mediana (30 cm cortada en 8): un adulto come unas 2 si hay poca hambre, 3 normalmente y 4 si hay mucha; un niño, la mitad. Si hay entrantes o ensalada, se come una cuarta parte menos. Luego se pasa al tamaño de pizza elegido según su superficie, que crece con el cuadrado del diámetro:</p>
<code class="formula">porciones = (adultos × porciones por adulto + niños × porciones por adulto ÷ 2) × otra comida<br>pizzas = porciones ÷ 8 ÷ (diámetro ÷ 30)², redondeado hacia arriba</code>
<p>Una pizza familiar de 40 cm tiene 1,78 veces la superficie de una mediana; una individual de 24 cm, solo 0,64. Para la masa se cuentan unos 150 g de harina por pizza mediana, en proporción para los otros tamaños.</p>
<h2>Ejemplo</h2>
<p>6 adultos con hambre normal y 2 niños, solo pizza: 6 × 3 + 2 × 1,5 = 21 porciones de mediana, que son 21 ÷ 8 = 2,6 pizzas: <strong>3 pizzas medianas</strong>. Si las pedís familiares, 21 ÷ 8 ÷ 1,78 = 1,5: 2 familiares.</p>
<h2>Cómo interpretarlo</h2>
<p>Las familiares suelen salir más baratas por bocado, pero con varias medianas hay más variedad de sabores. Si hay adolescentes o es la cena después de hacer deporte, elige "mucha hambre". Para una fiesta larga en la que se picotea, cuenta 2 o 3 porciones por persona y algo de entrantes.</p>
""",
        "faq": [
            ("¿Cuántas pizzas hacen falta para 10 personas?", "Con hambre normal y solo pizza, unas 4 medianas o 3 familiares para 10 adultos (30 porciones de mediana)."),
            ("¿Para cuántas personas es una pizza familiar?", "Una familiar de 40 cm da para 4 o 5 personas con hambre normal, o para 3 o 4 con mucha hambre."),
            ("¿Cuántas porciones de pizza come una persona?", "Un adulto suele comer 3 porciones de una pizza mediana de 8; un niño, 1 o 2."),
        ],
        "relacionadas": ["masa-pizza-bolas", "cantidad-comida-fiesta", "dividir-cuenta", "cantidad-tapas-por-persona"],
    },
    {
        "slug": "cantidad-potaje-vigilia-personas",
        "titulo": "Calculadora de potaje de vigilia: ingredientes por personas",
        "titulo_seo": "Cuántos garbanzos, espinacas y bacalao para un potaje de vigilia según las personas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los garbanzos, las espinacas, el bacalao, los huevos, la cebolla, el tomate y el agua para un potaje de vigilia de Semana Santa según las personas.",
        "palabras": ["potaje de vigilia cantidades", "potaje de vigilia para 6 personas", "cuantos garbanzos por persona potaje", "cuanto bacalao para potaje", "ingredientes potaje de vigilia", "potaje de garbanzos y espinacas"],
        "intro": "Pon cuántas personas vais a comer, si el potaje es plato único o hay más platos, y si el bacalao lo compras ya desalado o en salazón.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
            {"id": "ap", "etiqueta": "Apetito", "tipo": "opciones", "valor": "1",
             "opciones": [("0.75", "Primer plato o hay más platos"), ("1", "Plato único normal"), ("1.25", "Mucho apetito o queréis que sobre")]},
            {"id": "b", "etiqueta": "Bacalao", "tipo": "opciones", "valor": "des",
             "opciones": [("des", "Ya desalado, en migas o lomos"), ("sal", "En salazón, para desalar en casa")]},
        ],
        "calculo": r"""
var p = Math.round(v.p);
if (!(p >= 1)) return "Pon cuántas personas sois.";
var k = p * Number(v.ap);
var bac = k * 70;
var r = [["Garbanzos secos (g)", k * 80, "int"], ["Espinacas frescas (g)", k * 100, "int"],
         [v.b === "sal" ? "Bacalao en salazón (g)" : "Bacalao desalado (g)", v.b === "sal" ? bac / 1.2 : bac, "int"],
         ["Huevos para cocer", Math.max(1, Math.ceil(k / 2)), "int"], ["Cebollas medianas", Math.max(1, Math.ceil(k / 4)), "int"],
         ["Tomates maduros o de rallar", Math.max(1, Math.ceil(k / 3)), "int"], ["Dientes de ajo", Math.max(2, Math.ceil(k / 2)), "int"],
         ["Rebanadas de pan para el majado", Math.max(1, Math.ceil(k / 3)), "int"], ["Pimentón dulce (cucharaditas)", Math.max(1, Math.round(k / 3)), "int"],
         ["Aceite de oliva (ml)", k * 15, "int"], ["Agua para empezar (litros)", k * 0.4, "num"]];
if (v.b === "sal") r.push(["Desalado del bacalao", "Migas, unas 6 horas; trozos de 1,5 a 2 cm, de 24 a 36 horas; lomos de 3 cm, unas 48 horas. En agua fría en la nevera, cambiándola cada 8 horas", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan cantidades caseras por persona para un potaje de vigilia como plato único: 80 g de garbanzos secos, 100 g de espinacas frescas, 70 g de bacalao desalado, medio huevo cocido, un cuarto de cebolla, un tercio de tomate, medio diente de ajo, un tercio de rebanada de pan para el majado, 15 ml de aceite y unos 400 ml de agua. El apetito multiplica todo por 0,75, 1 o 1,25.</p>
<p>El bacalao en salazón gana más o menos un 20 % de peso al desalarse, así que se compra algo menos: los gramos desalados se dividen entre 1,2.</p>
<code class="formula">Cantidad = cantidad por persona × personas × apetito</code>
<h2>Ejemplo</h2>
<p>Para <strong>6 personas</strong> con apetito normal: 480 g de garbanzos, 600 g de espinacas, 420 g de bacalao desalado (unos 350 g en salazón), 3 huevos, 2 cebollas, 2 tomates, 3 dientes de ajo, 2 rebanadas de pan, 2 cucharaditas de pimentón, 90 ml de aceite y unos 2,4 litros de agua.</p>
<h2>Cómo interpretarlo</h2>
<p>Pon los garbanzos en remojo la noche anterior y échalos en el agua ya caliente para que no se endurezcan. Se hace un sofrito con la cebolla, el tomate y el pimentón, un majado con el ajo y el pan frito, y al final se añaden las espinacas y el bacalao, que solo necesita unos minutos. El huevo cocido se pica por encima al servir. Si usas espinacas congeladas, calcula unos 80 g por persona.</p>
""",
        "faq": [
            ("¿Cuántos garbanzos por persona para un potaje?", "Unos 80 g de garbanzos secos por persona si es plato único, y unos 60 g si es primer plato."),
            ("¿Cuánto bacalao lleva un potaje de vigilia para 4 personas?", "Unos 280 g de bacalao desalado, unos 230 g si lo compras en salazón."),
            ("¿Cuánto tiempo hay que desalar el bacalao para el potaje?", "Las migas, unas 6 horas; los trozos de 1,5 a 2 cm, de 24 a 36 horas, y los lomos gruesos de 3 cm, unas 48 horas, en agua fría en la nevera y cambiando el agua cada 8 horas."),
        ],
        "relacionadas": ["cantidad-legumbres-por-persona", "desalar-bacalao-tiempo", "coccion-legumbres", "escalar-receta"],
    },
    {
        "slug": "mazapan-casero-cantidades",
        "titulo": "Mazapán casero: cantidades de almendra, azúcar y huevo",
        "titulo_seo": "Cuánta almendra y azúcar para hacer mazapán casero",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la almendra molida, el azúcar y la clara de huevo para hacer el mazapán casero que quieras y cuántas figuritas salen.",
        "palabras": ["mazapan casero cantidades", "receta mazapan casero", "cuanta almendra para mazapan", "figuritas de mazapan receta", "mazapan almendra azucar proporcion", "mazapan de toledo casero"],
        "intro": "Pon cuánto mazapán quieres hacer, la proporción de almendra que prefieres y el peso de cada figurita. Sale la almendra molida, el azúcar glas, la clara y el huevo para pintarlas.",
        "campos": [
            {"id": "g", "etiqueta": "Mazapán que quieres hacer", "valor": 500, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "pr", "etiqueta": "Proporción de almendra", "tipo": "opciones", "valor": "50",
             "opciones": [("50", "Clásica: la misma almendra que azúcar"), ("60", "Más almendra y menos dulce: 60 % de almendra y 40 % de azúcar")]},
            {"id": "pz", "etiqueta": "Peso de cada figurita", "valor": 15, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
var g = Number(v.g), fa = Number(v.pr) / 100;
if (!(g > 0)) return "Pon cuántos gramos de mazapán quieres hacer.";
if (!(fa > 0 && fa < 1)) return "Elige la proporción de almendra.";
var seco = g / 1.06, alm = seco * fa, az = seco * (1 - fa), cl = seco * 0.06;
var r = [["Almendra cruda pelada y molida muy fina (g)", alm, "int"], ["Azúcar glas (g)", az, "int"], ["Clara de huevo (g)", cl, "int"],
         ["Claras de huevo (unos 30 g cada una)", Math.max(0.5, Math.round(cl / 30 * 2) / 2), "num"],
         ["Almendra sobre el total", alm / g * 100, "pct"]];
if (v.pz > 0) { var n = Math.floor(g / v.pz); r.push(["Figuritas que salen", n, "int"]); r.push(["Yemas para pintarlas", Math.max(1, Math.ceil(n / 40)), "int"]); }
r.push(["Horno", "Solo para dorar: gratinar a 220-250 °C de 2 a 4 minutos, vigilando que no se quemen", "texto"]);
return r;
""",
        "explicacion": """
<h2>La receta base</h2>
<p>El mazapán es una pasta de almendra y azúcar. La receta casera clásica usa la <strong>misma cantidad de almendra cruda molida que de azúcar glas</strong>, y un poco de clara de huevo para ligar la pasta: unos 30 g de clara (una clara) por cada 500 g de almendra y azúcar, un 6 %. Si te gusta menos dulce, puedes subir la almendra al 60 %.</p>
<code class="formula">almendra + azúcar = mazapán ÷ 1,06<br>clara = (almendra + azúcar) × 0,06</code>
<p>Se mezclan la almendra y el azúcar, se añade la clara poco a poco hasta tener una pasta que no se pegue, se deja reposar unas horas en la nevera envuelta en film, se forman las figuritas, se pintan con yema batida y se gratinan solo un momento para que se doren.</p>
<h2>Ejemplo</h2>
<p>Para 500 g de mazapán clásico: 500 ÷ 1,06 = 472 g de almendra y azúcar, es decir, <strong>236 g de almendra molida, 236 g de azúcar glas y unos 28 g de clara</strong> (una clara). Con figuritas de 15 g salen 33.</p>
<h2>Consejos</h2>
<p>Muele la almendra muy fina pero sin que suelte el aceite: hazlo a golpes cortos y con parte del azúcar. Si la pasta queda seca, añade unas gotas más de clara; si queda pegajosa, un poco más de almendra. Guardado en un recipiente cerrado, el mazapán casero aguanta un par de semanas en un sitio fresco.</p>
""",
        "faq": [
            ("¿Qué proporción de almendra y azúcar lleva el mazapán?", "La clásica casera es mitad y mitad: la misma cantidad de almendra molida que de azúcar glas, con una clara de huevo por cada 500 g."),
            ("¿Se puede hacer mazapán sin huevo?", "Sí: en lugar de clara se liga con un almíbar de azúcar y agua o con un poco de agua y unas gotas de zumo de limón."),
            ("¿Cuántas figuritas salen de medio kilo de mazapán?", "Unas 33 de 15 g o unas 50 de 10 g, el tamaño de las figuritas de Navidad."),
        ],
        "relacionadas": ["turron-casero-proporciones", "polvorones-mantecados-cantidades", "cantidad-turron-navidad-personas", "galletas-caseras-cantidades"],
    },
    {
        "slug": "cantidad-fondue-raclette-personas",
        "titulo": "Cantidades para una fondue de queso o una raclette por personas",
        "titulo_seo": "Cuánto queso por persona para una fondue o una raclette",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el queso, el vino, el pan, las patatas y el embutido que hacen falta para una fondue de queso o una raclette según las personas.",
        "palabras": ["cuanto queso por persona fondue", "cantidad queso raclette por persona", "fondue de queso para 4", "raclette cantidades", "cuanto pan para fondue", "cena fondue cantidades"],
        "intro": "Elige si haces una fondue de queso o una raclette, cuántas personas sois y si es la cena principal o un picoteo con más cosas. Las cantidades son orientativas para adultos con buen apetito.",
        "campos": [
            {"id": "t", "etiqueta": "Qué vas a preparar", "tipo": "opciones", "valor": "fon",
             "opciones": [("fon", "Fondue de queso"), ("rac", "Raclette")]},
            {"id": "n", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "c", "etiqueta": "Tipo de comida", "tipo": "opciones", "valor": "pri",
             "opciones": [("pri", "Plato principal"), ("pic", "Picoteo o entrante, con más platos")]},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon cuántas personas sois.";
var f = v.c === "pic" ? 0.6 : 1, n = v.n * f;
var r = [];
if (v.t === "fon") {
  var q = 200 * n;
  r.push(["Queso en total (g)", q, "int"], ["Gruyère (g)", q / 2, "int"], ["Vacherin, emmental u otro queso suave (g)", q / 2, "int"],
         ["Vino blanco seco (ml)", 75 * n, "int"], ["Pan del día anterior, en dados (g)", 150 * n, "int"],
         ["Maicena (g)", Math.max(5, Math.round(2.5 * n)), "int"], ["Dientes de ajo para frotar la olla", Math.max(1, Math.ceil(v.n / 4)), "int"],
         ["Kirsch (opcional, ml)", 10 * n, "int"]);
} else if (v.t === "rac") {
  r.push(["Queso de raclette (g)", 200 * n, "int"], ["Patatas pequeñas con piel (g)", 250 * n, "int"],
         ["Embutido y jamón variados (g)", 100 * n, "int"], ["Pepinillos y cebollitas en vinagre (g)", 50 * n, "int"]);
} else return "Elige si es fondue o raclette.";
r.push(["Queso por persona", Math.round(200 * f) + " g", "texto"]);
return r;
""",
        "explicacion": """
<h2>Las cantidades por persona</h2>
<p>Para una cena en la que la fondue o la raclette es el plato principal se suelen calcular <strong>unos 200 g de queso por persona</strong>. Si es un picoteo con otros platos, se calcula un 60 % (unos 120 g).</p>
<ul>
<li><strong>Fondue de queso</strong>, por persona: 200 g de queso (la mitad gruyère y la mitad vacherin o emmental, la mezcla clásica «moitié-moitié»), 75 ml de vino blanco seco, 150 g de pan del día anterior en dados con corteza, una cucharadita de maicena para que no se corte y, si quieres, 1 cl de kirsch. Un diente de ajo por cada 4 personas para frotar la olla.</li>
<li><strong>Raclette</strong>, por persona: 200 g de queso de raclette en lonchas, 250 g de patatas pequeñas cocidas con piel, 100 g de embutido y jamón y 50 g de pepinillos y cebollitas en vinagre.</li>
</ul>
<h2>Ejemplo</h2>
<p>Una fondue de queso para 4 personas como plato principal: <strong>800 g de queso</strong> (400 g de gruyère y 400 g de vacherin), 300 ml de vino blanco, 600 g de pan y 10 g de maicena.</p>
<h2>Consejos</h2>
<p>El queso de la fondue tiene que fundirse a fuego suave y sin dejar de remover, sin que llegue a hervir, para que no se separe la grasa. El pan del día anterior aguanta mejor en el tenedor. Si hay niños o gente de poco comer, cuenta cada dos como un adulto.</p>
""",
        "faq": [
            ("¿Cuánto queso por persona para una fondue?", "Unos 200 g por persona si es la cena principal, y unos 120 g si hay más platos."),
            ("¿Cuánto queso de raclette por persona?", "También unos 200 g como plato principal, con unos 250 g de patatas por persona."),
            ("¿Qué vino se usa en la fondue de queso?", "Un vino blanco seco y ácido, porque la acidez ayuda a que el queso se funda sin hacer hebras. Se suele tomar el mismo vino en la cena."),
        ],
        "relacionadas": ["escalar-receta", "cantidad-cava-uvas-nochevieja", "cantidad-marisco-personas", "cuajada-queso-rendimiento"],
    },
    {
        "slug": "cantidad-cordero-guisado-caldereta",
        "titulo": "Cantidades para una caldereta de cordero por personas",
        "titulo_seo": "Cuánto cordero por persona para una caldereta o un guiso de cordero",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el cordero, las patatas, la verdura, el vino y el caldo para una caldereta o un guiso de cordero según las personas y el apetito.",
        "palabras": ["caldereta de cordero para 4", "cuanto cordero por persona guisado", "cantidad cordero caldereta", "guiso de cordero cantidades", "caldereta extremeña cantidades", "cordero guisado con patatas"],
        "intro": "Pon cuántas personas sois y elige si el guiso es el plato principal o va con otros platos. Las cantidades son para cordero troceado con hueso (paletilla, pierna o cuello), que es lo habitual en la caldereta.",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "c", "etiqueta": "Tipo de comida", "tipo": "opciones", "valor": "pri",
             "opciones": [("pri", "Plato principal"), ("abu", "Plato único con buen apetito"), ("seg", "Con entrantes u otros platos")]},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon cuántas personas sois.";
var f = {pri: 1, abu: 1.25, seg: 0.75}[v.c] || 1, n = v.n * f;
return [["Cordero troceado con hueso (g)", Math.round(350 * n / 50) * 50, "int"], ["Patatas (g)", Math.round(200 * n / 50) * 50, "int"],
        ["Cebollas medianas", Math.max(1, Math.round(n / 4)), "int"], ["Pimientos (rojo o verde)", Math.max(1, Math.round(n / 4)), "int"],
        ["Tomate maduro o triturado (g)", Math.round(50 * n), "int"], ["Dientes de ajo", Math.max(2, Math.round(n)), "int"],
        ["Vino blanco (ml)", Math.round(50 * n), "int"], ["Agua o caldo (ml)", Math.round(150 * n), "int"],
        ["Aceite de oliva (ml)", Math.round(15 * n), "int"], ["Pimentón (cucharaditas)", Math.max(1, Math.round(n / 2)), "int"],
        ["Hojas de laurel", v.n > 6 ? 3 : 2, "int"], ["Cordero por persona", Math.round(350 * f) + " g con hueso", "texto"]];
""",
        "explicacion": """
<h2>Las cantidades por persona</h2>
<p>Para una caldereta o un guiso de cordero como plato principal se calculan <strong>unos 350 g de cordero con hueso por persona</strong>, que se quedan en unos 200-250 g de carne limpia. Con buen apetito y como plato único, un 25 % más; si hay entrantes u otros platos, un 25 % menos.</p>
<p>Por persona: 350 g de cordero, 200 g de patatas, un cuarto de cebolla y de pimiento, 50 g de tomate, un diente de ajo, 50 ml de vino blanco, 150 ml de agua o caldo, una cucharada de aceite y media cucharadita de pimentón. Muchas recetas añaden también el hígado del cordero majado con el ajo para espesar la salsa.</p>
<h2>Ejemplo</h2>
<p>Para 4 personas como plato principal: <strong>1,4 kg de cordero</strong>, 800 g de patatas, 1 cebolla, 1 pimiento, 200 g de tomate, 4 dientes de ajo, 200 ml de vino blanco, 600 ml de agua o caldo, 60 ml de aceite y 2 cucharaditas de pimentón.</p>
<h2>Consejos</h2>
<p>Dora bien el cordero antes de añadir la verdura y el vino, y guísalo a fuego suave con la tapa entreabierta: el lechal está tierno en unos 45 minutos y el cordero pascual o de más edad necesita de una hora a hora y media. Las patatas se añaden en la última media hora para que no se deshagan. Como todos los guisos, está más rico de un día para otro.</p>
""",
        "faq": [
            ("¿Cuánto cordero por persona para una caldereta?", "Unos 350 g de cordero troceado con hueso por persona como plato principal, que son unos 200-250 g de carne."),
            ("¿Qué parte del cordero es mejor para guisar?", "La paletilla, el cuello y la falda, que tienen algo de grasa y colágeno y quedan jugosos en guiso. La pierna también vale."),
            ("¿Cuánto tarda en hacerse una caldereta de cordero?", "Entre 45 minutos (lechal) y hora y media (cordero de más edad) a fuego suave, más el tiempo de dorar la carne y el sofrito."),
        ],
        "relacionadas": ["cantidad-cordero-asado-personas", "cantidad-cocido-madrileno-personas", "escalar-receta", "cantidad-potaje-vigilia-personas"],
    },
    {
        "slug": "cantidad-crema-catalana-natillas",
        "titulo": "Cantidades para crema catalana o natillas caseras",
        "titulo_seo": "Leche, yemas, azúcar y maicena para crema catalana o natillas según las raciones",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la leche, las yemas de huevo, el azúcar y la maicena para hacer crema catalana o natillas caseras según las raciones que quieras.",
        "palabras": ["crema catalana cantidades", "natillas caseras para 6", "cuantas yemas para natillas", "crema catalana 1 litro de leche", "natillas proporciones", "receta natillas cantidades"],
        "intro": "Elige si haces crema catalana o natillas y cuántas raciones quieres. Cada ración es una cazuelita o un vasito de unos 125 ml de leche.",
        "campos": [
            {"id": "t", "etiqueta": "Qué vas a preparar", "tipo": "opciones", "valor": "cat",
             "opciones": [("cat", "Crema catalana"), ("nat", "Natillas")]},
            {"id": "n", "etiqueta": "Raciones", "valor": 8, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon cuántas raciones quieres.";
var l = 125 * v.n;
if (v.t === "cat") {
  return [["Leche entera (ml)", l, "int"], ["Yemas de huevo", Math.ceil(v.n), "int"], ["Azúcar para la crema (g)", 25 * v.n, "int"],
          ["Maicena (g)", 5 * v.n, "int"], ["Azúcar para quemar por encima (g)", 10 * v.n, "int"],
          ["Ramas de canela", Math.max(1, Math.round(l / 1000)), "int"], ["Pieles de limón (sin la parte blanca)", Math.max(1, Math.round(l / 1000)), "int"]];
} else if (v.t === "nat") {
  return [["Leche entera (ml)", l, "int"], ["Yemas de huevo", Math.ceil(0.75 * v.n), "int"], ["Azúcar (g)", Math.round(18.75 * v.n), "int"],
          ["Maicena (g)", Math.round(3 * v.n), "int"], ["Ramas de canela", Math.max(1, Math.round(l / 1000)), "int"],
          ["Pieles de limón (sin la parte blanca)", Math.max(1, Math.round(l / 1000)), "int"], ["Galletas María para poner encima (opcional)", Math.ceil(v.n), "int"]];
}
return "Elige crema catalana o natillas.";
""",
        "explicacion": """
<h2>Las proporciones</h2>
<p>Las dos son cremas de leche, yema y azúcar aromatizadas con canela y limón. La crema catalana lleva más yema y más maicena para quedar más espesa y aguantar el azúcar quemado por encima; las natillas son más ligeras y cremosas.</p>
<ul>
<li><strong>Crema catalana</strong>, por cada litro de leche (8 raciones): 8 yemas, 200 g de azúcar, 40 g de maicena y unos 80 g de azúcar para quemar.</li>
<li><strong>Natillas</strong>, por cada litro de leche (8 raciones): 6 yemas, 150 g de azúcar y 25 g de maicena.</li>
</ul>
<h2>Ejemplo</h2>
<p>Para 8 cazuelitas de crema catalana: <strong>1 litro de leche</strong>, 8 yemas, 200 g de azúcar, 40 g de maicena, una rama de canela, la piel de un limón y 80 g de azúcar para quemar.</p>
<h2>Consejos</h2>
<p>Infusiona la leche con la canela y el limón, disuelve la maicena en un poco de leche fría y bátela con las yemas y el azúcar. Cuécelo todo a fuego suave sin dejar de remover y retíralo en cuanto espese, antes de que hierva, para que no se corte. La crema catalana se quema justo antes de servir, con una plancha de hierro o un soplete.</p>
""",
        "faq": [
            ("¿Cuántas yemas lleva un litro de leche para natillas?", "Unas 6 yemas por litro, con 150 g de azúcar y 25 g de maicena. Para crema catalana, 8 yemas y 40 g de maicena."),
            ("¿Qué diferencia hay entre crema catalana y natillas?", "La crema catalana es más espesa (más yema y maicena) y se sirve con una capa de azúcar quemado por encima. Las natillas son más líquidas y suelen llevar canela en polvo o una galleta."),
            ("¿Por qué se cortan las natillas?", "Porque la yema se cuaja si la crema hierve o se calienta demasiado deprisa. Cocínalas a fuego suave, removiendo, y retíralas en cuanto espesen."),
        ],
        "relacionadas": ["cantidad-arroz-con-leche", "flan-casero-cantidades", "escalar-receta", "sustituir-huevos"],
    },
    {
        "slug": "cantidad-torrijas-personas",
        "titulo": "Cantidades para hacer torrijas por personas",
        "titulo_seo": "Cuánto pan, leche y huevos para hacer torrijas caseras",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el pan, la leche, los huevos, el azúcar y la canela para hacer torrijas de leche según las personas y las torrijas por persona.",
        "palabras": ["torrijas cantidades", "torrijas para 6 personas", "cuanta leche para torrijas", "cuantos huevos para torrijas", "torrijas con una barra de pan", "receta torrijas cantidades"],
        "intro": "Pon cuántas personas sois y cuántas torrijas por persona. Las cantidades son para torrijas de leche con rebanadas de unos 2 cm de pan de torrijas o de una barra del día anterior.",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Torrijas por persona", "valor": 2, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon cuántas personas sois.";
if (!(v.t >= 1)) return "Pon cuántas torrijas por persona.";
var k = v.n * v.t, l = 60 * k;
return [["Torrijas en total", k, "int"], ["Pan de torrijas o barra del día anterior (g)", 30 * k, "int"], ["Rebanadas de unos 2 cm", k, "int"],
        ["Leche entera (ml)", l, "int"], ["Azúcar para la leche (g)", 6 * k, "int"], ["Huevos para rebozar", Math.max(1, Math.ceil(k / 4)), "int"],
        ["Azúcar para rebozar (g)", 8 * k, "int"], ["Canela molida para rebozar (cucharaditas)", Math.max(1, Math.round(k / 8)), "int"],
        ["Ramas de canela para la leche", Math.max(1, Math.round(l / 1000)), "int"], ["Pieles de limón o naranja", Math.max(1, Math.round(l / 1000)), "int"],
        ["Aceite de oliva suave para freír (ml)", k > 20 ? 750 : 500, "int"]];
""",
        "explicacion": """
<h2>Las cantidades por torrija</h2>
<p>Cada torrija es una rebanada de unos 2 cm (unos 30 g de pan). Para empaparla hacen falta <strong>unos 60 ml de leche</strong> aromatizada con canela, limón y un poco de azúcar, y un cuarto de huevo batido para rebozarla. Después de freírla se pasa por una mezcla de azúcar y canela.</p>
<p>Una barra de pan de torrijas de unos 400 g da para unas 12-14 torrijas, que necesitan algo más de 3/4 de litro de leche y 3 o 4 huevos. El aceite no depende tanto de las torrijas: con medio litro en una sartén honda se fríen por tandas.</p>
<h2>Ejemplo</h2>
<p>Para 4 personas a 2 torrijas cada una (8 torrijas): <strong>240 g de pan</strong>, 480 ml de leche con 48 g de azúcar, una rama de canela y una piel de limón, 2 huevos y unos 64 g de azúcar con una cucharadita de canela para rebozar.</p>
<h2>Consejos</h2>
<p>Usa pan del día anterior o pan especial de torrijas, que es más denso y no se deshace. Deja la leche templada, no caliente, y empapa las rebanadas sin que se rompan. Fríe a fuego medio (unos 170 °C) para que se doren sin quemarse y escúrrelas sobre papel antes de rebozarlas en azúcar y canela.</p>
""",
        "faq": [
            ("¿Cuánta leche hace falta para las torrijas?", "Unos 60 ml por torrija: para una barra de pan de torrijas (12-14 rebanadas), algo más de 3/4 de litro."),
            ("¿Cuántos huevos se usan para hacer torrijas?", "Un huevo por cada 4 torrijas, más o menos. Para una barra de pan de torrijas, 3 o 4 huevos."),
            ("¿Qué pan es mejor para torrijas?", "El pan especial de torrijas o una barra del día anterior con miga densa. El pan muy aireado se deshace al empaparlo."),
        ],
        "relacionadas": ["cantidad-arroz-con-leche", "cantidad-crema-catalana-natillas", "escalar-receta", "rendimiento-fritura-aceite"],
    },
    {
        "slug": "flan-casero-cantidades",
        "titulo": "Cantidades para un flan de huevo casero",
        "titulo_seo": "Cuántos huevos, leche y azúcar para un flan casero según el molde o las raciones",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los huevos, la leche y el azúcar del flan y del caramelo para un flan de huevo casero según el tamaño del molde o las raciones individuales.",
        "palabras": ["flan casero cantidades", "flan de huevo para 6", "cuantos huevos lleva un flan", "flan 1 litro de leche", "flan molde cantidades", "flanes individuales cantidades"],
        "intro": "Elige si quieres calcularlo por la capacidad del molde (en litros, lo que cabe de agua hasta el borde) o por el número de flanes individuales de unos 125 ml.",
        "campos": [
            {"id": "m", "etiqueta": "Cómo lo calculas", "tipo": "opciones", "valor": "mol",
             "opciones": [("mol", "Por la capacidad del molde"), ("rac", "Por flanes individuales")]},
            {"id": "v", "etiqueta": "Capacidad del molde", "valor": 1.3, "paso": "any", "min": 0, "unidad": "litros",
             "segun": {"m": {"rac": None}}},
            {"id": "n", "etiqueta": "Flanes individuales (flaneras de 125 ml)", "valor": 8, "paso": 1, "min": 1,
             "segun": {"m": {"mol": None}}},
        ],
        "calculo": r"""
var mezcla;
if (v.m === "mol") { if (!(v.v > 0)) return "Pon la capacidad del molde en litros."; mezcla = v.v; }
else { if (!(v.n >= 1)) return "Pon cuántos flanes individuales."; mezcla = v.n * 0.125; }
var l = mezcla / 1.3;
var r = [["Leche entera (ml)", Math.round(l * 1000 / 10) * 10, "int"], ["Huevos (medianos)", Math.max(1, Math.round(6 * l)), "int"],
         ["Azúcar para el flan (g)", Math.round(150 * l), "int"], ["Azúcar para el caramelo (g)", Math.max(50, Math.round(100 * l)), "int"],
         ["Raciones aproximadas", Math.round(mezcla / 0.125), "int"]];
r.push(["Tiempo al baño maría a 160-170 °C", v.m === "mol" ? (mezcla > 1 ? "50-60 minutos" : "35-45 minutos") : "25-30 minutos", "texto"]);
return r;
""",
        "explicacion": """
<h2>La proporción del flan de huevo</h2>
<p>La proporción clásica es <strong>6 huevos y 150 g de azúcar por cada litro de leche</strong>, más unos 100 g de azúcar para el caramelo del fondo. Seis huevos medianos ocupan unos 300 ml, así que un litro de leche da unos 1,3 litros de mezcla:</p>
<code class="formula">Leche = capacidad del molde ÷ 1,3<br>Huevos = 6 por litro de leche · Azúcar = 150 g por litro · Caramelo = 100 g por litro</code>
<p>Para un flan más denso y cremoso puedes cambiar 2 de los huevos por 3 o 4 yemas, o sustituir una parte de la leche por nata.</p>
<h2>Ejemplo</h2>
<p>Para un molde de 1,3 litros: <strong>1 litro de leche, 6 huevos</strong>, 150 g de azúcar y 100 g de azúcar para el caramelo. Salen unas 10 raciones y se cuaja al baño maría en unos 50-60 minutos.</p>
<h2>Consejos</h2>
<p>Bate los huevos sin hacer espuma, porque las burbujas dejan agujeros en el flan. Cuécelo al baño maría con el agua caliente pero sin que llegue a hervir, a 160-170 °C. Está hecho cuando, al pinchar el centro con un palillo, sale limpio. Déjalo enfriar en la nevera al menos 4 horas antes de desmoldarlo.</p>
""",
        "faq": [
            ("¿Cuántos huevos lleva un flan de un litro de leche?", "Unos 6 huevos medianos y 150 g de azúcar, más unos 100 g de azúcar para el caramelo."),
            ("¿Cuánto tarda en hacerse un flan al baño maría?", "Un flan grande de 1 a 1,5 litros, unos 50-60 minutos a 160-170 °C. Los flanes individuales, unos 25-30 minutos."),
            ("¿Por qué el flan sale con agujeros?", "Por batir demasiado los huevos o porque el agua del baño maría ha hervido. Bate lo justo y mantén el horno a temperatura moderada."),
        ],
        "relacionadas": ["cantidad-crema-catalana-natillas", "bizcocho-molde-cantidades", "escalar-receta", "sustituir-huevos"],
    },
    {
        "slug": "cantidad-fabada-asturiana-personas",
        "titulo": "Cantidades para una fabada asturiana por personas",
        "titulo_seo": "Cuántas fabes y compango por persona para una fabada asturiana",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula las fabes, el chorizo, la morcilla, el lacón, la panceta y el agua para una fabada asturiana según las personas y el apetito.",
        "palabras": ["fabada asturiana para 4", "cuantas fabes por persona", "fabada cantidades", "compango fabada cantidades", "fabada para 6 personas", "cuanto chorizo para fabada"],
        "intro": "Pon cuántas personas sois y elige si la fabada es plato único con buen apetito o va como primer plato. Las cantidades son de fabes secas, antes de ponerlas a remojo.",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "c", "etiqueta": "Tipo de comida", "tipo": "opciones", "valor": "uni",
             "opciones": [("uni", "Plato único"), ("pri", "Primer plato, con un segundo")]},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon cuántas personas sois.";
var f = v.c === "pri" ? 0.75 : 1, n = v.n * f, fa = 110 * n;
return [["Fabes secas (g)", Math.round(fa / 10) * 10, "int"], ["Chorizos asturianos", Math.max(1, Math.round(n / 2)), "int"], ["Morcillas asturianas", Math.max(1, Math.round(n / 2)), "int"],
        ["Lacón o paletilla curada (g)", Math.round(50 * n / 10) * 10, "int"], ["Panceta o tocino (g)", Math.round(50 * n / 10) * 10, "int"],
        ["Agua fría para empezar (litros)", Math.round(fa * 5 / 100) / 10, "num"], ["Azafrán", "una pizca (unas hebras)", "texto"],
        ["Fabes por persona", Math.round(110 * f) + " g en seco", "texto"]];
""",
        "explicacion": """
<h2>Las cantidades por persona</h2>
<p>Como plato único se calculan <strong>unos 110 g de fabes secas por persona</strong>, que al hidratarse y cocerse pesan más del doble. El compango (la parte de cerdo) se reparte así por persona: medio chorizo y media morcilla asturianos, unos 50 g de lacón o paletilla curada y otros 50 g de panceta o tocino. Si la fabada va como primer plato, un 25 % menos de todo.</p>
<p>El agua tiene que cubrir las fabes unos dos dedos al empezar: aproximadamente medio litro por cada 100 g de fabes secas. Durante la cocción se «asustan» con un chorrito de agua fría varias veces, en lugar de añadir mucha de golpe.</p>
<h2>Ejemplo</h2>
<p>Para 4 personas como plato único: <strong>440 g de fabes</strong>, 2 chorizos, 2 morcillas, 200 g de lacón, 200 g de panceta y unos 2,2 litros de agua fría, con unas hebras de azafrán.</p>
<h2>Consejos</h2>
<p>Pon las fabes a remojo la noche anterior (unas 12 horas) y desala el lacón si es muy salado. Cuece todo junto a fuego muy suave, sin remover con cuchara (mueve la cazuela por las asas) para que las fabes no se rompan. Suele tardar de 2 horas y media a 3 horas, según la fabe. Como todas las legumbres con compango, está mejor reposada.</p>
""",
        "faq": [
            ("¿Cuántas fabes por persona para una fabada?", "Unos 100-120 g de fabes secas por persona como plato único, y unos 80 g si va de primer plato."),
            ("¿Qué lleva el compango de la fabada?", "Chorizo asturiano, morcilla asturiana, lacón o paletilla curada y panceta o tocino. Todo ahumado, que es lo que da el sabor característico."),
            ("¿Cuánto tiempo hay que cocer la fabada?", "Entre 2 horas y media y 3 horas a fuego muy suave, después de tener las fabes a remojo unas 12 horas."),
        ],
        "relacionadas": ["cantidad-cocido-madrileno-personas", "coccion-legumbres", "cantidad-legumbres-por-persona", "cantidad-potaje-vigilia-personas"],
    },
    {
        "slug": "cafetera-italiana-cafe-agua",
        "titulo": "Café y agua para una cafetera italiana",
        "titulo_seo": "Cuánto café y cuánta agua lleva una cafetera italiana (moka) de 1, 3, 6, 9 o 12 tazas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los gramos de café molido y los mililitros de agua para cada tamaño de cafetera italiana o moka, y cuánto café sale.",
        "palabras": ["cafetera italiana cuanto cafe", "cuanta agua lleva una cafetera italiana", "moka gramos de cafe", "cafetera italiana 6 tazas cafe", "cafetera italiana 3 tazas agua", "proporcion cafe moka"],
        "intro": "Elige el tamaño de tu cafetera (el número de tazas que pone el fabricante) y cómo te gusta el café. Las cantidades son orientativas: cada marca y modelo cambia un poco.",
        "campos": [
            {"id": "t", "etiqueta": "Tamaño de la cafetera", "tipo": "opciones", "valor": "3", "opciones": [("1", "1 taza"), ("2", "2 tazas"), ("3", "3 tazas"), ("4", "4 tazas"), ("6", "6 tazas"), ("9", "9 tazas"), ("12", "12 tazas")]},
            {"id": "f", "etiqueta": "Cómo te gusta", "tipo": "opciones", "valor": "n", "opciones": [("n", "Normal: el embudo lleno y enrasado"), ("s", "Más suave: el embudo sin llenar del todo")]},
            {"id": "k", "etiqueta": "Veces que la vas a preparar", "valor": 1, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var T = { "1": [60, 7], "2": [100, 11], "3": [150, 16], "4": [200, 21], "6": [300, 30], "9": [450, 45], "12": [600, 60] }[v.t] || [150, 16];
var k = Math.round(+v.k);
if (!(k >= 1)) return "Pon cuántas veces vas a preparar la cafetera.";
var c = v.f === "s" ? T[1] * 0.85 : T[1];
return [["Agua por cafetera (ml), hasta la válvula", T[0], "int"], ["Café molido por cafetera (g)", Math.round(c), "int"], ["En cucharadas soperas rasas", "unas " + Math.round(c / 6 * 2) / 2 + " cucharadas", "texto"],
        ["Café que sale por cafetera (ml)", Math.round(T[0] * 0.8 / 5) * 5, "int"], ["Proporción café : agua", "1 : " + (T[0] / c).toLocaleString("es-ES", { maximumFractionDigits: 1 }), "texto"],
        ["Café molido en total (g)", Math.round(c * k), "int"], ["Agua en total (ml)", T[0] * k, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una cafetera italiana no se mide el café con báscula: el agua se pone hasta justo por debajo de la válvula de seguridad y el café llena el embudo. Aun así, conviene saber cuánto es. Para cada tamaño usamos las capacidades habituales de las mokas de aluminio:</p>
<code class="formula">1 taza: 60 ml y 7 g · 3 tazas: 150 ml y 16 g · 6 tazas: 300 ml y 30 g<br>9 tazas: 450 ml y 45 g · 12 tazas: 600 ml y 60 g</code>
<p>Es una proporción de 1 gramo de café por cada 9 o 10 ml de agua. Una cucharada sopera rasa de café molido pesa unos 6 g. En la cafetera se queda algo de agua, así que sale aproximadamente un 80 % del agua que pones.</p>
<h2>Ejemplo</h2>
<p>Una cafetera de 3 tazas lleva unos <strong>150 ml de agua y 16 g de café</strong> (unas dos cucharadas y media) y da unos 120 ml de café: tres tacitas de espresso.</p>
<h2>Consejos</h2>
<p>Usa un molido medio-fino, más grueso que el de espresso. No aprietes el café en el embudo: basta con enrasarlo, porque si lo prensas el agua pasa con dificultad. Si lo quieres más suave, pon algo menos de café, pero no cambies el agua: el nivel tiene que quedar bajo la válvula. Retira la cafetera del fuego en cuanto empiece a borbotear para que no se queme.</p>
""",
        "faq": [
            ("¿Cuánto café lleva una cafetera italiana de 6 tazas?", "Unos 30 g de café molido, el embudo lleno y enrasado, con unos 300 ml de agua."),
            ("¿Hasta dónde se pone el agua?", "Hasta justo por debajo de la válvula de seguridad del depósito inferior, nunca por encima."),
            ("¿Se aprieta el café en la moka?", "No. Se llena el embudo y se enrasa con el dedo o una cuchara, sin prensarlo."),
        ],
        "relacionadas": ["proporcion-cafe-agua", "cafe-gramos-por-taza", "cafe-cold-brew", "cafeina-diaria"],
    },
    {
        "slug": "cantidad-vino-por-persona",
        "titulo": "Cuánto vino, cerveza y refrescos comprar para una comida o fiesta",
        "titulo_seo": "Cuántas botellas de vino, cervezas y refrescos por persona para una comida, boda o fiesta",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula las botellas de vino, las cervezas, los refrescos y el agua para una comida o fiesta según los invitados, las horas y el tipo de celebración.",
        "palabras": ["cuanto vino por persona", "botellas de vino para una boda", "cuantas cervezas por persona fiesta", "bebida para una fiesta calcular", "vino para 20 personas", "cuantos refrescos comprar"],
        "intro": "Pon cuántos adultos beberán alcohol, cuántos no (niños y quien no bebe), cuántas horas dura y qué tipo de celebración es. Te sale una compra con margen, redondeada hacia arriba.",
        "campos": [
            {"id": "a", "etiqueta": "Adultos que beberán alcohol", "valor": 10, "paso": 1, "min": 0},
            {"id": "s", "etiqueta": "Personas que no beben alcohol (niños incluidos)", "valor": 4, "paso": 1, "min": 0},
            {"id": "h", "etiqueta": "Duración en horas", "valor": 3, "paso": "any", "min": 1},
            {"id": "c", "etiqueta": "Tipo de celebración", "tipo": "opciones", "valor": "com", "opciones": [("com", "Comida o cena sentados (sobre todo vino)"), ("fie", "Fiesta o cumpleaños (mitad vino, mitad cerveza)"), ("bbq", "Barbacoa o fiesta de verano (sobre todo cerveza)")]},
        ],
        "calculo": r"""
var a = Math.round(+v.a) || 0, s = Math.round(+v.s) || 0, h = +v.h;
if (a < 0 || s < 0 || a + s < 1) return "Pon cuántas personas vienen.";
if (!(h >= 1)) return "La celebración tiene que durar al menos una hora.";
var copas = a * (2 + (h - 1)), pv = { com: 0.8, fie: 0.5, bbq: 0.3 }[v.c] || 0.8;
var vino = Math.ceil(copas * pv / 5), cerv = Math.ceil(copas * (1 - pv)), ref = Math.ceil(s * (1 + h) * 0.25 / 2);
return [["Botellas de vino (75 cl)", vino, "int"], ["Cervezas (botellines o latas de 33 cl)", cerv, "int"], ["Refrescos y zumos (botellas de 2 litros)", ref, "int"],
        ["Agua (litros, para todos)", Math.ceil((a + s) * h * 0.25), "int"], ["Bebidas con alcohol por adulto que bebe", 2 + (h - 1), "num"], ["Hielo (kg), si hace calor", Math.ceil((a + s) * 0.5), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Usamos la regla que siguen muchos organizadores de eventos: cada adulto que bebe toma unas <strong>2 bebidas la primera hora y 1 por cada hora más</strong>. Una bebida es una copa de vino de 150 ml (una botella da 5 copas) o una cerveza de 33 cl.</p>
<code class="formula">bebidas = adultos que beben × (2 + horas − 1)<br>botellas de vino = bebidas × % de vino ÷ 5</code>
<p>El reparto depende del tipo de celebración: en una comida sentados, un 80 % vino y un 20 % cerveza; en una fiesta, mitad y mitad; en una barbacoa, un 30 % vino y un 70 % cerveza. Para quien no bebe alcohol contamos también dos vasos de 250 ml la primera hora y uno por cada hora más, y para todos, un vaso de agua por hora.</p>
<h2>Ejemplo</h2>
<p>Una comida de 3 horas con 10 adultos que beben y 4 que no: 10 × 4 = 40 bebidas, de las que 32 son copas de vino (<strong>7 botellas</strong>) y 8 son cervezas. Para los 4 que no beben, 2 botellas de refresco de 2 litros (4 litros), y unos 11 litros de agua para todos.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación media con un poco de margen: hay grupos que beben bastante menos. Compra en un sitio que acepte devoluciones de botellas cerradas o elige bebidas que se conserven. Ofrece siempre agua y bebidas sin alcohol, y facilita que nadie conduzca después de beber.</p>
""",
        "faq": [
            ("¿Cuánto vino se calcula por persona en una boda?", "Media botella por adulto que bebe es una referencia habitual para una comida de 3 a 4 horas en la que el vino es la bebida principal."),
            ("¿Cuántas copas salen de una botella de vino?", "Unas 5 copas de 150 ml de una botella de 75 cl, o 6 si las sirves más pequeñas."),
            ("¿Cuántas cervezas por persona para una fiesta?", "Si es la bebida principal, unas 2 la primera hora y 1 por cada hora más por cada adulto que bebe."),
        ],
        "relacionadas": ["cantidad-sangria-jarra", "cantidad-hielo-fiesta", "canapes-por-persona", "cantidad-tapas-por-persona"],
    },
    {
        "slug": "cantidad-pan-por-persona",
        "titulo": "Cuánto pan comprar por persona",
        "titulo_seo": "Cuánto pan por persona para una comida, una barbacoa o una fiesta: barras y gramos",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántas barras de pan y panecillos comprar para una comida, una barbacoa con bocadillos o un aperitivo según los adultos y los niños.",
        "palabras": ["cuanto pan por persona", "cuantas barras de pan para 20 personas", "pan para una comida familiar", "pan por persona gramos", "cuanto pan comprar para una fiesta", "pan barbacoa cuantas barras"],
        "intro": "Pon cuántos adultos y niños sois y elige el tipo de comida. Una barra normal pesa unos 250 g; si tu panadería las hace de otro peso, cámbialo.",
        "campos": [
            {"id": "a", "etiqueta": "Adultos", "valor": 10, "paso": 1, "min": 0},
            {"id": "n", "etiqueta": "Niños", "valor": 2, "paso": 1, "min": 0},
            {"id": "c", "etiqueta": "Tipo de comida", "tipo": "opciones", "valor": "com", "opciones": [("com", "Comida o cena normal"), ("sal", "Con platos de salsa o cuchara (para mojar)"), ("bbq", "Barbacoa o comida de bocadillos"), ("ape", "Aperitivo o picoteo, con otros platos")]},
            {"id": "b", "etiqueta": "Peso de la barra", "valor": 250, "paso": "any", "min": 1, "unidad": "g"},
        ],
        "calculo": r"""
var a = Math.round(+v.a) || 0, n = Math.round(+v.n) || 0, b = +v.b || 250;
if (a < 0 || n < 0 || a + n < 1) return "Pon cuántas personas sois.";
var g = { com: 80, sal: 110, bbq: 180, ape: 50 }[v.c] || 80, tot = (a + n * 0.5) * g;
return [["Barras de pan", Math.ceil(tot / b - 1e-9), "int"], ["Pan en total (g)", Math.round(tot / 10) * 10, "int"], ["O en panecillos de 60 g", Math.ceil(tot / 60 - 1e-9), "int"], ["Pan por adulto (g)", g, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Usamos estas cantidades de pan por adulto, que son las habituales en las comidas en España:</p>
<code class="formula">comida normal: 80 g · con salsas o de cuchara: 110 g<br>barbacoa o bocadillos: 180 g · aperitivo o picoteo: 50 g</code>
<p>Los niños cuentan como media ración. El total se divide entre el peso de la barra y se redondea hacia arriba.</p>
<h2>Ejemplo</h2>
<p>Una comida normal para 10 adultos y 2 niños: (10 + 1) × 80 g = 880 g de pan, que son <strong>4 barras de 250 g</strong> o unos 15 panecillos.</p>
<h2>Consejos</h2>
<p>El pan que sobra se puede congelar el mismo día, bien cerrado, y se regenera unos minutos en el horno. Si hay platos con salsa, como unas albóndigas o una caldereta, se consume más pan. En una barbacoa con chorizos, panceta o hamburguesas, cuenta un bocadillo o un panecillo por pieza de carne.</p>
""",
        "faq": [
            ("¿Cuánto pan se calcula por persona en una comida?", "Unos 80 g por adulto, algo menos de un tercio de barra. Si hay salsas para mojar, unos 100-120 g."),
            ("¿Cuántas barras de pan para 20 personas?", "Para una comida normal de 20 adultos, unas 7 barras de 250 g."),
            ("¿Cuánto pesa una barra de pan?", "La barra normal o «de cuarto» pesa unos 250 g, y las baguettes, entre 200 y 300 g según la panadería."),
        ],
        "relacionadas": ["cantidad-carne-barbacoa-personas", "cantidad-tapas-por-persona", "canapes-por-persona", "tabla-quesos-embutidos-personas"],
    },
    {
        "slug": "tabla-quesos-embutidos-personas",
        "titulo": "Cuánto queso y embutido por persona para una tabla",
        "titulo_seo": "Gramos de queso y embutido por persona para una tabla, un aperitivo o una cena de picoteo",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los gramos de queso, jamón y embutido para una tabla según las personas y si es un aperitivo o la cena, y cuántas variedades poner.",
        "palabras": ["cuanto queso por persona", "tabla de quesos para 10 personas", "embutido por persona gramos", "cuanto jamon por persona aperitivo", "tabla de embutidos cantidades", "cena de picoteo cantidades"],
        "intro": "Pon cuántas personas sois, elige si la tabla es un aperitivo antes de comer o la cena principal, y cómo quieres repartir entre queso y embutido.",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 8, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Para qué es la tabla", "tipo": "opciones", "valor": "ape", "opciones": [("ape", "Aperitivo antes de una comida"), ("pic", "Picoteo con otros platos"), ("cen", "Cena principal (casi solo la tabla)")]},
            {"id": "r", "etiqueta": "Reparto", "tipo": "opciones", "valor": "50", "opciones": [("50", "Mitad queso, mitad embutido"), ("70", "Más queso (70 % queso)"), ("30", "Más embutido (70 % embutido)"), ("100", "Solo queso"), ("0", "Solo embutido")]},
        ],
        "calculo": r"""
var n = Math.round(+v.n);
if (!(n >= 1)) return "Pon cuántas personas sois.";
var g = { ape: 70, pic: 110, cen: 180 }[v.t] || 70, q = (+v.r) / 100, tot = g * n;
var red = function (x) { return Math.round(x / 10) * 10; };
var nv = n <= 4 ? 3 : (n <= 10 ? 4 : 5);
var r = [["Queso (g)", red(tot * q), "int"], ["Jamón y embutido (g)", red(tot * (1 - q)), "int"], ["Total por persona (g)", g, "int"], ["Pan, picos o regañás (g)", red(n * (v.t === "cen" ? 60 : 30)), "int"], ["Variedades recomendadas", "unas " + nv + (q >= 1 ? " de queso" : (q <= 0 ? " de embutido" : " de cada")), "texto"]];
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Calculamos el total de queso y embutido por persona según para qué sea la tabla, y lo repartimos con el porcentaje que elijas:</p>
<code class="formula">aperitivo: 70 g por persona · picoteo con otros platos: 110 g · cena principal: 180 g</code>
<p>Para acompañar contamos unos 30 g de pan, picos o regañás por persona (60 g si la tabla es la cena), y de 3 a 5 variedades de cada cosa según el número de personas: más variedades con poca cantidad de cada una se secan en la tabla.</p>
<h2>Ejemplo</h2>
<p>Un aperitivo para 8 personas, mitad y mitad: 8 × 70 = 560 g, es decir, <strong>280 g de queso y 280 g de embutido</strong>, con unos 240 g de picos o pan. Por ejemplo, un queso curado, uno semicurado, uno de cabra y uno azul, y jamón, lomo, chorizo y salchichón.</p>
<h2>Consejos</h2>
<p>Saca los quesos de la nevera media hora antes para que tengan todo su sabor, y corta el jamón y el embutido justo antes de servir para que no se seque. Si hay más platos o es una comida larga, quédate en el lado bajo. Acompaña con frutos secos, uvas, membrillo o mermelada, que dan variedad sin aumentar mucho la cantidad.</p>
""",
        "faq": [
            ("¿Cuánto queso por persona para un aperitivo?", "Unos 30-40 g de queso si se combina con embutido, y 60-70 g si solo hay queso."),
            ("¿Cuánto jamón por persona?", "Como aperitivo, unos 30-50 g de jamón loncheado por persona; como plato principal de una cena de picoteo, unos 80-100 g."),
            ("¿Cuántos quesos poner en una tabla?", "Entre 3 y 5 variedades, de distinto tipo y curación: un fresco o cremoso, uno semicurado, uno curado y uno azul o de cabra."),
        ],
        "relacionadas": ["canapes-por-persona", "cantidad-tapas-por-persona", "cantidad-vino-por-persona", "cantidad-pan-por-persona"],
    },
{
        "slug": "cantidad-castanas-asar-personas",
        "titulo": "Cuántas castañas asar por persona",
        "titulo_seo": "Kilos de castañas para asar en una castañada o un magosto según las personas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos kilos de castañas comprar para asar en una castañada o un magosto según las personas, si hay más comida y las que salen malas.",
        "palabras": ["cuantas castañas por persona", "kilos de castañas para asar", "castañas magosto cantidad", "castañada cuantas castañas", "castañas asadas por persona", "cuantas castañas hay en un kilo"],
        "intro": "Pon cuántas personas sois, si las castañas son el plato principal o un picoteo y el tamaño de las castañas. Siempre sale alguna vana o agusanada, así que se añade un margen.",
        "campos": [
            {"id": "n", "etiqueta": "Personas", "valor": 10, "paso": 1, "min": 1},
            {"id": "r", "etiqueta": "Cómo se comen", "tipo": "opciones", "valor": "250", "opciones": [("150", "De picoteo, con más comida (150 g por persona)"), ("250", "Como merienda principal (250 g)"), ("350", "Magosto o castañada sin más comida (350 g)")]},
            {"id": "t", "etiqueta": "Tamaño de las castañas", "tipo": "opciones", "valor": "80", "opciones": [("60", "Grandes (unas 60 por kilo)"), ("80", "Medianas (unas 80 por kilo)"), ("110", "Pequeñas (unas 110 por kilo)")]},
            {"id": "m", "etiqueta": "Margen por castañas malas", "valor": 10, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "p", "etiqueta": "Precio por kilo (opcional)", "valor": 4, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
var n = Math.round(+v.n), r = +v.r, t = +v.t, m = +v.m || 0, p = +v.p || 0;
if (!(n >= 1)) return "Pon cuántas personas sois.";
var kg = n * r / 1000 * (1 + m / 100);
var res = [["Castañas que comprar", kg, "num"], ["Castañas aproximadas", Math.round(kg * t), "int"], ["Castañas por persona", Math.round(r / 1000 * t), "int"], ["Gramos por persona (sin margen)", r, "int"]];
if (p > 0) res.push(["Coste aproximado", kg * p, "eur"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica el número de personas por la ración, que cambia según si las castañas son lo único que se come o acompañan a otra comida, y se añade un margen por las que salen vanas, agusanadas o se queman al asarlas:</p>
<code class="formula">kilos = personas × ración ÷ 1.000 × (1 + margen)<br>castañas = kilos × castañas por kilo</code>
<p>Los kilos son de castaña cruda con cáscara, que es como se compran. Al asarlas pierden algo de agua y la cáscara supone alrededor de una quinta parte del peso.</p>
<h2>Ejemplo</h2>
<p>Para 10 personas que meriendan castañas asadas, a 250 g por persona y con un 10 % de margen, hacen falta <strong>2,75 kg</strong>. Si son medianas, unas 80 por kilo, son unas 220 castañas, unas 20 por persona.</p>
<h2>Consejos para asarlas</h2>
<p>Haz un corte en la cáscara de cada castaña para que no revienten. Ponlas en remojo media hora antes si están algo secas. En la sartén agujereada, a fuego medio, tardan unos 15 a 20 minutos removiéndolas a menudo; en el horno, unos 20 a 30 minutos a 200 °C. Envuélvelas en un paño unos minutos al sacarlas: se pelan mucho mejor.</p>
""",
        "faq": [
            ("¿Cuántas castañas se comen por persona?", "Como merienda, entre 15 y 25 castañas medianas, unos 250 gramos. Si hay más comida, con 10 o 12 basta."),
            ("¿Cuántas castañas hay en un kilo?", "Depende del calibre: unas 60 si son grandes, unas 80 si son medianas y más de 100 si son pequeñas."),
            ("¿Cómo sé si una castaña está mala?", "Si flota al ponerla en agua, está vana o tiene gusano. También descarta las que tienen agujeros o la cáscara blanda."),
        ],
        "relacionadas": ["cantidad-comida-fiesta", "produccion-castano-castanas", "cantidad-chocolate-churros-personas", "cantidad-vino-por-persona"],
    },
{
        "slug": "cantidad-albondigas-personas",
        "titulo": "Cuántas albóndigas hacer por persona",
        "titulo_seo": "Albóndigas por persona: cuánta carne picada comprar y cuántas albóndigas salen",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta carne picada comprar para hacer albóndigas según las personas, si son plato principal o tapa, y cuántas salen con el huevo, el pan y la salsa.",
        "palabras": ["albondigas por persona", "cuanta carne para albondigas", "cantidad albondigas personas", "carne picada por persona albondigas", "albondigas en salsa cantidades", "cuantas albondigas salen de un kilo"],
        "intro": "Pon cuántos adultos y niños vais a comer, si las albóndigas son el plato principal o una tapa y de qué tamaño las vas a hacer.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 4, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 0, "paso": 1, "min": 0},
            {"id": "pl", "etiqueta": "Cómo se sirven", "tipo": "opciones", "valor": "pri", "opciones": [("pri", "Plato principal"), ("tapa", "Tapa o entrante")]},
            {"id": "t", "etiqueta": "Peso de cada albóndiga cruda", "valor": 30, "paso": "any", "min": 5, "unidad": "g", "ayuda": "30 g es una albóndiga del tamaño de una nuez grande."},
        ],
        "calculo": r"""
var ad = Math.max(0, +v.ad || 0), ni = Math.max(0, +v.ni || 0), t = +v.t;
if (!(ad + ni > 0)) return "Pon cuántas personas vais a comer.";
if (!(t > 0)) return "Pon el peso de cada albóndiga.";
var pp = v.pl === "pri" ? 150 : 60, carne = (ad + ni * 0.6) * pp, r = carne / 500;
var masa = carne + r * (55 + 40 + 50), n = Math.round(masa / t);
return [["Carne picada (g)", Math.ceil(carne / 50) * 50, "int"], ["Albóndigas que salen", n, "int"], ["Albóndigas por adulto", n / (ad + ni * 0.6), "num"],
        ["Huevos", Math.max(1, Math.round(r)), "int"], ["Pan del día anterior o miga (g)", r * 40, "int"], ["Leche para remojar el pan (ml)", r * 50, "int"],
        ["Dientes de ajo", Math.max(1, Math.round(r)), "int"], ["Para la salsa: cebollas medianas", Math.max(1, Math.round(r)), "int"],
        ["Para la salsa: zanahorias", Math.max(1, Math.round(r)), "int"], ["Para la salsa: vino blanco (ml)", r * 100, "int"], ["Para la salsa: caldo (ml)", r * 300, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuentan unos 150 g de carne picada por adulto si las albóndigas son el plato principal y unos 60 g si son una tapa. Un niño come más o menos el 60 % de un adulto. La receta se escala a partir de una base casera para 500 g de carne:</p>
<code class="formula">carne = (adultos + 0,6 × niños) × 150 g (o 60 g en tapa)<br>por cada 500 g de carne: 1 huevo, 40 g de pan, 50 ml de leche, 1 ajo y perejil<br>salsa: 1 cebolla, 1 zanahoria, 100 ml de vino blanco y 300 ml de caldo</code>
<p>El número de albóndigas sale de dividir el peso de toda la masa (carne, huevo, pan y leche) entre el peso de cada una.</p>
<h2>Ejemplo</h2>
<p>Para 4 adultos como plato principal hacen falta 600 g de carne, 1 huevo, 48 g de pan y 60 ml de leche. La masa pesa unos 775 g y salen <strong>unas 26 albóndigas</strong> de 30 g: 6 o 7 por persona.</p>
<h2>Cómo interpretarlo</h2>
<p>Si acompañas con patatas fritas, arroz o pan para mojar, basta con la cantidad calculada; si van solas, añade un 20 %. La mezcla más habitual es mitad ternera y mitad cerdo, que queda más jugosa que solo ternera. Las albóndigas aguantan bien en la nevera 2 o 3 días y se pueden congelar ya hechas en su salsa.</p>
""",
        "faq": [
            ("¿Cuántas albóndigas salen de un kilo de carne?", "Con huevo, pan y leche, unas 43 albóndigas de 30 g, o unas 32 de 40 g."),
            ("¿Cuántas albóndigas por persona?", "Como plato principal, de 6 a 8 medianas por adulto. Como tapa, 2 o 3."),
            ("¿Qué carne es mejor para albóndigas?", "Una mezcla de ternera y cerdo, más o menos a partes iguales. El cerdo aporta grasa y las hace más tiernas."),
        ],
        "relacionadas": ["cantidad-croquetas-bechamel", "cantidad-comida-fiesta", "cantidad-carne-barbacoa-personas"],
    },
    {
        "slug": "cantidad-hamburguesas-personas",
        "titulo": "Cuántas hamburguesas hacer para una comida o barbacoa",
        "titulo_seo": "Hamburguesas por persona: carne, panes y queso para una barbacoa o una fiesta",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántas hamburguesas, cuánta carne picada, panes, queso, tomate, lechuga y cebolla comprar para una barbacoa o una comida según las personas.",
        "palabras": ["hamburguesas por persona", "cuanta carne para hamburguesas", "hamburguesas barbacoa cantidad", "cuantos panes de hamburguesa comprar", "carne picada hamburguesas kilos", "fiesta hamburguesas cantidades"],
        "intro": "Pon cuántos adultos y niños vienen, cuántas hamburguesas calculas por persona y el peso de cada una en crudo.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 8, "paso": 1, "min": 0},
            {"id": "ni", "etiqueta": "Niños", "valor": 4, "paso": 1, "min": 0},
            {"id": "ha", "etiqueta": "Hamburguesas por adulto", "valor": 1.5, "paso": "any", "min": 0, "ayuda": "1 si hay más comida; 2 si son lo único."},
            {"id": "hn", "etiqueta": "Hamburguesas por niño", "valor": 1, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Peso de cada hamburguesa en crudo", "valor": 150, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
var ad = Math.max(0, +v.ad || 0), ni = Math.max(0, +v.ni || 0), p = +v.p;
if (!(ad + ni > 0)) return "Pon cuántas personas vienen.";
if (!(p > 0)) return "Pon el peso de cada hamburguesa.";
var n = Math.ceil(ad * (+v.ha || 0) + ni * (+v.hn || 0));
if (!(n > 0)) return "Pon cuántas hamburguesas calculas por persona.";
return [["Hamburguesas", n, "int"], ["Carne picada (kg)", n * p / 1000, "num"], ["Peso de cada una ya hecha (g, aprox.)", p * 0.75, "int"],
        ["Panes de hamburguesa", n, "int"], ["Paquetes de 4 panes", Math.ceil(n / 4), "int"], ["Lonchas de queso", n, "int"],
        ["Tomates (unas 6 rodajas cada uno)", Math.ceil(n / 6), "int"], ["Cebollas", Math.ceil(n / 8), "int"], ["Lechugas", Math.ceil(n / 10), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica el número de personas por las hamburguesas que calculas para cada una, y eso por el peso en crudo. Los acompañamientos se cuentan por hamburguesa: un pan y una loncha de queso cada una, un tomate da unas 6 rodajas, una cebolla da para unas 8 y una lechuga para unas 10.</p>
<code class="formula">hamburguesas = adultos × por adulto + niños × por niño (redondeando hacia arriba)<br>carne = hamburguesas × peso en crudo</code>
<h2>Ejemplo</h2>
<p>Para 8 adultos a hamburguesa y media y 4 niños a una, hacen falta 12 + 4 = <strong>16 hamburguesas</strong> de 150 g: 2,4 kg de carne picada, 16 panes (4 paquetes de 4), 16 lonchas de queso, 3 tomates, 2 cebollas y 2 lechugas.</p>
<h2>Cómo interpretarlo</h2>
<p>La carne pierde alrededor de una cuarta parte de su peso al hacerse, así que una de 150 g en crudo queda en unos 110 g. Para niños pequeños se pueden hacer de 80 a 100 g. Una buena carne para hamburguesas lleva un 15 a 20 % de grasa: la muy magra queda seca. Hazlas un poco más anchas que el pan, porque encogen al cocinarse.</p>
""",
        "faq": [
            ("¿Cuántos gramos de carne por hamburguesa?", "Entre 120 y 180 g en crudo para un adulto; 150 g es el tamaño más habitual. Para niños, de 80 a 100 g."),
            ("¿Cuántas hamburguesas salen de un kilo de carne?", "Unas 6 de 150 g, o 8 de 125 g."),
            ("¿Cuántas hamburguesas por persona en una barbacoa?", "Si también hay salchichas u otra carne, una por adulto. Si son lo principal, entre 1,5 y 2."),
        ],
        "relacionadas": ["cantidad-carne-barbacoa-personas", "masa-pan-hamburguesa", "cantidad-comida-fiesta", "cantidad-albondigas-personas"],
    },
    {
        "slug": "cantidad-empanada-gallega-personas",
        "titulo": "Empanada gallega: tamaño y cantidades según las personas",
        "titulo_seo": "Empanada gallega para X personas: tamaño de la bandeja, masa y relleno",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el tamaño de la bandeja, la harina, la levadura y el relleno de atún, cebolla y pimiento de una empanada gallega según las personas.",
        "palabras": ["empanada gallega para 10 personas", "cantidades empanada gallega", "masa empanada gallega cantidad", "empanada de atun cantidades", "tamaño bandeja empanada", "empanada gallega personas"],
        "intro": "Pon cuántas personas sois y si la empanada va de plato principal o de entrante o merienda. Te dice el tamaño de la bandeja y las cantidades de masa y de relleno de atún.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 8, "paso": 1, "min": 1},
            {"id": "uso", "etiqueta": "Cómo se va a comer", "tipo": "opciones", "valor": "ent", "opciones": [("pri", "Plato principal"), ("ent", "Entrante, merienda o picoteo")]},
        ],
        "calculo": r"""
var p = Math.round(+v.p);
if (!(p >= 1)) return "Pon cuántas personas sois.";
var f = p / (v.uso === "pri" ? 6 : 10), area = 1200 * f;
var lado = Math.sqrt(area / 12);
return [["Superficie de la bandeja (cm²)", area, "int"], ["Bandeja rectangular aproximada", Math.round(lado * 3) + " × " + Math.round(lado * 4) + " cm", "texto"],
        ["O bien un molde redondo de (cm de diámetro)", Math.sqrt(area * 4 / Math.PI), "int"],
        ["Harina de trigo (g)", 500 * f, "int"], ["Levadura fresca de panadería (g)", 15 * f, "int"], ["Agua tibia (ml)", 200 * f, "int"],
        ["Aceite del sofrito para la masa (ml)", 50 * f, "int"], ["Huevos (1 para la masa, 1 para pintar)", Math.max(1, Math.round(2 * f)), "int"],
        ["Cebollas (g)", 600 * f, "int"], ["Pimiento rojo y verde (g en total)", 300 * f, "int"],
        ["Atún en aceite escurrido (g)", 250 * f, "int"], ["Huevos cocidos para el relleno", Math.max(1, Math.round(2 * f)), "int"],
        ["Tomate frito (g)", 150 * f, "int"], ["Aceite de oliva para el sofrito (ml)", 150 * f, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de una empanada casera en una bandeja de horno de 30 × 40 cm (1.200 cm²), que da para unas 6 personas como plato principal o unas 10 como entrante. Las cantidades se multiplican según las personas:</p>
<code class="formula">factor = personas ÷ 6 (plato principal) o ÷ 10 (entrante)<br>masa base: 500 g de harina, 15 g de levadura fresca, 200 ml de agua, 50 ml del aceite del sofrito, 1 huevo y sal<br>relleno base: 600 g de cebolla, 300 g de pimiento, 250 g de atún, 2 huevos cocidos y 150 g de tomate frito</code>
<p>La bandeja propuesta mantiene la proporción 3:4 de las bandejas de horno; si usas un molde redondo, se da el diámetro con la misma superficie.</p>
<h2>Ejemplo</h2>
<p>Para 8 personas como entrante, el factor es 0,8: una bandeja de unos 960 cm² (27 × 36 cm), 400 g de harina, 12 g de levadura, 160 ml de agua, 480 g de cebolla, 240 g de pimiento y <strong>200 g de atún</strong> escurrido, unas 3 latas medianas.</p>
<h2>Cómo interpretarlo</h2>
<p>El sofrito tiene que ir muy pochado y bien escurrido: el aceite que suelta se usa en la masa y le da sabor. Se hornea a 180-200 °C unos 35-45 minutos, hasta que esté dorada por arriba y por abajo. El mismo relleno sirve para empanada de bonito, de zamburiñas o de carne, cambiando el atún por el mismo peso del otro ingrediente.</p>
""",
        "faq": [
            ("¿Cuántas personas comen con una empanada de bandeja de horno?", "Una bandeja de 30 × 40 cm da para unas 6 personas como plato principal o unas 10 si es entrante o merienda."),
            ("¿Cuánta harina lleva la masa de una empanada?", "Unos 500 g para una bandeja de horno normal, con la masa repartida entre la base y la tapa."),
            ("¿Se puede congelar la empanada?", "Sí, mejor ya horneada y en porciones. Se descongela en la nevera y se calienta en el horno para que la masa vuelva a quedar crujiente."),
        ],
        "relacionadas": ["masa-empanadillas-obleas", "cambiar-molde-receta", "levadura-fresca-seca", "cantidad-tapas-por-persona"],
    },
    {
        "slug": "cantidad-pisto-personas",
        "titulo": "Cuántas verduras hacen falta para hacer pisto según las personas",
        "titulo_seo": "Pisto para X personas: kilos de tomate, calabacín, pimiento y cebolla",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos tomates, calabacines, pimientos y cebollas comprar para hacer pisto según las personas, y cuánto pisto saldrá, como plato o guarnición.",
        "palabras": ["pisto para 4 personas cantidades", "cantidades pisto manchego", "cuanto pisto por persona", "verduras para pisto", "pisto ingredientes cantidad", "pisto con huevo para personas"],
        "intro": "Pon cuántas personas sois y si el pisto es el plato principal (con huevo frito, por ejemplo) o una guarnición.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "uso", "etiqueta": "Cómo se va a comer", "tipo": "opciones", "valor": "pri", "opciones": [("pri", "Plato principal"), ("gua", "Guarnición o tapa")]},
            {"id": "hu", "etiqueta": "Huevos fritos por persona", "valor": 1, "paso": 1, "min": 0, "segun": {"uso": {"gua": None}}},
        ],
        "calculo": r"""
var p = Math.round(+v.p);
if (!(p >= 1)) return "Pon cuántas personas sois.";
var k = p * (v.uso === "pri" ? 1 : 0.5);
var tom = 250 * k, cal = 125 * k, ceb = 75 * k, pv = 50 * k, pr = 50 * k;
var res = [["Tomates maduros (g)", tom, "int"], ["Tomates (unidades de 150 g)", Math.max(1, Math.ceil(tom / 150)), "int"],
           ["Calabacín (g)", cal, "int"], ["Calabacines (de 250 g)", Math.max(1, Math.ceil(cal / 250)), "int"],
           ["Cebolla (g)", ceb, "int"], ["Cebollas (de 150 g)", Math.max(1, Math.ceil(ceb / 150)), "int"],
           ["Pimiento verde (g)", pv, "int"], ["Pimiento rojo (g)", pr, "int"],
           ["Aceite de oliva (ml)", 15 * k, "int"], ["Pisto que sale ya hecho (g, aprox.)", (tom + cal + ceb + pv + pr) * 0.55, "int"]];
if (v.uso === "pri" && +v.hu > 0) res.push(["Huevos", p * Math.round(+v.hu), "int"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuentan unos 550 g de verdura cruda por persona cuando el pisto es el plato principal y la mitad cuando acompaña. El tomate es la mitad del peso; el resto se reparte entre calabacín, cebolla y pimientos:</p>
<code class="formula">por persona (plato principal): 250 g de tomate, 125 g de calabacín, 75 g de cebolla, 50 g de pimiento verde, 50 g de pimiento rojo y 15 ml de aceite<br>pisto hecho ≈ 55 % del peso de la verdura cruda</code>
<h2>Ejemplo</h2>
<p>Para 4 personas como plato principal: 1 kg de tomate (7 tomates medianos), 500 g de calabacín (2), 300 g de cebolla (2), 200 g de pimiento verde, 200 g de pimiento rojo y 60 ml de aceite. Salen <strong>unos 1.200 g de pisto</strong>, y 4 huevos para acompañar.</p>
<h2>Cómo interpretarlo</h2>
<p>Al cocinarse a fuego lento, las verduras pierden casi la mitad de su peso en agua. El orden habitual es cebolla, pimientos, calabacín y, al final, el tomate pelado, con una pizca de azúcar si está ácido. Hay quien añade berenjena: si la pones, quita el mismo peso de calabacín. El pisto aguanta 3 o 4 días en la nevera y se congela bien.</p>
""",
        "faq": [
            ("¿Cuánto pisto por persona?", "Unos 300 g ya hecho como plato principal y unos 150 g como guarnición, que salen de 550 g y de 275 g de verdura cruda."),
            ("¿El pisto lleva berenjena?", "El pisto manchego clásico no la lleva; en otras zonas sí. Puedes cambiar parte del calabacín por berenjena."),
            ("¿Cuánto tiempo se tarda en hacer pisto?", "Entre 45 minutos y una hora a fuego lento, hasta que el tomate se reduce y las verduras quedan tiernas."),
        ],
        "relacionadas": ["salsa-tomate-reduccion", "cantidad-gazpacho-salmorejo", "escalar-receta", "cantidad-ensaladilla-rusa-personas"],
    },
    {
        "slug": "magdalenas-caseras-cantidades",
        "titulo": "Ingredientes de las magdalenas caseras según cuántas quieras hacer",
        "titulo_seo": "Magdalenas caseras: cantidades de huevo, azúcar, aceite y harina para X magdalenas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos huevos, azúcar, aceite, harina, leche y levadura necesitas para hacer las magdalenas caseras que quieras, en cápsulas normales o grandes.",
        "palabras": ["magdalenas caseras cantidades", "receta magdalenas 12 unidades", "cuantos huevos para magdalenas", "magdalenas para 24", "ingredientes magdalenas esponjosas", "masa magdalenas cantidad"],
        "intro": "Pon cuántas magdalenas quieres hacer y el tamaño de las cápsulas. Te dice los ingredientes y el tiempo de horno.",
        "campos": [
            {"id": "n", "etiqueta": "Magdalenas", "valor": 12, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tamaño de las cápsulas", "tipo": "opciones", "valor": "n", "opciones": [("m", "Mini (unos 20 g de masa)"), ("n", "Normales (unos 50 g de masa)"), ("g", "Grandes tipo muffin (unos 80 g de masa)")]},
        ],
        "calculo": r"""
var n = Math.round(+v.n);
if (!(n >= 1)) return "Pon cuántas magdalenas quieres hacer.";
var peso = {m: 20, n: 50, g: 80}[v.t] || 50, f = n * peso / 600;
var hu = 3 * f;
return [["Huevos", hu, "num"], ["Huevos redondeando", Math.max(1, Math.round(hu)), "int"], ["Azúcar (g)", 150 * f, "int"],
        ["Aceite de girasol o de oliva suave (ml)", 130 * f, "int"], ["Leche (ml)", 50 * f, "int"], ["Harina de trigo (g)", 170 * f, "int"],
        ["Levadura química (g)", 8 * f, "num"], ["Ralladura de limón (limones)", Math.max(0.5, Math.round(f * 2) / 2), "num"],
        ["Masa total (g, aprox.)", n * peso, "int"],
        ["Horno", v.t === "m" ? "Precalentado a 220 °C; a 200 °C unos 10 minutos" : (v.t === "g" ? "Precalentado a 220 °C; a 190 °C unos 20-22 minutos" : "Precalentado a 220 °C; a 200 °C unos 15-18 minutos"), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de una receta casera que da unos 600 g de masa, suficiente para 12 magdalenas normales de unos 50 g. Las cantidades se multiplican según el peso total de masa que necesitas:</p>
<code class="formula">factor = magdalenas × gramos de masa por magdalena ÷ 600<br>receta base: 3 huevos, 150 g de azúcar, 130 ml de aceite, 50 ml de leche, 170 g de harina, 8 g de levadura química y la ralladura de 1 limón</code>
<h2>Ejemplo</h2>
<p>Para 24 magdalenas normales, el factor es 2: <strong>6 huevos</strong>, 300 g de azúcar, 260 ml de aceite, 100 ml de leche, 340 g de harina y 16 g de levadura (un sobre). Para 12 grandes tipo muffin hacen falta 960 g de masa: unos 5 huevos (4,8).</p>
<h2>Cómo interpretarlo</h2>
<p>Si el número de huevos sale con decimales, redondea y bate un huevo aparte para añadir solo la parte que falta. El secreto del «copete» es batir bien los huevos con el azúcar hasta que blanqueen, dejar reposar la masa en la nevera al menos una hora y meterlas en el horno muy caliente. Llena las cápsulas solo hasta tres cuartos.</p>
""",
        "faq": [
            ("¿Cuántas magdalenas salen con 3 huevos?", "Con esta receta, unas 12 magdalenas normales, unas 30 mini o unas 7 u 8 grandes tipo muffin."),
            ("¿Por qué no suben mis magdalenas?", "Suele ser por no batir bastante los huevos con el azúcar, por no dejar reposar la masa en frío o por un horno poco caliente al principio."),
            ("¿Se puede usar mantequilla en vez de aceite?", "Sí, la misma cantidad en peso de mantequilla derretida. Quedan con más sabor pero algo menos jugosas al día siguiente."),
        ],
        "relacionadas": ["bizcocho-molde-cantidades", "escalar-receta", "galletas-caseras-cantidades", "mantequilla-aceite"],
    },
    {
        "slug": "tarta-de-queso-molde-cantidades",
        "titulo": "Ingredientes de la tarta de queso al horno según el tamaño del molde",
        "titulo_seo": "Tarta de queso al horno: cantidades de queso, huevos, nata y azúcar según el molde",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto queso crema, huevos, nata, azúcar y harina necesitas para una tarta de queso al horno según el diámetro o las medidas de tu molde.",
        "palabras": ["tarta de queso cantidades molde", "tarta de queso molde 20 cm", "tarta de queso molde 26 cm", "cuanto queso para tarta de queso", "tarta de queso la viña cantidades", "tarta de queso al horno ingredientes"],
        "intro": "Elige si tu molde es redondo o rectangular y pon sus medidas. Te dice las cantidades para una tarta de queso cremosa al horno, de unos 5 cm de alto, y un tiempo de horno orientativo.",
        "campos": [
            {"id": "f", "etiqueta": "Forma del molde", "tipo": "opciones", "valor": "red", "opciones": [("red", "Redondo"), ("rec", "Rectangular o cuadrado")]},
            {"id": "d", "etiqueta": "Diámetro del molde", "valor": 24, "paso": "any", "min": 0, "unidad": "cm", "segun": {"f": {"red": "Diámetro del molde", "rec": "Largo del molde"}}},
            {"id": "a", "etiqueta": "Ancho del molde", "valor": 20, "paso": "any", "min": 0, "unidad": "cm", "segun": {"f": {"red": None}}},
        ],
        "calculo": r"""
var d = +v.d, a = +v.a, area;
if (v.f === "rec") { if (!(d > 0 && a > 0)) return "Pon el largo y el ancho del molde."; area = d * a; }
else { if (!(d > 0)) return "Pon el diámetro del molde."; area = Math.PI * d * d / 4; }
var k = area / (Math.PI * 144), hu = 5 * k;
return [["Queso crema (g)", 1000 * k, "int"], ["Huevos", hu, "num"], ["Huevos redondeando", Math.max(1, Math.round(hu)), "int"],
        ["Nata para montar, 35 % de grasa (ml)", 400 * k, "int"], ["Azúcar (g)", 250 * k, "int"], ["Harina de trigo (g)", 15 * k, "int"],
        ["Raciones (aprox.)", Math.max(1, Math.round(10 * k)), "int"], ["Respecto a un molde redondo de 24 cm", k, "num"],
        ["Horno", "Precalentado a 200 °C, calor arriba y abajo; " + (k < 0.6 ? "unos 30-40 minutos" : (k < 1.3 ? "unos 45-55 minutos" : "unos 55-70 minutos")) + ", hasta que esté dorada y el centro tiemble", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de una tarta de queso al horno para un molde redondo de 24 cm de diámetro y se escalan las cantidades según la superficie de tu molde, para que la tarta salga con la misma altura:</p>
<code class="formula">factor = superficie de tu molde ÷ superficie de un molde de 24 cm (452 cm²)<br>receta base: 1 kg de queso crema, 5 huevos, 400 ml de nata para montar, 250 g de azúcar y 15 g de harina</code>
<p>La superficie de un molde redondo es π × diámetro² ÷ 4, y la de uno rectangular, largo × ancho.</p>
<h2>Ejemplo</h2>
<p>Para un molde de 20 cm, el factor es 20² ÷ 24² = 0,69: <strong>694 g de queso crema</strong>, 3 o 4 huevos (3,5), 278 ml de nata, 174 g de azúcar y 10 g de harina. Para uno de 26 cm, el factor es 1,17: 1.174 g de queso y 6 huevos.</p>
<h2>Cómo interpretarlo</h2>
<p>Forra el molde con papel de horno arrugado que sobresalga por los bordes, porque la tarta sube mucho y luego baja. Está hecha cuando por fuera está cuajada y dorada pero el centro todavía tiembla al mover el molde: termina de cuajarse al enfriar. Déjala enfriar a temperatura ambiente y luego unas horas en la nevera antes de cortarla. Cada horno es distinto: el tiempo es orientativo.</p>
""",
        "faq": [
            ("¿Cuánto queso lleva una tarta de queso de 22 cm?", "Unos 840 g de queso crema con esta receta, porque la superficie de un molde de 22 cm es el 84 % de la de uno de 24 cm."),
            ("¿Por qué se agrieta la tarta de queso?", "Suele ser por batir demasiado y meter aire, por un horno muy fuerte o por un enfriamiento brusco. En la tarta tipo «quemada», en cambio, las grietas y el color oscuro son parte del estilo."),
            ("¿Se puede hacer sin harina?", "Sí: la harina solo ayuda a que cuaje. Sin ella queda aún más cremosa; también puedes cambiarla por la misma cantidad de maicena."),
        ],
        "relacionadas": ["cambiar-molde-receta", "bizcocho-molde-cantidades", "flan-casero-cantidades", "raciones-tarta"],
    },
    {
        "slug": "cantidad-guacamole-personas",
        "titulo": "Cuántos aguacates para hacer guacamole según las personas",
        "titulo_seo": "Guacamole para X personas: aguacates, tomate, cebolla, lima y nachos",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos aguacates, tomate, cebolla, limas, cilantro y nachos comprar para hacer guacamole casero según las personas, como aperitivo o acompañamiento.",
        "palabras": ["cuantos aguacates para guacamole", "guacamole para 10 personas", "guacamole cantidades", "cuanto guacamole por persona", "guacamole casero ingredientes", "nachos con guacamole personas"],
        "intro": "Pon cuántas personas sois y cómo vais a comer el guacamole: como aperitivo con nachos o para acompañar tacos, fajitas o burritos.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
            {"id": "uso", "etiqueta": "Cómo se va a comer", "tipo": "opciones", "valor": "ape", "opciones": [("ape", "Aperitivo con nachos"), ("aco", "Para acompañar tacos, fajitas o burritos"), ("mucho", "Fiesta con mucho picoteo (poco por persona)")]},
        ],
        "calculo": r"""
var p = Math.round(+v.p);
if (!(p >= 1)) return "Pon cuántas personas sois.";
var g = {ape: 70, aco: 50, mucho: 40}[v.uso] || 70, pulpa = p * g, ag = pulpa / 140;
var res = [["Aguacates medianos", Math.max(1, Math.ceil(ag)), "int"], ["Pulpa de aguacate (g)", pulpa, "int"],
           ["Tomate (g)", pulpa * 0.2, "int"], ["Cebolla (g)", pulpa * 0.1, "int"], ["Limas o limones", Math.max(1, Math.ceil(ag / 2)), "int"],
           ["Cilantro fresco (g)", Math.max(3, pulpa * 0.02), "int"], ["Guacamole total (g, aprox.)", pulpa * 1.35, "int"]];
if (v.uso !== "aco") res.push(["Nachos (g)", p * (v.uso === "ape" ? 40 : 25), "int"], ["Bolsas de nachos de 200 g", Math.ceil(p * (v.uso === "ape" ? 40 : 25) / 200), "int"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un aguacate mediano (tipo Hass, unos 200 g) da unos 140 g de pulpa. Se cuentan unos 70 g de pulpa por persona como aperitivo, 50 g si acompaña otro plato y 40 g en una fiesta con mucha más comida. El resto de ingredientes se calcula sobre la pulpa:</p>
<code class="formula">aguacates = personas × gramos de pulpa ÷ 140 (redondeando hacia arriba)<br>tomate = 20 % de la pulpa · cebolla = 10 % · cilantro = 2 % · 1 lima por cada 2 aguacates</code>
<h2>Ejemplo</h2>
<p>Para 6 personas como aperitivo hacen falta 420 g de pulpa: <strong>3 aguacates</strong>, 84 g de tomate (medio tomate), 42 g de cebolla, 2 limas y un puñado de cilantro. Salen unos 570 g de guacamole y conviene tener 240 g de nachos (2 bolsas).</p>
<h2>Cómo interpretarlo</h2>
<p>Compra los aguacates unos días antes si están duros: cuando ceden un poco al apretarlos están en su punto. El zumo de lima evita que se oscurezca enseguida; si lo preparas con antelación, cúbrelo con film en contacto con la superficie y guárdalo en la nevera. Si te gusta picante, añade medio chile jalapeño o serrano por cada 2 aguacates.</p>
""",
        "faq": [
            ("¿Cuántos aguacates hacen falta para 10 personas?", "Como aperitivo, unos 5 aguacates medianos; si el guacamole acompaña tacos o fajitas, con 4 suele bastar."),
            ("¿Cómo evitar que el guacamole se ponga negro?", "Con zumo de lima o limón y cubriéndolo con film pegado a la superficie para que no le dé el aire. Aun así, es mejor hacerlo el mismo día."),
            ("¿Cuánta pulpa tiene un aguacate?", "Un aguacate Hass mediano de unos 200 g tiene unos 140 g de pulpa; el resto es el hueso y la piel."),
        ],
        "relacionadas": ["cantidad-tapas-por-persona", "canapes-por-persona", "escalar-receta"],
    },
    {
        "slug": "cantidad-patatas-bravas-personas",
        "titulo": "Cuántas patatas y cuánta salsa brava para X personas",
        "titulo_seo": "Patatas bravas para X personas: kilos de patata, salsa brava y aceite",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos kilos de patatas y cuánta salsa brava preparar para unas tapas o una comida según las personas, con los ingredientes de la salsa.",
        "palabras": ["patatas bravas para 10 personas", "cuantas patatas por persona", "patatas bravas cantidades", "salsa brava cantidades", "kilos de patatas para tapas", "patatas bravas receta ingredientes"],
        "intro": "Pon cuántas personas sois y si las bravas serán una tapa más entre otras, una ración para compartir o el acompañamiento principal. Te dice los kilos de patata que comprar y lo que necesitas para la salsa.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 8, "paso": 1, "min": 1},
            {"id": "uso", "etiqueta": "Cómo se van a comer", "tipo": "opciones", "valor": "tapa",
             "opciones": [("tapa", "Una tapa más, entre otras"), ("racion", "Ración para compartir, con poco más"), ("guar", "Acompañamiento de un plato principal")]},
        ],
        "calculo": r"""
var p = Math.round(+v.p);
if (!(p >= 1)) return "Pon cuántas personas sois.";
var g = {tapa: 120, racion: 220, guar: 180}[v.uso] || 120;
var limpio = p * g, bruto = limpio / 0.85, salsa = p * (v.uso === "guar" ? 30 : 40);
return [["Patatas a comprar (kg, con piel)", bruto / 1000, "num"], ["Patata pelada y cortada (g)", limpio, "int"],
        ["Salsa brava (ml)", salsa, "int"], ["Aceite de oliva para la salsa (ml)", salsa * 0.2, "int"],
        ["Harina para la salsa (g)", salsa * 0.12, "int"], ["Pimentón (g; mitad dulce y mitad picante)", salsa * 0.056, "num"],
        ["Caldo de pollo o de verduras para la salsa (ml)", salsa, "int"],
        ["Aceite para freír (litros, en una sartén honda o freidora)", Math.max(1, Math.ceil(bruto / 1000 / 1.5)), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuenta la patata ya pelada y cortada por persona: unos <strong>120 g</strong> si las bravas son una tapa más entre otras, <strong>220 g</strong> si son una ración para compartir sin mucho más, y <strong>180 g</strong> si acompañan un plato principal. Al pelar se pierde alrededor de un 15 % del peso, así que la patata a comprar es:</p>
<code class="formula">patata a comprar = personas × gramos por persona ÷ 0,85<br>salsa brava = 40 ml por persona (30 ml como acompañamiento)</code>
<p>La salsa se hace con un sofrito de aceite y harina, el pimentón y el caldo, en esta proporción por cada 250 ml de salsa: 50 ml de aceite, 30 g de harina, 14 g de pimentón (unas 2 cucharadas) y 250 ml de caldo, que reducen al cocer.</p>
<h2>Ejemplo</h2>
<p>Para 8 personas como tapa salen 960 g de patata limpia: hay que comprar <strong>1,13 kg de patatas</strong>. De salsa, 320 ml: 64 ml de aceite, 38 g de harina, 18 g de pimentón y 320 ml de caldo.</p>
<h2>Cómo interpretarlo</h2>
<p>Las patatas más adecuadas son las de freír, con poca agua (tipo agria o monalisa). Quedan más crujientes si se confitan primero en aceite templado y se terminan a fuego fuerte. El aceite para freír es orientativo: se calcula para freír por tandas en una sartén honda o en una freidora, sin llenarla de más.</p>
""",
        "faq": [
            ("¿Cuántas patatas hacen falta para 10 personas?", "Como tapa, unos 1,4 kg de patatas con piel; si son una ración para compartir sin mucho más, unos 2,6 kg."),
            ("¿Cuánta salsa brava sale por persona?", "Con unos 40 ml por persona hay de sobra para cubrir una tapa; si se pone también alioli, puede bastar con menos."),
            ("¿Qué pimentón se usa para la salsa brava?", "Normalmente una mezcla de pimentón dulce y picante, a partes iguales o al gusto. El pimentón de la Vera ahumado le da un sabor más intenso."),
        ],
        "relacionadas": ["cantidad-tapas-por-persona", "cantidad-comida-fiesta", "escalar-receta"],
    },
    {
        "slug": "cantidad-hummus-garbanzos",
        "titulo": "Cuántos garbanzos para hacer hummus según las personas",
        "titulo_seo": "Hummus para X personas: garbanzos, tahini, limón, ajo y aceite",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos garbanzos cocidos o secos, tahini, limón, ajo y aceite necesitas para hacer hummus casero según las personas.",
        "palabras": ["hummus cantidades", "hummus para 10 personas", "cuantos garbanzos para hummus", "hummus casero ingredientes", "cuanto tahini lleva el hummus", "hummus por persona"],
        "intro": "Pon cuántas personas sois y cómo se va a comer el hummus. Te dice los garbanzos que necesitas, en bote o secos, y el resto de ingredientes.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 6, "paso": 1, "min": 1},
            {"id": "uso", "etiqueta": "Cómo se va a comer", "tipo": "opciones", "valor": "ape",
             "opciones": [("ape", "Aperitivo para untar"), ("plato", "Plato o parte importante de la comida"), ("mucho", "Fiesta con mucho picoteo (poco por persona)")]},
        ],
        "calculo": r"""
var p = Math.round(+v.p);
if (!(p >= 1)) return "Pon cuántas personas sois.";
var g = {ape: 80, plato: 120, mucho: 50}[v.uso] || 80, h = p * g, k = h / 580, coc = 400 * k;
return [["Garbanzos cocidos y escurridos (g)", coc, "int"], ["Botes de garbanzos de 400 g (unos 250 g escurridos)", Math.max(1, Math.ceil(coc / 250)), "int"],
        ["O garbanzos secos (g)", coc / 2.2, "int"], ["Tahini (g)", 60 * k, "int"],
        ["Zumo de limón (ml)", 40 * k, "int"], ["Limones", Math.max(1, Math.ceil(k)), "int"],
        ["Dientes de ajo", Math.max(1, Math.round(k)), "int"], ["Aceite de oliva (ml)", 30 * k, "int"],
        ["Agua fría o del cocido (ml)", 50 * k, "int"], ["Comino molido (g)", 2 * k, "num"], ["Hummus total (g, aprox.)", h, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuentan unos <strong>80 g de hummus por persona</strong> como aperitivo para untar, 120 g si es un plato de la comida y 50 g en una fiesta con mucho más picoteo. La receta base da unos 580 g de hummus y se escala según lo que haga falta:</p>
<code class="formula">receta base: 400 g de garbanzos cocidos, 60 g de tahini, 40 ml de zumo de limón (1 limón), 1 diente de ajo, 30 ml de aceite, 50 ml de agua y 2 g de comino<br>factor = personas × gramos por persona ÷ 580</code>
<p>Los garbanzos secos multiplican su peso por unas 2,2 veces al cocerlos, así que se necesita menos de la mitad en seco.</p>
<h2>Ejemplo</h2>
<p>Para 6 personas como aperitivo salen 480 g de hummus (factor 0,83): <strong>331 g de garbanzos cocidos</strong> (2 botes) o 150 g secos, 50 g de tahini, 33 ml de zumo de limón, 1 diente de ajo y 25 ml de aceite.</p>
<h2>Cómo interpretarlo</h2>
<p>Para que quede muy fino, tritura bien primero el tahini con el limón y luego añade los garbanzos y el agua poco a poco hasta la textura que te guste. Si quitas la piel a los garbanzos queda más cremoso. Ajusta de sal, limón y ajo al final, probando. En la nevera, bien tapado, aguanta 3 o 4 días.</p>
""",
        "faq": [
            ("¿Cuántos garbanzos hacen falta para 10 personas?", "Como aperitivo, unos 550 g de garbanzos cocidos (3 botes) o unos 250 g de garbanzos secos."),
            ("¿Se puede hacer hummus sin tahini?", "Sí, aunque no sabe igual. Puedes poner un poco más de aceite de oliva o un poco de crema de sésamo tostado o de yogur griego."),
            ("¿Cuánto hummus sale de un bote de garbanzos?", "De un bote de 400 g (unos 250 g escurridos) salen unos 360 g de hummus con esta receta, para 4 o 5 personas como aperitivo."),
        ],
        "relacionadas": ["cantidad-legumbres-por-persona", "coccion-legumbres", "cantidad-tapas-por-persona", "escalar-receta"],
    },
    {
        "slug": "quiche-molde-cantidades",
        "titulo": "Ingredientes de una quiche según el tamaño del molde",
        "titulo_seo": "Quiche: masa quebrada, huevos, nata, queso y relleno según el molde",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta masa quebrada, huevos, nata, leche, queso y relleno necesitas para una quiche según el diámetro o las medidas de tu molde.",
        "palabras": ["quiche cantidades molde", "quiche lorraine ingredientes", "cuantos huevos lleva una quiche", "quiche molde 24 cm", "quiche molde 28 cm", "masa quebrada quiche cantidad"],
        "intro": "Elige si el molde es redondo o rectangular y pon sus medidas. Las cantidades son para una quiche de 3 a 4 cm de alto, tipo quiche lorraine o de verduras.",
        "campos": [
            {"id": "f", "etiqueta": "Forma del molde", "tipo": "opciones", "valor": "red", "opciones": [("red", "Redondo"), ("rec", "Rectangular o cuadrado")]},
            {"id": "d", "etiqueta": "Diámetro del molde", "valor": 24, "paso": "any", "min": 0, "unidad": "cm", "segun": {"f": {"red": "Diámetro del molde", "rec": "Largo del molde"}}},
            {"id": "a", "etiqueta": "Ancho del molde", "valor": 20, "paso": "any", "min": 0, "unidad": "cm", "segun": {"f": {"red": None}}},
        ],
        "calculo": r"""
var d = +v.d, a = +v.a, area, per;
if (v.f === "rec") { if (!(d > 0 && a > 0)) return "Pon el largo y el ancho del molde."; area = d * a; per = 2 * (d + a); }
else { if (!(d > 0)) return "Pon el diámetro del molde."; area = Math.PI * d * d / 4; per = Math.PI * d; }
var k = area / 452.4, masa = area + per * 3, hu = 3 * k;
return [["Láminas de masa quebrada (redondas, de unos 30 cm)", Math.max(1, Math.ceil(masa / 707)), "int"],
        ["O masa quebrada casera (g)", masa * 0.33, "int"], ["Huevos", hu, "num"], ["Huevos redondeando", Math.max(1, Math.round(hu)), "int"],
        ["Nata para cocinar (ml)", 200 * k, "int"], ["Leche (ml)", 100 * k, "int"], ["Queso rallado (g)", 100 * k, "int"],
        ["Relleno: beicon, jamón o verduras ya hechas (g)", 200 * k, "int"], ["Raciones (aprox.)", Math.max(1, Math.round(8 * k)), "int"],
        ["Horno", "Precalentado a 180-190 °C, unos " + (k < 0.7 ? "25-30" : (k < 1.3 ? "30-40" : "40-50")) + " minutos, hasta que el centro esté cuajado", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de una quiche para un molde redondo de 24 cm (452 cm² de base) y se escalan las cantidades según la superficie de tu molde, para que tenga la misma altura:</p>
<code class="formula">factor = superficie de tu molde ÷ 452 cm²<br>receta base: 3 huevos, 200 ml de nata, 100 ml de leche, 100 g de queso rallado y 200 g de relleno</code>
<p>La masa tiene que cubrir la base y subir unos 3 cm por las paredes, así que se calcula con la superficie de la base más el perímetro × 3 cm. Una lámina de masa quebrada redonda de unos 30 cm cubre unos 707 cm², y se cuentan 0,33 g de masa casera por cm².</p>
<h2>Ejemplo</h2>
<p>Para un molde de 28 cm, el factor es 28² ÷ 24² = 1,36: <strong>4 huevos</strong> (4,1), 272 ml de nata, 136 ml de leche, 136 g de queso y 272 g de relleno. La masa necesaria cubre 880 cm², así que hacen falta 2 láminas o unos 290 g de masa casera.</p>
<h2>Cómo interpretarlo</h2>
<p>Para que la base no quede blanda, hornea la masa sola unos 10-15 minutos con peso encima (garbanzos o bolas de cerámica sobre papel de horno) antes de echar el relleno. El relleno debe ir ya cocinado y escurrido, sobre todo si son verduras con mucha agua. Está hecha cuando el centro ya no tiembla al mover el molde. El tiempo es orientativo: cada horno es distinto.</p>
""",
        "faq": [
            ("¿Cuántos huevos lleva una quiche de 26 cm?", "Unos 3 o 4 huevos (3,5 con esta receta), con 235 ml de nata y 117 ml de leche."),
            ("¿Se puede hacer la quiche sin nata?", "Sí: puedes usar solo leche entera, aunque queda menos cremosa. También se puede cambiar parte de la nata por queso crema o yogur natural."),
            ("¿Hay que precocinar la masa de la quiche?", "Es lo más recomendable: hornearla sola unos minutos (horneado en blanco) evita que la base quede cruda o húmeda con el relleno."),
        ],
        "relacionadas": ["tarta-de-queso-molde-cantidades", "cambiar-molde-receta", "escalar-receta"],
    },
    {
        "slug": "cuscus-quinoa-agua-proporcion",
        "titulo": "Agua para el cuscús, la quinoa, el bulgur o el mijo",
        "titulo_seo": "Cuánta agua lleva el cuscús, la quinoa, el bulgur o el mijo y cuánto tiempo se cuecen",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta agua o caldo necesitan el cuscús, la quinoa, el bulgur o el mijo según los gramos, con el tiempo de cocción y el peso ya cocido.",
        "palabras": ["cuanta agua lleva el cuscus", "proporcion agua quinoa", "como cocer quinoa", "agua para bulgur", "cocer mijo agua", "cuscus para 4 personas", "quinoa cuanto tiempo"],
        "intro": "Elige el grano y pon los gramos en crudo. Como guarnición se suelen calcular unos 60-80 g por persona, y como plato principal unos 100 g.",
        "campos": [
            {"id": "tipo", "etiqueta": "Grano", "tipo": "opciones", "valor": "cuscus",
             "opciones": [("cuscus", "Cuscús"), ("quinoa", "Quinoa"), ("bulgur", "Bulgur"), ("mijo", "Mijo")]},
            {"id": "g", "etiqueta": "Cantidad en crudo", "valor": 250, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
var g = +v.g;
if (!(g > 0)) return "Pon los gramos en crudo.";
var d = { cuscus: [1.25, "No se cuece: echa el agua o el caldo hirviendo, tapa y deja reposar 5 minutos; luego suéltalo con un tenedor.", 2.4],
          quinoa: [2, "Lávala, ponla con el agua fría, y cuando hierva cuécela 15 minutos tapada a fuego bajo; reposa 5 minutos.", 2.8],
          bulgur: [2, "Cuécelo tapado a fuego bajo 12-15 minutos (el fino basta con remojarlo 10 minutos en agua hirviendo); reposa 5 minutos.", 2.7],
          mijo: [2.5, "Tuéstalo un poco en la cazuela, añade el agua y cuécelo tapado 20 minutos a fuego bajo; reposa 10 minutos.", 3.2] }[v.tipo];
return [["Agua o caldo (ml)", g * d[0], "int"], ["Cómo se hace", d[1], "texto"],
        ["Peso aproximado ya cocido (g)", g * d[2], "int"], ["Raciones de guarnición (70 g en crudo)", g / 70, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Estos granos se cocinan con el agua justa, que absorben por completo, así que la proporción es importante. Las cantidades son por cada gramo de grano en crudo:</p>
<code class="formula">cuscús: 1,25 ml de agua por gramo<br>quinoa y bulgur: 2 ml por gramo<br>mijo: 2,5 ml por gramo</code>
<p>En volumen son las proporciones de siempre: el cuscús lleva más o menos el mismo vaso de agua que de sémola, y la quinoa, dos vasos de agua por uno de grano.</p>
<h2>Ejemplo</h2>
<p>Para 250 g de cuscús (unas 3-4 raciones de guarnición) hacen falta <strong>unos 310 ml de agua o caldo</strong> hirviendo. Para 250 g de quinoa, 500 ml.</p>
<h2>Consejos</h2>
<p>Cada marca puede pedir un poco más o menos de agua: si el envase da otra proporción, síguela. Si al final queda agua, destapa y deja que se evapore a fuego bajo; si se queda duro, añade un chorrito de agua caliente y tapa unos minutos. Lava la quinoa antes de cocerla para quitarle el amargor de las saponinas.</p>
""",
        "faq": [
            ("¿Cuánta agua lleva el cuscús?", "Más o menos el mismo volumen que de cuscús, unos 125 ml por cada 100 g. Se echa hirviendo y se deja reposar tapado 5 minutos."),
            ("¿Cuánto tarda en cocerse la quinoa?", "Unos 15 minutos desde que hierve, con el doble de agua que de quinoa en volumen, y 5 minutos de reposo."),
            ("¿Cuánto cuscús por persona?", "Unos 60-80 g en crudo como guarnición y unos 100 g como plato principal."),
        ],
        "relacionadas": ["arroz-agua-proporcion", "cantidad-legumbres-por-persona", "coccion-legumbres", "cantidad-pasta-arroz-por-persona"],
    },
    {
        "slug": "masa-gofres-cantidades",
        "titulo": "Calculadora de masa de gofres",
        "titulo_seo": "Cantidades para gofres caseros: harina, leche, huevos y mantequilla según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, los huevos, la mantequilla, el azúcar y la levadura para hacer gofres caseros en gofrera según cuántos quieras.",
        "palabras": ["receta gofres cantidades", "masa gofres", "gofres caseros", "masa waffles", "cuanta harina para gofres", "gofres para 4 personas", "gofres de lieja"],
        "intro": "Elige el tipo de gofre y pon cuántos quieres. Un gofre de gofrera normal, rectangular o redondo de unos 18 cm, lleva unos 90 ml de masa.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de gofre", "tipo": "opciones", "valor": "clasico",
             "opciones": [("clasico", "Clásico o de Bruselas (masa líquida con levadura química)"), ("lieja", "De Lieja (masa de levadura con azúcar perlado)")]},
            {"id": "n", "etiqueta": "Número de gofres", "valor": 8, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos gofres quieres.";
if (v.tipo === "lieja") {
  var f = n / 10;
  return [["Harina de fuerza (g)", 500 * f, "int"], ["Mantequilla blanda (g)", 250 * f, "int"], ["Huevos", Math.max(1, Math.round(3 * f)), "int"],
          ["Leche tibia (ml)", 120 * f, "int"], ["Levadura fresca (g)", 20 * f, "int"], ["Azúcar normal (g)", 30 * f, "int"],
          ["Azúcar perlado (g)", 200 * f, "int"], ["Sal (g)", 5 * f, "num"], ["Masa por gofre (g aprox.)", 113, "int"]];
}
var f = n / 8;
return [["Harina (g)", 250 * f, "int"], ["Leche (ml)", 400 * f, "int"], ["Huevos", Math.max(1, Math.round(2 * f)), "int"],
        ["Mantequilla derretida (g)", 80 * f, "int"], ["Azúcar (g)", 30 * f, "int"], ["Levadura química (g)", 10 * f, "num"],
        ["Sal (g)", 2 * f, "num"], ["Masa total (ml aprox.)", 90 * n, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Hay dos recetas base:</p>
<ul>
<li><strong>Gofre clásico</strong>, para unos 8 gofres: 250 g de harina, 400 ml de leche, 2 huevos, 80 g de mantequilla derretida, 30 g de azúcar, 10 g de levadura química y una pizca de sal. Da unos 720 ml de masa, 90 ml por gofre.</li>
<li><strong>Gofre de Lieja</strong>, para unos 10 gofres: 500 g de harina de fuerza, 250 g de mantequilla, 3 huevos, 120 ml de leche, 20 g de levadura fresca, 30 g de azúcar, 200 g de azúcar perlado y 5 g de sal. Cada bola de masa pesa unos 110-115 g.</li>
</ul>
<code class="formula">cada ingrediente = receta base × gofres ÷ gofres de la receta base</code>
<h2>Ejemplo</h2>
<p>Para 12 gofres clásicos, el factor es 12 ÷ 8 = 1,5: <strong>375 g de harina, 600 ml de leche y 3 huevos</strong>, con 120 g de mantequilla.</p>
<h2>Consejos</h2>
<p>Para que el gofre clásico quede más crujiente, separa las claras, móntalas y añádelas al final con movimientos suaves. La masa de Lieja hay que dejarla subir una hora, añadir el azúcar perlado al final y dividirla en bolas; se hace en gofrera a fuego medio para que el azúcar se caramelice sin quemarse. Si usas levadura seca de panadería en lugar de fresca, pon un tercio del peso.</p>
""",
        "faq": [
            ("¿Cuántos gofres salen con 250 g de harina?", "Unos 8 gofres clásicos de gofrera normal."),
            ("¿Qué diferencia hay entre el gofre de Bruselas y el de Lieja?", "El de Bruselas es de masa líquida, ligero y crujiente. El de Lieja es de masa de levadura más densa, con azúcar perlado que se carameliza."),
            ("¿Puedo hacer la masa la noche antes?", "La de Lieja sí, en la nevera. La clásica con levadura química es mejor hacerla en el momento o como mucho una hora antes."),
        ],
        "relacionadas": ["masa-tortitas-pancakes", "masa-crepes-cantidades", "levadura-fresca-seca", "escalar-receta"],
    },
    {
        "slug": "masa-donuts-caseros",
        "titulo": "Calculadora de masa de donuts caseros",
        "titulo_seo": "Cantidades para donuts caseros: harina, leche, levadura y mantequilla según las unidades",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, los huevos, la levadura, el azúcar y la mantequilla para hacer donuts o rosquillas de levadura caseras según cuántos quieres.",
        "palabras": ["receta donuts caseros cantidades", "masa donuts", "donuts caseros", "cuanta harina para donuts", "rosquillas de levadura", "donuts fritos caseros", "masa donuts para 12"],
        "intro": "Pon cuántos donuts quieres. La receta es para donuts fritos de levadura de unos 8-9 cm, de unos 60 g de masa cada uno.",
        "campos": [
            {"id": "n", "etiqueta": "Número de donuts", "valor": 16, "paso": 1, "min": 1},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Levadura fresca de panadería"), ("seca", "Levadura seca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos donuts quieres.";
var f = n / 16;
return [["Harina de fuerza (g)", 500 * f, "int"], ["Leche tibia (ml)", 220 * f, "int"], ["Huevos", Math.max(1, Math.round(2 * f)), "int"],
        ["Mantequilla blanda (g)", 60 * f, "int"], ["Azúcar (g)", 60 * f, "int"],
        [v.lev === "seca" ? "Levadura seca (g)" : "Levadura fresca (g)", (v.lev === "seca" ? 7 : 20) * f, "num"],
        ["Sal (g)", 6 * f, "num"], ["Masa total (g aprox.)", 975 * f, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base da para unos <strong>16 donuts</strong> de 8-9 cm: 500 g de harina de fuerza, 220 ml de leche tibia, 2 huevos, 60 g de mantequilla, 60 g de azúcar, 20 g de levadura fresca (o 7 g de levadura seca) y 6 g de sal. Son unos 975 g de masa, unos 60 g por donut antes de quitar el agujero.</p>
<code class="formula">factor = donuts ÷ 16<br>cada ingrediente = receta base × factor</code>
<h2>Ejemplo</h2>
<p>Para 24 donuts, el factor es 1,5: <strong>750 g de harina, 330 ml de leche, 3 huevos</strong>, 90 g de mantequilla, 90 g de azúcar y 30 g de levadura fresca.</p>
<h2>Consejos</h2>
<p>Amasa hasta que la masa esté lisa y elástica, déjala doblar su volumen (1-2 horas), estírala a 1,5 cm, corta los donuts y déjalos subir otra media hora. Fríelos en aceite a unos 170-175 °C, alrededor de un minuto por cada lado: si el aceite está más caliente se queman por fuera y quedan crudos por dentro. Para el glaseado básico mezcla 200 g de azúcar glas con unos 40 ml de leche.</p>
""",
        "faq": [
            ("¿Cuántos donuts salen con 500 g de harina?", "Unos 16 donuts de 8-9 cm, algunos más si aprovechas los recortes y los agujeros."),
            ("¿A qué temperatura se fríen los donuts?", "A unos 170-175 °C. Si no tienes termómetro, echa un trozo de masa: debe subir enseguida y dorarse en un minuto."),
            ("¿Se pueden hacer al horno?", "Sí, a 180 °C unos 10-12 minutos, pero quedan más parecidos a un bollo que a un donut frito."),
        ],
        "relacionadas": ["masa-bunuelos-cantidades", "masa-churros-cantidades", "levadura-fresca-seca", "rendimiento-fritura-aceite"],
    },
    {
        "slug": "masa-tortillas-trigo",
        "titulo": "Calculadora de masa de tortillas de trigo",
        "titulo_seo": "Cantidades para tortillas de trigo caseras (para tacos, fajitas o burritos)",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua, la manteca o el aceite y la sal para hacer tortillas de trigo caseras para tacos, fajitas o burritos según cuántas y su tamaño.",
        "palabras": ["tortillas de trigo caseras", "masa tortillas de harina", "receta tortillas trigo cantidades", "tortillas para fajitas", "tortillas para burritos", "cuanta harina para tortillas", "tortillas de harina mexicanas"],
        "intro": "Pon cuántas tortillas quieres y elige el tamaño. Para fajitas se suelen calcular 2 o 3 tortillas medianas por persona.",
        "campos": [
            {"id": "n", "etiqueta": "Número de tortillas", "valor": 8, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tamaño", "tipo": "opciones", "valor": "1",
             "opciones": [("0.55", "Pequeñas, para tacos (unos 15 cm)"), ("1", "Medianas, para fajitas (unos 20 cm)"), ("1.6", "Grandes, para burritos (unos 28 cm)")]},
            {"id": "g", "etiqueta": "Grasa", "tipo": "opciones", "valor": "manteca",
             "opciones": [("manteca", "Manteca de cerdo o mantequilla"), ("aceite", "Aceite (de girasol u oliva suave)")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántas tortillas quieres.";
var f = n * Number(v.t) / 8;
return [["Harina de trigo (g)", 300 * f, "int"], ["Agua tibia (ml)", 170 * f, "int"],
        [v.g === "aceite" ? "Aceite (ml)" : "Manteca o mantequilla (g)", (v.g === "aceite" ? 50 : 60) * f, "int"],
        ["Sal (g)", 6 * f, "num"], ["Levadura química, opcional (g)", 4 * f, "num"], ["Masa por tortilla (g aprox.)", 67 * Number(v.t), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base da para <strong>8 tortillas medianas</strong> de unos 20 cm: 300 g de harina de trigo normal, 170 ml de agua tibia, 60 g de manteca (o 50 ml de aceite), 6 g de sal y, si quieres que queden más esponjosas, 4 g de levadura química. Son unos 535 g de masa, unos 67 g por tortilla.</p>
<code class="formula">factor = tortillas × tamaño ÷ 8<br>cada ingrediente = receta base × factor</code>
<p>Una tortilla pequeña para tacos lleva algo más de la mitad de masa que una mediana (× 0,55) y una grande para burritos, 1,6 veces.</p>
<h2>Ejemplo</h2>
<p>Para 12 tortillas medianas el factor es 1,5: <strong>450 g de harina, 255 ml de agua y 90 g de manteca</strong>, con 9 g de sal.</p>
<h2>Consejos</h2>
<p>Mezcla la harina con la sal y la grasa hasta que parezca arena, añade el agua poco a poco y amasa 3-4 minutos hasta que quede lisa. Haz bolas, tápalas y déjalas reposar al menos 20 minutos: así se estiran sin encoger. Estíralas muy finas y cuécelas en una sartén bien caliente sin aceite, unos 30-40 segundos por cada lado. Guárdalas envueltas en un paño para que sigan blandas.</p>
""",
        "faq": [
            ("¿Cuántas tortillas salen con 300 g de harina?", "Unas 8 medianas de 20 cm, unas 14 pequeñas para tacos o 5 grandes para burritos."),
            ("¿Por qué mis tortillas quedan duras?", "Suele ser por poca grasa, poco reposo o cocerlas demasiado tiempo o a fuego bajo. Tienen que hacerse rápido en sartén muy caliente."),
            ("¿Se pueden congelar?", "Sí. Sepáralas con papel de horno, congélalas en una bolsa y caliéntalas en la sartén sin descongelar."),
        ],
        "relacionadas": ["masa-empanadillas-obleas", "masa-pizza-bolas", "escalar-receta", "cantidad-guacamole-personas"],
    },
    {
        "slug": "limonada-casera-cantidades",
        "titulo": "Calculadora de limonada casera",
        "titulo_seo": "Cuántos limones, azúcar y agua para hacer limonada casera según los litros",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos limones, cuánto azúcar y cuánta agua necesitas para hacer limonada casera según los litros o los vasos, y lo dulce que la quieres.",
        "palabras": ["limonada casera", "receta limonada cantidades", "cuantos limones para un litro de limonada", "limonada para 10 personas", "azucar para limonada", "como hacer limonada", "limonada jarra"],
        "intro": "Pon los litros de limonada que quieres (una jarra normal tiene 1,5 litros y un vaso, unos 250 ml) y elige lo dulce que la quieres.",
        "campos": [
            {"id": "l", "etiqueta": "Limonada que quieres", "valor": 1.5, "paso": "any", "min": 0, "unidad": "l"},
            {"id": "d", "etiqueta": "Dulzor", "tipo": "opciones", "valor": "100",
             "opciones": [("60", "Poco dulce"), ("100", "Normal"), ("140", "Dulce")]},
            {"id": "z", "etiqueta": "Zumo que da cada limón", "valor": 40, "paso": "any", "min": 1, "unidad": "ml",
             "ayuda": "Un limón mediano da unos 30-45 ml de zumo; uno grande y jugoso, hasta 60 ml."},
        ],
        "calculo": r"""
var l = +v.l, d = +v.d, z = +v.z;
if (!(l > 0)) return "Pon cuántos litros de limonada quieres.";
if (!(z > 0)) return "Pon los ml de zumo que da cada limón.";
var zumo = 150 * l, az = d * l;
var agua = l * 1000 - zumo - az * 0.62;
return [["Limones", Math.ceil(zumo / z), "int"], ["Zumo de limón (ml)", zumo, "int"], ["Azúcar (g)", az, "int"],
        ["Agua fría (ml)", agua, "int"], ["Vasos de 250 ml", l * 4, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Por cada litro de limonada se usan unos <strong>150 ml de zumo de limón</strong> y, para un dulzor normal, <strong>100 g de azúcar</strong> (60 g si la quieres poco dulce y 140 g si la quieres dulce). El resto es agua. El azúcar disuelto también ocupa sitio, unos 0,62 ml por gramo, así que se descuenta del agua para que salgan justos los litros pedidos:</p>
<code class="formula">zumo = 150 ml × litros<br>agua = litros × 1.000 − zumo − azúcar × 0,62<br>limones = zumo ÷ zumo por limón</code>
<h2>Ejemplo</h2>
<p>Para una jarra de 1,5 litros con dulzor normal y limones de 40 ml de zumo: 225 ml de zumo (<strong>6 limones</strong>), <strong>150 g de azúcar</strong> y unos <strong>1.180 ml de agua</strong>.</p>
<h2>Consejos</h2>
<p>El azúcar se disuelve mal en agua fría: disuélvelo antes en un poco de agua caliente o en el zumo, y añade luego el resto del agua fría. Si vas a servirla con mucho hielo, pon algo menos de agua, porque el hielo al derretirse la diluye. Unas rodajas de limón, hojas de menta o un poco de jengibre le dan otro toque.</p>
""",
        "faq": [
            ("¿Cuántos limones hacen falta para un litro de limonada?", "Unos 4 limones medianos, que dan unos 150 ml de zumo."),
            ("¿Cuánto azúcar lleva la limonada?", "Unos 100 g por litro para un dulzor normal. Puedes bajar a 60 g o usar edulcorante."),
            ("¿Cuánto dura la limonada en la nevera?", "Unos 3 o 4 días bien tapada. Con el tiempo pierde frescura y puede amargar un poco."),
        ],
        "relacionadas": ["cantidad-sangria-jarra", "cantidad-hielo-fiesta", "azucar-almibar"],
    },
    {
        "slug": "masa-pan-naan",
        "titulo": "Calculadora de masa de pan naan",
        "titulo_seo": "Cantidades para pan naan casero: harina, yogur, levadura y mantequilla",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el yogur, la leche, la levadura, la sal y la mantequilla para hacer pan naan casero en sartén o en horno según cuántos quieres.",
        "palabras": ["pan naan casero", "receta naan cantidades", "masa naan", "pan naan sarten", "naan con yogur", "cuanta harina para naan", "pan indio naan"],
        "intro": "Pon cuántos panes naan quieres. La receta es para naan de unos 20 × 12 cm, unos 95 g de masa cada uno. Se suele calcular uno por persona.",
        "campos": [
            {"id": "n", "etiqueta": "Número de panes naan", "valor": 6, "paso": 1, "min": 1},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos panes naan quieres.";
var f = n / 6;
return [["Harina de trigo (g)", 300 * f, "int"], ["Yogur natural (g)", 120 * f, "int"], ["Leche o agua tibia (ml)", 120 * f, "int"],
        ["Mantequilla derretida o ghee (g)", 15 * f, "int"], [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", (v.lev === "fresca" ? 15 : 5) * f, "num"],
        ["Sal (g)", 6 * f, "num"], ["Azúcar (g)", 5 * f, "num"], ["Mantequilla para pintar (g)", 25 * f, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base da para <strong>6 panes naan</strong>: 300 g de harina de trigo, 120 g de yogur natural, 120 ml de leche o agua tibia, 15 g de mantequilla derretida o ghee, 5 g de levadura seca (o 15 g de fresca), 6 g de sal y 5 g de azúcar. Son unos 570 g de masa, unos 95 g por naan, y se pintan al final con unos 25 g de mantequilla.</p>
<code class="formula">factor = panes ÷ 6<br>cada ingrediente = receta base × factor</code>
<h2>Ejemplo</h2>
<p>Para 4 personas a 2 naan cada una (8 panes), el factor es 1,33: <strong>400 g de harina, 160 g de yogur y 160 ml de leche</strong>, con 7 g de levadura seca.</p>
<h2>Consejos</h2>
<p>Amasa hasta que la masa esté suave (es algo pegajosa por el yogur), deja que doble su volumen en 1-2 horas y divídela en bolas. Estira cada una en forma de lágrima, de unos 5 mm de grosor. Cuécelos en una sartén de hierro muy caliente, 1-2 minutos por lado, hasta que salgan burbujas y manchas tostadas, o en el horno a la máxima temperatura sobre una piedra o bandeja precalentada. Píntalos con mantequilla, y si quieres, con ajo picado y cilantro.</p>
""",
        "faq": [
            ("¿Cuántos naan salen con 300 g de harina?", "Unos 6 panes naan medianos."),
            ("¿Se puede hacer naan sin levadura?", "Sí, con 5 g de levadura química y algo más de yogur. Quedan menos esponjosos, pero no hace falta esperar a que suba la masa."),
            ("¿Se puede hacer naan en la sartén?", "Sí: es la forma más fácil en casa. Usa una sartén gruesa muy caliente y sin aceite."),
        ],
        "relacionadas": ["masa-pan-hamburguesa", "levadura-fresca-seca", "hidratacion-masa-pan", "masa-tortillas-trigo"],
    },
{
        "slug": "masa-pan-pita",
        "titulo": "Calculadora de masa de pan de pita",
        "titulo_seo": "Cantidades para pan de pita casero: harina, agua, levadura y sal",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua, la levadura, la sal y el aceite para hacer pan de pita casero en el horno o en la sartén según cuántos quieres.",
        "palabras": ["pan de pita casero", "receta pan pita cantidades", "masa pita", "pan pita sarten", "pan arabe casero", "cuanta harina para pan pita", "pita para kebab"],
        "intro": "Pon cuántos panes de pita quieres. La receta es para pitas de unos 16 cm de diámetro, de unos 85 g de masa cada una, que se hinchan y quedan huecas por dentro.",
        "campos": [
            {"id": "n", "etiqueta": "Número de panes de pita", "valor": 6, "paso": 1, "min": 1},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos panes de pita quieres.";
var f = n / 6;
return [["Harina de trigo (g)", 300 * f, "int"], ["Agua tibia (ml)", 180 * f, "int"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", (v.lev === "fresca" ? 12 : 4) * f, "num"],
        ["Sal (g)", 6 * f, "num"], ["Aceite de oliva (ml)", 15 * f, "int"], ["Azúcar (g)", 4 * f, "num"],
        ["Masa total (g)", (505 + (v.lev === "fresca" ? 12 : 4)) * f, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base da para <strong>6 panes de pita</strong>: 300 g de harina de trigo, 180 ml de agua tibia (una hidratación del 60 %), 4 g de levadura seca (o 12 g de fresca), 6 g de sal, 15 ml de aceite de oliva y 4 g de azúcar. Salen unos 510 g de masa, unos 85 g por pita.</p>
<code class="formula">factor = pitas ÷ 6<br>cada ingrediente = receta base × factor</code>
<h2>Ejemplo</h2>
<p>Para 10 pitas el factor es 1,67: <strong>500 g de harina, 300 ml de agua</strong>, 6,7 g de levadura seca, 10 g de sal y 25 ml de aceite.</p>
<h2>Consejos</h2>
<p>Amasa unos 10 minutos, deja que doble su volumen (1 hora, más o menos) y haz bolas iguales. Estíralas a unos 4-5 mm de grosor y déjalas reposar 10 minutos tapadas. El secreto para que se hinchen es el calor fuerte: horno a 250 °C con la bandeja precalentada, 4-5 minutos, o sartén de hierro muy caliente, 1 minuto por un lado y 1-2 por el otro. Envuélvelas en un paño al sacarlas para que queden blandas.</p>
""",
        "faq": [
            ("¿Por qué mi pan de pita no se hincha?", "Casi siempre por falta de calor, por estirarlo demasiado fino o porque la masa se ha secado por fuera. Precalienta bien la bandeja o la sartén y tapa las bolas mientras reposan."),
            ("¿Se puede hacer pan de pita integral?", "Sí: cambia hasta la mitad de la harina por integral y añade un 5 % más de agua. Se hinchan algo menos."),
            ("¿Cómo se conservan las pitas?", "Bien cerradas en una bolsa, 2 días a temperatura ambiente. Se congelan muy bien y se recuperan en la tostadora o la sartén."),
        ],
        "relacionadas": ["masa-pan-naan", "masa-tortillas-trigo", "levadura-fresca-seca", "hidratacion-masa-pan"],
    },
    {
        "slug": "masa-bao-al-vapor",
        "titulo": "Calculadora de masa de pan bao al vapor",
        "titulo_seo": "Cantidades para panecillos bao al vapor: harina, leche, azúcar y levadura",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, el azúcar, las levaduras y el aceite para hacer panecillos bao al vapor caseros según cuántos quieres.",
        "palabras": ["pan bao casero", "receta bao cantidades", "masa bao", "bao al vapor", "gua bao", "panecillos al vapor", "cuanta harina para bao"],
        "intro": "Pon cuántos baos quieres. La receta es para panecillos de unos 40 g de masa, del tamaño de los gua bao que se doblan y se rellenan. Se suelen calcular 2 o 3 por persona.",
        "campos": [
            {"id": "n", "etiqueta": "Número de baos", "valor": 12, "paso": 1, "min": 1},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos baos quieres.";
var f = n / 12;
return [["Harina floja o de repostería (g)", 300 * f, "int"], ["Leche tibia (ml)", 160 * f, "int"], ["Azúcar (g)", 30 * f, "int"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", (v.lev === "fresca" ? 12 : 4) * f, "num"],
        ["Levadura química (impulsor) (g)", 4 * f, "num"], ["Aceite de girasol (ml)", 15 * f, "int"], ["Sal (g)", 2 * f, "num"],
        ["Masa por bao (g)", (511 + (v.lev === "fresca" ? 12 : 4)) / 12, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base da para <strong>12 baos</strong>: 300 g de harina floja, 160 ml de leche tibia, 30 g de azúcar, 4 g de levadura seca (o 12 g de fresca), 4 g de levadura química, 15 ml de aceite de girasol y 2 g de sal. Son unos 515 g de masa, unos 43 g por bao.</p>
<code class="formula">factor = baos ÷ 12<br>cada ingrediente = receta base × factor</code>
<h2>Ejemplo</h2>
<p>Para 4 personas a 3 baos cada una (12 baos) vale la receta base. Para 18 baos el factor es 1,5: <strong>450 g de harina, 240 ml de leche y 45 g de azúcar</strong>.</p>
<h2>Consejos</h2>
<p>Usa harina floja: con harina de fuerza quedan más duros. Amasa hasta que la masa esté muy lisa, deja que doble su volumen y estírala a unos 5 mm. Corta círculos de 9-10 cm, píntalos con un poco de aceite y dóblalos sobre un palillo para que no se peguen. Ponlos sobre papel de horno en la vaporera, déjalos subir 20-30 minutos y cuécelos al vapor 10-12 minutos con el agua hirviendo suave. No abras la tapa de golpe al acabar: espera 2-3 minutos para que no se arruguen.</p>
""",
        "faq": [
            ("¿Cuántos baos salen con 300 g de harina?", "Unos 12 baos medianos, de unos 43 g de masa cada uno."),
            ("¿Por qué se arrugan los baos al sacarlos?", "Por el cambio brusco de temperatura. Apaga el fuego y deja la vaporera tapada 2 o 3 minutos antes de abrirla."),
            ("¿Se pueden congelar los baos?", "Sí, ya cocidos. Se recalientan al vapor 5-6 minutos directamente desde el congelador."),
        ],
        "relacionadas": ["masa-pan-hamburguesa", "levadura-fresca-seca", "masa-pan-pita", "cantidad-sushi-personas"],
    },
    {
        "slug": "cantidad-palomitas-maiz",
        "titulo": "Calculadora de palomitas de maíz: maíz, aceite y sal",
        "titulo_seo": "Cuánto maíz para palomitas por persona o por litros, con el aceite y la sal",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto maíz, aceite y sal necesitas para hacer palomitas caseras en la olla según las personas o los litros de palomitas que quieres.",
        "palabras": ["cuanto maiz para palomitas", "palomitas por persona", "palomitas caseras cantidades", "maiz palomero gramos", "aceite para palomitas", "palomitas en olla", "cuantas palomitas salen"],
        "intro": "Elige si lo calculas por personas o por litros de palomitas (el volumen del bol). Una ración mediana de cine en casa son unos 30 g de maíz, que dan cerca de 1 litro de palomitas.",
        "campos": [
            {"id": "modo", "etiqueta": "Calcular por", "tipo": "opciones", "valor": "p", "opciones": [("p", "Personas"), ("l", "Litros de palomitas")]},
            {"id": "c", "etiqueta": "Personas", "valor": 4, "paso": "any", "min": 0,
             "segun": {"modo": {"p": "Personas", "l": "Litros de palomitas que quieres"}}},
            {"id": "r", "etiqueta": "Ración por persona", "tipo": "opciones", "valor": "m",
             "opciones": [("s", "Pequeña (20 g de maíz)"), ("m", "Mediana (30 g de maíz)"), ("g", "Grande (45 g de maíz)")],
             "segun": {"modo": {"p": "Ración por persona", "l": None}}},
            {"id": "dulce", "etiqueta": "Sabor", "tipo": "opciones", "valor": "sal", "opciones": [("sal", "Saladas"), ("dulce", "Dulces (con azúcar)")]},
        ],
        "calculo": r"""
var c = +v.c;
if (!(c > 0)) return v.modo === "l" ? "Pon cuántos litros de palomitas quieres." : "Pon cuántas personas sois.";
var g = v.modo === "l" ? c * 30 : c * ({s: 20, m: 30, g: 45}[v.r] || 30);
var r = [["Maíz para palomitas (g)", g, "int"], ["Aceite de girasol o de coco (ml)", g * 0.3, "int"]];
if (v.dulce === "dulce") r.push(["Azúcar (g)", g * 0.25, "int"]);
r.push(["Sal fina (g)", g * (v.dulce === "dulce" ? 0.01 : 0.03), "num"]);
r.push(["Palomitas que salen (litros, aprox.)", g / 30, "num"]);
r.push(["Tandas en una olla de 4 litros", Math.ceil(g / 100), "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El maíz palomero se expande unas 30-35 veces su volumen: <strong>100 g de maíz dan unos 3,3 litros de palomitas</strong>, así que cada litro necesita unos 30 g. Por persona se calculan 20 g (ración pequeña), 30 g (mediana) o 45 g (grande, como un cubo de cine mediano).</p>
<code class="formula">maíz (g) = personas × ración, o litros × 30<br>aceite (ml) = maíz × 0,30<br>sal (g) = maíz × 0,03 (saladas) · azúcar = maíz × 0,25 (dulces)</code>
<p>En una olla de 4 litros caben unos 100 g de maíz por tanda; si haces más, se reparte en varias tandas.</p>
<h2>Ejemplo</h2>
<p>Para 4 personas con ración mediana: <strong>120 g de maíz, 36 ml de aceite y 3,6 g de sal</strong>. Salen unos 4 litros de palomitas, en 2 tandas en una olla de 4 litros.</p>
<h2>Consejos</h2>
<p>Calienta el aceite con 3 granos; cuando estallen, echa el resto en una sola capa, tapa y aparta la olla del fuego 30 segundos para que todos los granos se calienten igual. Vuelve al fuego medio-alto y mueve la olla de vez en cuando. Apaga cuando pasen 2-3 segundos entre estallido y estallido. La sal fina se pega mejor si la echas en el aceite o justo al sacarlas.</p>
""",
        "faq": [
            ("¿Cuántas palomitas salen de 100 g de maíz?", "Unos 3 a 3,5 litros, según la variedad y lo seco que esté el maíz."),
            ("¿Cuánto maíz se pone por persona?", "Entre 20 y 45 g. Con 30 g por persona sale una ración mediana, de cerca de 1 litro."),
            ("¿Por qué quedan muchos granos sin abrir?", "Porque el maíz está viejo y ha perdido humedad, o porque el fuego era bajo. Guárdalo en un bote cerrado y usa fuego medio-alto."),
        ],
        "relacionadas": ["cantidad-comida-fiesta", "cantidad-pizzas-personas", "cantidad-hielo-fiesta", "gramos-tazas-cocina"],
    },
    {
        "slug": "masa-pan-chapata",
        "titulo": "Calculadora de masa de chapata (ciabatta)",
        "titulo_seo": "Cantidades e hidratación para chapata casera: harina, agua, sal y levadura",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua, la sal, la levadura y el aceite para hacer chapatas caseras según cuántos panes quieres, su peso y la hidratación.",
        "palabras": ["chapata casera", "receta ciabatta cantidades", "hidratacion chapata", "masa chapata", "pan chapata casero", "ciabatta casera gramos", "cuanta agua para chapata"],
        "intro": "Pon cuántas chapatas quieres, el peso de masa de cada una y la hidratación (el agua en porcentaje de la harina). La chapata es una masa muy húmeda: entre el 70 % y el 85 %.",
        "campos": [
            {"id": "n", "etiqueta": "Número de chapatas", "valor": 3, "paso": 1, "min": 1},
            {"id": "p", "etiqueta": "Masa de cada chapata", "valor": 300, "paso": "any", "min": 50, "unidad": "g"},
            {"id": "h", "etiqueta": "Hidratación", "valor": 78, "paso": "any", "min": 55, "max": 95, "unidad": "%"},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n), p = +v.p, h = +v.h / 100;
if (!(n >= 1) || !(p > 0)) return "Pon cuántas chapatas quieres y el peso de cada una.";
if (!(h >= 0.55 && h <= 0.95)) return "Pon una hidratación entre el 55 % y el 95 %.";
var lv = v.lev === "fresca" ? 0.018 : 0.006;
var F = n * p / (1 + h + 0.02 + lv + 0.02);
return [["Harina de fuerza (g)", F, "int"], ["Agua (ml)", F * h, "int"], ["Sal (g)", F * 0.02, "num"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", F * lv, "num"],
        ["Aceite de oliva (ml)", F * 0.02, "num"], ["Masa total (g)", n * p, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los porcentajes de panadero: todo se expresa en relación con la harina (100 %). La receta lleva el agua de la hidratación elegida, un 2 % de sal, un 0,6 % de levadura seca (o un 1,8 % de fresca) y un 2 % de aceite de oliva. Se parte del peso total de masa y se despeja la harina:</p>
<code class="formula">harina = (chapatas × peso) ÷ (1 + hidratación + 0,02 + levadura + 0,02)<br>agua = harina × hidratación</code>
<h2>Ejemplo</h2>
<p>Para 3 chapatas de 300 g al 78 % con levadura seca: 900 ÷ 1,826 = <strong>493 g de harina, 384 ml de agua</strong>, 9,9 g de sal, 3 g de levadura y 10 ml de aceite.</p>
<h2>Cómo interpretarlo</h2>
<p>Con un 70-75 % la masa se maneja mejor y la miga es más cerrada; con un 80-85 % salen los alveolos grandes típicos, pero la masa es muy pegajosa: en lugar de amasar, haz series de pliegues cada 30 minutos con las manos mojadas. Para más sabor, deja la masa en la nevera de 12 a 24 horas. Hornea a 240 °C con vapor unos 20-25 minutos. Si tu harina es floja, baja la hidratación unos puntos.</p>
""",
        "faq": [
            ("¿Qué hidratación lleva la chapata?", "Normalmente entre el 75 % y el 85 %. Para empezar, un 75-78 % es fácil de manejar y ya da buena miga."),
            ("¿Qué harina es mejor para la chapata?", "Una harina de fuerza, con un 12-13 % de proteína, que aguante tanta agua sin deshacerse."),
            ("¿Cuánto pesa una chapata?", "Una chapata individual pesa unos 100-150 g de masa, y una grande para cortar, unos 300-400 g."),
        ],
        "relacionadas": ["hidratacion-masa-pan", "masa-madre-proporciones", "levadura-fresca-seca", "masa-pan-de-molde-cantidades"],
    },
    {
        "slug": "masa-focaccia-bandeja",
        "titulo": "Calculadora de masa de focaccia según la bandeja",
        "titulo_seo": "Cantidades para focaccia casera según el tamaño de la bandeja o el molde",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua, la sal, la levadura y el aceite de oliva para una focaccia casera según el tamaño de tu bandeja o molde.",
        "palabras": ["focaccia casera", "receta focaccia cantidades", "focaccia bandeja horno", "masa focaccia", "focaccia genovesa", "cuanta harina para focaccia", "focaccia molde 30x40"],
        "intro": "Elige la forma de la bandeja y sus medidas. La receta calcula una focaccia de unos 2 cm de alto, con una masa húmeda (80 % de hidratación) y mucho aceite de oliva.",
        "campos": [
            {"id": "forma", "etiqueta": "Forma de la bandeja", "tipo": "opciones", "valor": "rect", "opciones": [("rect", "Rectangular o cuadrada"), ("red", "Redonda")]},
            {"id": "a", "etiqueta": "Largo de la bandeja", "valor": 40, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"forma": {"rect": "Largo de la bandeja", "red": "Diámetro del molde"}}},
            {"id": "b", "etiqueta": "Ancho de la bandeja", "valor": 30, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"forma": {"rect": "Ancho de la bandeja", "red": None}}},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var a = +v.a, b = +v.b;
var area = v.forma === "red" ? Math.PI * a * a / 4 : a * b;
if (!(area > 0)) return "Pon las medidas de la bandeja.";
var lv = v.lev === "fresca" ? 0.021 : 0.007;
var masa = area * 0.75, F = masa / (1 + 0.8 + 0.022 + lv + 0.04);
return [["Harina de fuerza (g)", F, "int"], ["Agua (ml)", F * 0.8, "int"], ["Sal fina (g)", F * 0.022, "num"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", F * lv, "num"],
        ["Aceite de oliva en la masa (ml)", F * 0.04, "int"], ["Aceite de oliva para la bandeja y por encima (ml)", area * 0.04, "int"],
        ["Superficie de la bandeja (cm²)", area, "int"], ["Masa total (g)", masa, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para una focaccia de unos 2 cm de alto se calculan <strong>0,75 g de masa por cm²</strong> de bandeja. La masa lleva, en porcentaje de la harina, un 80 % de agua, un 2,2 % de sal, un 0,7 % de levadura seca (2,1 % de fresca) y un 4 % de aceite de oliva. Además, se ponen unos 0,04 ml de aceite por cm² para engrasar la bandeja y regar la superficie.</p>
<code class="formula">superficie = largo × ancho (o π × diámetro² ÷ 4)<br>masa = superficie × 0,75<br>harina = masa ÷ 1,869 (con levadura seca)</code>
<h2>Ejemplo</h2>
<p>Una bandeja de 30 × 40 cm tiene 1.200 cm²: 900 g de masa, que salen de <strong>482 g de harina, 385 ml de agua</strong>, 10,6 g de sal, 3,4 g de levadura seca y 19 ml de aceite, más unos 48 ml de aceite para la bandeja y por encima.</p>
<h2>Consejos</h2>
<p>Mezcla, deja reposar 30 minutos y haz 3 o 4 series de pliegues. Para una focaccia muy aireada, deja la masa en la nevera de 12 a 24 horas. Pásala a la bandeja bien aceitada, estírala con los dedos y deja que suba hasta que esté llena de burbujas. Hunde los dedos hasta el fondo, riega con aceite (y si quieres, con un poco de agua con sal), añade sal en escamas y romero, y hornea a 230 °C unos 20-25 minutos.</p>
""",
        "faq": [
            ("¿Cuánta harina lleva una focaccia de 30 × 40 cm?", "Unos 480-500 g de harina, para una focaccia de unos 2 cm de alto."),
            ("¿Qué hidratación lleva la focaccia?", "Entre el 75 % y el 85 %. Con un 80 % queda esponjosa y con alveolos grandes."),
            ("¿Puedo hacerla más gruesa o más fina?", "Sí: para una focaccia más alta, multiplica las cantidades por 1,3; para una más fina y crujiente, por 0,75."),
        ],
        "relacionadas": ["masa-pizza-bolas", "hidratacion-masa-pan", "masa-pan-chapata", "cambiar-molde-receta"],
    },
{
        "slug": "masa-bagels",
        "titulo": "Calculadora de masa de bagels caseros",
        "titulo_seo": "Cantidades para bagels caseros: harina, agua, levadura, sal y el baño de cocción",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua, la levadura, la sal y la miel para hacer bagels caseros según cuántos quieres, con el baño de agua antes del horno.",
        "palabras": ["bagels caseros", "receta bagel cantidades", "masa bagel", "como hacer bagels", "bagel hervido", "cuanta harina para bagels", "pan bagel casero"],
        "intro": "Pon cuántos bagels quieres. La receta es para bagels de unos 100 g de masa, que se hierven un momento antes de hornearlos para que queden brillantes y densos.",
        "campos": [
            {"id": "n", "etiqueta": "Número de bagels", "valor": 8, "paso": 1, "min": 1},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos bagels quieres.";
var f = n / 8, lv = v.lev === "fresca" ? 15 : 5;
return [["Harina de fuerza (g)", 500 * f, "int"], ["Agua tibia (ml)", 290 * f, "int"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", lv * f, "num"],
        ["Sal (g)", 10 * f, "num"], ["Miel, malta o azúcar para la masa (g)", 15 * f, "int"],
        ["Masa por bagel (g)", (815 + lv) / 8, "int"],
        ["Baño: agua (litros)", 2, "num"], ["Baño: miel o azúcar (g)", 20, "int"], ["Baño: bicarbonato (g)", 5, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base da para <strong>8 bagels</strong>: 500 g de harina de fuerza, 290 ml de agua (una masa firme, del 58 % de hidratación), 5 g de levadura seca (o 15 g de fresca), 10 g de sal y 15 g de miel o extracto de malta. Salen unos 820 g de masa, unos 100 g por bagel.</p>
<code class="formula">factor = bagels ÷ 8<br>cada ingrediente = receta base × factor</code>
<p>El baño no cambia con la cantidad: es una olla con 2 litros de agua, 20 g de miel o azúcar y 5 g de bicarbonato, donde se cuecen de 2 o 3 en 2 o 3.</p>
<h2>Ejemplo</h2>
<p>Para 12 bagels el factor es 1,5: <strong>750 g de harina, 435 ml de agua</strong>, 7,5 g de levadura seca, 15 g de sal y 22 g de miel.</p>
<h2>Consejos</h2>
<p>Amasa 10 minutos hasta que la masa esté lisa y firme. Divídela, haz bolas y ábreles un agujero con el dedo, estirando hasta unos 4 cm de hueco. Déjalos subir 30-45 minutos (o toda la noche en la nevera, que da más sabor). Hiérvelos 1 minuto por cada lado, escúrrelos, añade semillas si quieres y hornea a 220 °C unos 18-20 minutos, hasta que estén dorados.</p>
""",
        "faq": [
            ("¿Por qué se hierven los bagels?", "El agua caliente cuece la superficie antes del horno: así la corteza queda brillante y algo elástica, y la miga, densa."),
            ("¿Se puede hacer bagels sin malta?", "Sí: usa miel o azúcar moreno en la masa y en el agua del baño. La malta solo da un sabor y un color algo más intensos."),
            ("¿Cuánto tiempo se hierven los bagels?", "Entre 30 segundos y 1 minuto por cada lado. Cuanto más tiempo, más gruesa y masticable queda la corteza."),
        ],
        "relacionadas": ["masa-pan-hamburguesa", "levadura-fresca-seca", "masa-pan-pita", "masa-pretzels"],
    },
    {
        "slug": "masa-brioche",
        "titulo": "Calculadora de masa de brioche casero",
        "titulo_seo": "Cantidades para brioche casero: harina, huevos, mantequilla y azúcar según el molde o los bollos",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, los huevos, la mantequilla, la leche, el azúcar y la levadura para un brioche casero en molde o en bollos, según cuánta masa necesitas.",
        "palabras": ["brioche casero", "receta brioche cantidades", "masa brioche", "brioche en molde", "bollos brioche", "pan brioche", "cuanta mantequilla lleva el brioche"],
        "intro": "Elige si haces el brioche en moldes alargados (de unos 25 cm, tipo plum cake) o en bollos individuales, y cuántos. Un molde lleva unos 600 g de masa y un bollo, unos 60 g.",
        "campos": [
            {"id": "tipo", "etiqueta": "Cómo lo haces", "tipo": "opciones", "valor": "molde",
             "opciones": [("molde", "En molde alargado de unos 25 cm"), ("bollo", "En bollos individuales")]},
            {"id": "n", "etiqueta": "Número de moldes", "valor": 1, "paso": 1, "min": 1,
             "segun": {"tipo": {"molde": "Número de moldes", "bollo": "Número de bollos"}}},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos moldes o bollos quieres.";
var lv = v.lev === "fresca" ? 21 : 7;
var masa = n * (v.tipo === "bollo" ? 60 : 600), F = 500 * masa / (1119 + lv);
return [["Harina de fuerza (g)", F, "int"], ["Huevos (L)", F / 100, "num"], ["Mantequilla blanda (g)", F * 0.4, "int"],
        ["Leche (ml)", F * 0.2, "int"], ["Azúcar (g)", F * 0.12, "int"], ["Sal (g)", F * 0.018, "num"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", F * lv / 500, "num"],
        ["Huevos para pintar", Math.max(1, Math.round(masa / 1200)), "int"], ["Masa total (g)", masa, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base lleva, por cada 500 g de harina de fuerza: 5 huevos L (unos 250 g), 200 g de mantequilla (el 40 % de la harina), 100 ml de leche, 60 g de azúcar, 9 g de sal y 7 g de levadura seca (o 21 g de fresca). Salen unos 1.126 g de masa, que dan para casi 2 moldes. Se parte de la masa que necesitas y se despeja la harina:</p>
<code class="formula">masa = moldes × 600 g, o bollos × 60 g<br>harina = masa × 500 ÷ 1.126 (con levadura seca)<br>huevos = harina ÷ 100</code>
<h2>Ejemplo</h2>
<p>Para un molde de 25 cm (600 g de masa): <strong>266 g de harina, 2,7 huevos, 107 g de mantequilla</strong>, 53 ml de leche, 32 g de azúcar, 4,8 g de sal y 3,7 g de levadura seca. Si te sale un número de huevos con decimales, bate los huevos y pésalos: cada huevo L son unos 50 g sin cáscara.</p>
<h2>Consejos</h2>
<p>Amasa primero la harina con los huevos, la leche, el azúcar y la levadura hasta que la masa esté elástica, y añade la mantequilla blanda poco a poco al final, sin que se caliente. Lo mejor es dejarla fermentar en la nevera toda la noche: así se maneja mucho mejor. Forma el brioche, déjalo subir hasta que doble, píntalo con huevo batido y hornea a 180 °C: unos 30-35 minutos el molde y 12-15 minutos los bollos.</p>
""",
        "faq": [
            ("¿Cuánta mantequilla lleva el brioche?", "En esta receta, el 40 % del peso de la harina. Los brioches más ricos llegan al 50-60 %, pero cuestan más de amasar."),
            ("¿Se puede hacer brioche sin amasadora?", "Sí, aunque cuesta más. Amasa a mano antes de añadir la mantequilla y luego incorpórala poco a poco, con pliegues y descansos en la nevera."),
            ("¿Cuántos bollos de brioche salen con 500 g de harina?", "Unos 18 bollos de 60 g de masa."),
        ],
        "relacionadas": ["roscon-de-reyes-masa", "masa-croissant-hojaldre", "masa-pan-de-molde-cantidades", "levadura-fresca-seca"],
    },
    {
        "slug": "masa-arepas",
        "titulo": "Calculadora de masa de arepas",
        "titulo_seo": "Cantidades para arepas: harina de maíz precocida, agua y sal según las arepas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta harina de maíz precocida, agua y sal necesitas para hacer arepas venezolanas o colombianas según cuántas quieres y su tamaño.",
        "palabras": ["masa de arepas", "arepas cantidades", "cuanta agua para arepas", "harina de maiz precocida arepas", "receta arepas venezolanas", "arepas por persona", "cuantas arepas salen de un kilo de harina"],
        "intro": "Pon cuántas arepas quieres y elige el tamaño. Se usa harina de maíz blanco o amarillo precocida; con harina de maíz normal no salen.",
        "campos": [
            {"id": "n", "etiqueta": "Número de arepas", "valor": 6, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tamaño", "tipo": "opciones", "valor": "m",
             "opciones": [("p", "Pequeñas o para picar (unos 60 g de masa)"), ("m", "Medianas (unos 118 g de masa)"), ("g", "Grandes para rellenar (unos 158 g de masa)")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántas arepas quieres.";
var h = {p: 26, m: 50, g: 67}[v.t] || 50, H = n * h;
return [["Harina de maíz precocida (g)", H, "int"], ["Agua tibia (ml)", H * 4 / 3, "int"], ["Sal (g)", H * 0.02, "num"],
        ["Aceite o mantequilla para la masa (opcional, g)", H * 0.03, "num"], ["Masa total (g)", H * (1 + 4 / 3 + 0.02), "int"],
        ["Paquetes de 1 kg de harina", H / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La masa de arepas lleva unos <strong>4 partes de agua por cada 3 de harina de maíz precocida</strong> (en peso), y un 2 % de sal sobre la harina. Una arepa mediana sale de unos 50 g de harina y 67 ml de agua.</p>
<code class="formula">harina = arepas × harina por arepa (26, 50 o 67 g)<br>agua = harina × 4 ÷ 3<br>sal = harina × 0,02</code>
<h2>Ejemplo</h2>
<p>Para 6 arepas medianas: <strong>300 g de harina, 400 ml de agua tibia y 6 g de sal</strong>. Con un paquete de 1 kg salen unas 20 arepas medianas.</p>
<h2>Consejos</h2>
<p>Echa la sal en el agua, añade la harina poco a poco mientras mezclas con la mano y amasa 2 o 3 minutos. Deja reposar la masa 5 minutos tapada: tiene que quedar suave y no pegarse a las manos. Si al aplanar las bolas se agrietan los bordes, le falta agua; si se pega, le falta harina. Haz discos de 1,5 cm de grosor y cocínalos en una plancha o sartén a fuego medio, 6-8 minutos por lado, hasta que suenen huecos al golpearlos. Para terminarlas, puedes darles 10 minutos en el horno a 180 °C.</p>
""",
        "faq": [
            ("¿Cuánta agua lleva una taza de harina para arepas?", "Algo más de una taza y cuarto de agua por cada taza de harina precocida. En peso, unos 4 de agua por cada 3 de harina."),
            ("¿Cuántas arepas salen de 1 kg de harina?", "Unas 20 arepas medianas, o unas 15 grandes para rellenar."),
            ("¿Por qué se rompen mis arepas?", "Casi siempre porque a la masa le falta agua. Añade un poco más, amasa y déjala reposar unos minutos antes de formar las arepas."),
        ],
        "relacionadas": ["masa-tortillas-trigo", "cantidad-guacamole-personas", "masa-pan-pita", "cantidad-comida-fiesta"],
    },
    {
        "slug": "masa-pretzels",
        "titulo": "Calculadora de masa de pretzels caseros",
        "titulo_seo": "Cantidades para pretzels caseros: masa y baño de bicarbonato",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, la mantequilla, la levadura y la sal para hacer pretzels caseros según cuántos quieres, con el baño de bicarbonato.",
        "palabras": ["pretzels caseros", "receta pretzel cantidades", "masa pretzel", "brezel casero", "pretzel bicarbonato", "como hacer pretzels", "laugenbrezel"],
        "intro": "Pon cuántos pretzels quieres. La receta es para pretzels de unos 100 g de masa. Antes del horno se bañan en agua con bicarbonato, que les da su color marrón y su sabor.",
        "campos": [
            {"id": "n", "etiqueta": "Número de pretzels", "valor": 8, "paso": 1, "min": 1},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos pretzels quieres.";
var f = n / 8, lv = v.lev === "fresca" ? 21 : 7;
return [["Harina de trigo (g)", 500 * f, "int"], ["Leche o agua tibia (ml)", 280 * f, "int"], ["Mantequilla (g)", 30 * f, "int"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", lv * f, "num"],
        ["Sal fina (g)", 10 * f, "num"], ["Azúcar (g)", 10 * f, "num"], ["Sal gruesa para decorar (g)", 2 * n, "int"],
        ["Masa por pretzel (g)", (830 + lv) / 8, "int"],
        ["Baño: agua (litros)", 2, "num"], ["Baño: bicarbonato (g)", 120, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta base da para <strong>8 pretzels</strong>: 500 g de harina de trigo, 280 ml de leche o agua tibia, 30 g de mantequilla, 7 g de levadura seca (o 21 g de fresca), 10 g de sal y 10 g de azúcar. Son unos 837 g de masa, unos 105 g por pretzel, y se decoran con unos 2 g de sal gruesa cada uno.</p>
<code class="formula">factor = pretzels ÷ 8<br>cada ingrediente = receta base × factor</code>
<p>El baño es una olla con 2 litros de agua y 120 g de bicarbonato (60 g por litro), donde se cuecen de pocos en pocos, sea cual sea la cantidad.</p>
<h2>Ejemplo</h2>
<p>Para 12 pretzels el factor es 1,5: <strong>750 g de harina, 420 ml de leche y 45 g de mantequilla</strong>, con 10,5 g de levadura seca y 15 g de sal.</p>
<h2>Consejos</h2>
<p>Amasa hasta que la masa esté lisa y firme, déjala subir 1 hora y divídela. Estira cada trozo en un churro de unos 50-60 cm, más grueso en el centro, y haz el lazo. Déjalos reposar en la nevera 30 minutos sin tapar: la piel se seca un poco y se manejan mejor. Cuécelos 20-30 segundos en el agua con bicarbonato hirviendo suave, escúrrelos, pon sal gruesa, haz un corte en la parte gruesa y hornea a 220 °C unos 12-15 minutos. Usa guantes y una espumadera: el agua con bicarbonato irrita la piel y no conviene usar ollas de aluminio.</p>
""",
        "faq": [
            ("¿Por qué los pretzels se bañan en bicarbonato?", "El baño alcalino hace que la superficie se tueste mucho en el horno y dé el color marrón oscuro y el sabor típicos. Las panaderías usan sosa diluida, pero en casa es más seguro el bicarbonato."),
            ("¿Cuánto bicarbonato se pone por litro de agua?", "Unos 60 g por litro. Si antes horneas el bicarbonato 1 hora a 120 °C, el efecto es más parecido al de la sosa."),
            ("¿Cuánto duran los pretzels caseros?", "Están mejor el mismo día. Al día siguiente se recuperan con unos minutos de horno, y se pueden congelar ya horneados."),
        ],
        "relacionadas": ["masa-bagels", "masa-pan-hamburguesa", "levadura-fresca-seca", "masa-pan-de-molde-cantidades"],
    },
    {
        "slug": "masa-pan-chapati",
        "titulo": "Calculadora de masa de chapatis",
        "titulo_seo": "Cantidades para chapatis caseros: harina integral, agua y sal según las unidades",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina integral (atta), el agua, la sal y el aceite para hacer chapatis caseros según cuántos quieres y su tamaño.",
        "palabras": ["chapati receta", "como hacer chapatis", "chapati cantidades", "masa chapati", "pan indio sin levadura", "roti casero", "harina atta chapati"],
        "intro": "Pon cuántos chapatis quieres y su tamaño. El chapati es un pan plano indio sin levadura, hecho con harina integral de trigo, agua y sal, que se cocina en una sartén muy caliente.",
        "campos": [
            {"id": "n", "etiqueta": "Número de chapatis", "valor": 10, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tamaño", "tipo": "opciones", "valor": "30",
             "opciones": [("20", "Pequeños (unos 15 cm)"), ("30", "Medianos (unos 18-20 cm)"), ("40", "Grandes (unos 22-24 cm)")]},
        ],
        "calculo": r"""
var n = Math.round(v.n), hp = +v.t;
if (!(n >= 1)) return "Pon cuántos chapatis quieres.";
if (!(hp > 0)) return "Elige el tamaño.";
var H = n * hp;
return [["Harina integral de trigo o atta (g)", H, "int"], ["Agua tibia (ml)", H * 0.65, "int"],
        ["Sal (g)", H * 0.01, "num"], ["Aceite o ghee para la masa (g, opcional)", H * 0.03, "num"],
        ["Harina por chapati (g)", hp, "int"], ["Bola de masa por chapati (g)", hp * 1.69, "int"],
        ["Harina extra para estirar (g)", n * 5, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La masa de chapati lleva unos <strong>65 ml de agua por cada 100 g de harina integral</strong>, un 1 % de sal y, si quieres, un 3 % de aceite o ghee para que queden más tiernos. Un chapati mediano sale de unos 30 g de harina, que con el agua dan una bola de unos 50 g.</p>
<code class="formula">harina = chapatis × harina por chapati (20, 30 o 40 g)<br>agua = harina × 0,65<br>sal = harina × 0,01 · aceite = harina × 0,03</code>
<h2>Ejemplo</h2>
<p>Para 10 chapatis medianos: <strong>300 g de harina integral, 195 ml de agua tibia y 3 g de sal</strong>, con 9 g de aceite si lo usas.</p>
<h2>Consejos</h2>
<p>La harina atta india es integral y muy fina; con harina integral normal la masa absorbe algo menos de agua, así que añádela poco a poco. Amasa 5-8 minutos hasta que quede suave y déjala reposar tapada 20-30 minutos. Haz bolas, estíralas muy finas con un poco de harina y cocínalas en una sartén muy caliente sin aceite: dales la vuelta cuando salgan burbujas y, para que se inflen, apriétalas un poco con un paño o ponlas unos segundos sobre la llama. Guárdalas tapadas con un paño para que no se sequen.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre chapati y naan?", "El chapati es integral, sin levadura y se hace en la sartén; el naan lleva harina blanca, levadura y yogur y tradicionalmente se hace en horno tandoor."),
            ("¿Se puede hacer chapati con harina normal?", "Sí, pero quedan más blancos y menos sabrosos. Una mezcla mitad integral y mitad normal funciona bien."),
            ("¿Por qué no se inflan mis chapatis?", "Suele ser porque la sartén no está bastante caliente, la masa está seca o están estirados de forma irregular."),
        ],
        "relacionadas": ["masa-pan-naan", "masa-pan-pita", "masa-tortillas-trigo", "hidratacion-masa-pan"],
    },
    {
        "slug": "masa-pan-de-leche-bollos",
        "titulo": "Calculadora de bollos de pan de leche",
        "titulo_seo": "Ingredientes para bollos de pan de leche caseros según las unidades",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, el huevo, el azúcar, la mantequilla y la levadura para hacer bollos de pan de leche según cuántos y de qué tamaño.",
        "palabras": ["pan de leche receta", "bollos de leche caseros", "pan de leche cantidades", "bollitos de leche", "pan de leche esponjoso", "masa pan de leche", "suizos caseros"],
        "intro": "Pon cuántos bollos quieres y de qué tamaño. Son bollos tiernos y algo dulces, para desayunos, meriendas o bocadillos pequeños.",
        "campos": [
            {"id": "n", "etiqueta": "Número de bollos", "valor": 12, "paso": 1, "min": 1},
            {"id": "p", "etiqueta": "Tamaño de cada bollo", "tipo": "opciones", "valor": "60",
             "opciones": [("40", "Pequeños (40 g de masa)"), ("60", "Medianos (60 g de masa)"), ("80", "Grandes (80 g de masa)")]},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n), p = +v.p;
if (!(n >= 1)) return "Pon cuántos bollos quieres.";
if (!(p > 0)) return "Elige el tamaño.";
var H = n * p / 1.87;
var lv = v.lev === "fresca" ? 0.042 : 0.014;
return [["Harina de fuerza (g)", H, "int"], ["Leche tibia (ml)", H * 0.5, "int"], ["Huevos para la masa (unidades)", H * 0.1 / 50, "num"],
        ["Azúcar (g)", H * 0.12, "int"], ["Mantequilla blanda (g)", H * 0.12, "int"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", H * lv, "num"], ["Sal (g)", H * 0.016, "num"],
        ["Masa total (g)", n * p, "int"], ["Huevo para pintar (unidades)", Math.max(1, Math.ceil(n / 20)), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta se basa en porcentajes sobre la harina: por cada 100 g de harina de fuerza, <strong>50 ml de leche, 10 g de huevo (1 huevo por cada 500 g), 12 g de azúcar, 12 g de mantequilla</strong>, 1,6 g de sal y 1,4 g de levadura seca (o 4,2 g de fresca). Con todo, cada 100 g de harina dan unos 187 g de masa.</p>
<code class="formula">masa total = bollos × peso de cada bollo<br>harina = masa total ÷ 1,87<br>cada ingrediente = harina × su porcentaje</code>
<h2>Ejemplo</h2>
<p>Para 12 bollos medianos de 60 g hacen falta 720 g de masa: <strong>385 g de harina, 193 ml de leche, 46 g de azúcar y 46 g de mantequilla</strong>, con algo menos de un huevo, 5,4 g de levadura seca y 6 g de sal.</p>
<h2>Consejos</h2>
<p>Mezcla la harina, la leche, el huevo, el azúcar y la levadura, amasa unos minutos, añade la sal y después la mantequilla blanda poco a poco. Amasa hasta que la masa esté lisa y elástica, déjala doblar de volumen (1-2 horas), divídela en bolas iguales y ponlas en la bandeja. Déjalas subir otra vez, píntalas con huevo batido y hornéalas a 180 °C unos 12-15 minutos, hasta que estén doradas. Si quieres hacer suizos, pon azúcar humedecido por encima antes de hornear.</p>
""",
        "faq": [
            ("¿Por qué mi pan de leche sale duro?", "Suele ser por pasarse de horno o por poca fermentación. Sácalos en cuanto se doren y tápalos con un paño mientras se enfrían."),
            ("¿Se puede hacer pan de leche sin huevo?", "Sí: sustituye el huevo por la misma cantidad de leche. Quedarán algo menos esponjosos y amarillos."),
            ("¿Cómo se conservan los bollos de leche?", "En una bolsa cerrada aguantan 2 o 3 días tiernos. También se congelan bien, ya horneados."),
        ],
        "relacionadas": ["masa-brioche", "masa-pan-hamburguesa", "levadura-fresca-seca", "masa-pan-de-molde-cantidades"],
    },
    {
        "slug": "masa-pan-cristal",
        "titulo": "Calculadora de pan de cristal casero",
        "titulo_seo": "Ingredientes e hidratación para pan de cristal casero según los panes",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua, la sal, la levadura y el aceite para hacer pan de cristal en casa según cuántos panes quieres y la hidratación.",
        "palabras": ["pan de cristal receta", "pan de cristal casero", "hidratacion pan de cristal", "pan de cristal cantidades", "pan cristal masa", "pan de cristal 100 hidratacion"],
        "intro": "Pon cuántos panes quieres, lo que pesa cada uno al formarlo y la hidratación. El pan de cristal es un pan de masa muy húmeda, con una corteza finísima y una miga llena de alveolos.",
        "campos": [
            {"id": "n", "etiqueta": "Número de panes", "valor": 2, "paso": 1, "min": 1},
            {"id": "p", "etiqueta": "Peso de masa de cada pan", "valor": 400, "paso": "any", "min": 50, "unidad": "g"},
            {"id": "h", "etiqueta": "Hidratación", "tipo": "opciones", "valor": "100",
             "opciones": [("90", "90 % (más fácil de manejar)"), ("100", "100 % (la habitual)"), ("110", "110 % (más alveolos, más difícil)")]},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n), p = +v.p, h = +v.h / 100;
if (!(n >= 1 && p > 0)) return "Pon cuántos panes quieres y lo que pesa cada uno.";
if (!(h > 0)) return "Elige la hidratación.";
var lv = v.lev === "fresca" ? 0.012 : 0.004;
var H = n * p / (1 + h + 0.02 + 0.02 + lv);
return [["Harina de fuerza (g)", H, "int"], ["Agua fría (ml)", H * h, "int"], ["Sal (g)", H * 0.02, "num"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", H * lv, "num"], ["Aceite de oliva (g)", H * 0.02, "num"],
        ["Agua que se reserva para añadir poco a poco (ml)", H * Math.max(0, h - 0.75), "int"], ["Masa total (g)", n * p, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En panadería todo se da en porcentaje sobre la harina. El pan de cristal lleva <strong>tanta agua como harina o más (90-110 %)</strong>, un 2 % de sal, un 2 % de aceite de oliva y muy poca levadura: un 0,4 % de seca o un 1,2 % de fresca, porque fermenta muchas horas en la nevera.</p>
<code class="formula">harina = masa total ÷ (1 + hidratación + sal + aceite + levadura)<br>agua = harina × hidratación</code>
<h2>Ejemplo</h2>
<p>Para 2 panes de 400 g al 100 % con levadura seca hacen falta 800 g de masa: <strong>391 g de harina de fuerza, 391 ml de agua, 7,8 g de sal</strong>, 1,6 g de levadura seca y 7,8 g de aceite.</p>
<h2>Consejos</h2>
<p>Usa harina de fuerza con mucha proteína (W 300 o más, unos 13-14 %): una harina floja no aguanta tanta agua. Mezcla la harina con el 75 % del agua y la levadura, amasa hasta que la masa empiece a despegarse y añade el resto del agua poco a poco, la sal y al final el aceite. Haz varias tandas de pliegues cada 30 minutos con las manos mojadas y deja la masa en la nevera 12-24 horas. Vuélcala con cuidado sobre mucha harina o sémola, córtala en piezas sin desgasificarla y hornéala a 250 °C con vapor unos 20-25 minutos.</p>
""",
        "faq": [
            ("¿Qué hidratación tiene el pan de cristal?", "Entre el 90 y el 110 %: lleva tanta agua como harina o más. Es una de las masas más húmedas que se hacen en panadería."),
            ("¿Qué harina usar para pan de cristal?", "Una harina de fuerza con mucha proteína, de W 300 o más. Con harina normal la masa queda líquida y no se forma."),
            ("¿Por qué el pan de cristal lleva tan poca levadura?", "Porque fermenta lentamente durante muchas horas en frío. Así gana sabor y una miga con alveolos grandes."),
        ],
        "relacionadas": ["hidratacion-masa-pan", "masa-pan-chapata", "fermentacion-masa-tiempo", "masa-focaccia-bandeja"],
    },
    {
        "slug": "masa-ensaimada",
        "titulo": "Calculadora de masa de ensaimadas caseras",
        "titulo_seo": "Ingredientes para ensaimadas caseras según el tamaño y las unidades",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el agua, los huevos, el azúcar, la levadura y la manteca (saïm) para hacer ensaimadas caseras según cuántas y de qué tamaño.",
        "palabras": ["ensaimada receta", "ensaimadas caseras", "ensaimada mallorquina cantidades", "masa ensaimada", "como hacer ensaimadas", "saim ensaimada", "ensaimada grande receta"],
        "intro": "Pon cuántas ensaimadas quieres y de qué tamaño. La ensaimada es el dulce típico de Mallorca: una masa fina untada con manteca de cerdo (saïm), enrollada en espiral y espolvoreada con azúcar glas.",
        "campos": [
            {"id": "n", "etiqueta": "Número de ensaimadas", "valor": 8, "paso": 1, "min": 1},
            {"id": "p", "etiqueta": "Tamaño", "tipo": "opciones", "valor": "70",
             "opciones": [("70", "Individuales (70 g de masa)"), ("250", "Medianas, para 3-4 personas (250 g)"), ("500", "Grandes, para 6-8 personas (500 g)")]},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Levadura fresca de panadería"), ("seca", "Levadura seca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n), p = +v.p;
if (!(n >= 1)) return "Pon cuántas ensaimadas quieres.";
if (!(p > 0)) return "Elige el tamaño.";
var M = n * p, H = M / 1.825, lv = v.lev === "seca" ? 0.015 : 0.045;
return [["Harina de fuerza (g)", H, "int"], ["Agua tibia (ml)", H * 0.4, "int"], ["Huevos (unidades)", H * 0.2 / 50, "num"],
        ["Azúcar (g)", H * 0.2, "int"], [v.lev === "seca" ? "Levadura seca (g)" : "Levadura fresca (g)", H * lv, "num"],
        ["Sal (g)", H * 0.01, "num"], ["Manteca de cerdo (saïm) para untar (g)", H * 0.25, "int"],
        ["Azúcar glas para espolvorear (g)", M * 0.05, "int"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los ingredientes se dan en porcentaje sobre la harina: por cada 100 g de harina de fuerza, <strong>40 ml de agua, 20 g de huevo, 20 g de azúcar</strong>, 1 g de sal y 4,5 g de levadura fresca (o 1,5 g de seca). Cada 100 g de harina dan unos 182 g de masa. Aparte, para untar la masa estirada hacen falta unos 25 g de manteca de cerdo por cada 100 g de harina.</p>
<code class="formula">masa total = ensaimadas × peso de cada una<br>harina = masa total ÷ 1,825<br>saïm = harina × 0,25 · azúcar glas = masa × 0,05</code>
<h2>Ejemplo</h2>
<p>Para 8 ensaimadas individuales hacen falta 560 g de masa: <strong>307 g de harina, 123 ml de agua, algo más de 1 huevo y 61 g de azúcar</strong>, con 14 g de levadura fresca, 3 g de sal y 77 g de saïm para untar.</p>
<h2>Consejos</h2>
<p>Amasa hasta que la masa quede fina y elástica, haz bolas y déjalas reposar tapadas. Unta la mesa y las manos con manteca y estira cada bola hasta que quede casi transparente; úntala con saïm blando, enróllala como un cordón, déjala reposar y enróllala en espiral, dejando espacio entre vuelta y vuelta. Lo más importante es la fermentación final: tiene que triplicar su volumen, lo que en casa puede tardar de 8 a 12 horas. Hornea a 180 °C unos 12-15 minutos las pequeñas y 20-25 las grandes, y espolvorea con azúcar glas cuando estén frías.</p>
""",
        "faq": [
            ("¿Se puede hacer ensaimada con mantequilla en vez de manteca?", "Se puede, pero el resultado es distinto: más parecido a un bollo hojaldrado. La ensaimada tradicional y la de la IGP Ensaïmada de Mallorca se hacen con saïm, manteca de cerdo."),
            ("¿Por qué mi ensaimada no sube?", "Casi siempre por falta de tiempo o de calor en la última fermentación. Necesita varias horas en un sitio templado, sin corrientes."),
            ("¿Cuánto dura una ensaimada casera?", "Está mejor el mismo día o el siguiente, guardada en una caja o bolsa grande para que no se aplaste."),
        ],
        "relacionadas": ["masa-brioche", "masa-croissant-hojaldre", "levadura-fresca-seca", "roscon-de-reyes-masa"],
    },
    {
        "slug": "masa-panettone",
        "titulo": "Calculadora de masa de panettone casero según el molde",
        "titulo_seo": "Ingredientes para un panettone casero según el tamaño del molde",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, los huevos, las yemas, la mantequilla, el azúcar, la levadura y la fruta para hacer un panettone casero según el molde.",
        "palabras": ["panettone casero", "panettone receta cantidades", "masa panettone", "panettone molde 500 g", "panettone 1 kg receta", "panetone casero", "pan dulce navidad"],
        "intro": "Elige el molde de papel y cuántos panettones quieres. Los moldes se venden por el peso del panettone ya horneado (500 g, 750 g, 1 kg). Es una versión casera con levadura de panadería; el tradicional se hace con masa madre.",
        "campos": [
            {"id": "m", "etiqueta": "Molde", "tipo": "opciones", "valor": "750",
             "opciones": [("100", "Mini (100 g)"), ("500", "500 g"), ("750", "750 g"), ("1000", "1 kg")]},
            {"id": "n", "etiqueta": "Número de panettones", "valor": 1, "paso": 1, "min": 1},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n), mo = +v.m;
if (!(n >= 1)) return "Pon cuántos panettones quieres.";
if (!(mo > 0)) return "Elige el molde.";
var lv = v.lev === "fresca" ? 0.06 : 0.02;
var M = n * mo * 1.1, H = M / 2.608;
return [["Harina de fuerza (g)", H, "int"], ["Leche (ml)", H * 0.2, "int"], ["Huevos enteros (unidades)", H * 0.2 / 50, "num"],
        ["Yemas (unidades)", H * 0.2 / 18, "num"], ["Azúcar (g)", H * 0.25, "int"], ["Mantequilla (g)", H * 0.3, "int"],
        ["Miel (g)", H * 0.03, "int"], [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", H * lv, "num"],
        ["Sal (g)", H * 0.008, "num"], ["Pasas (g)", H * 0.25, "int"], ["Naranja y limón confitados (g)", H * 0.15, "int"],
        ["Masa en cada molde (g)", mo * 1.1, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En cada molde se pone un 10 % más de masa que el peso que indica, porque el panettone pierde agua al hornearse. Los ingredientes van en porcentaje sobre la harina: por cada 100 g de harina de fuerza, <strong>20 ml de leche, 20 g de huevo entero, 20 g de yema, 25 g de azúcar y 30 g de mantequilla</strong>, con 3 g de miel, 0,8 g de sal y 2 g de levadura seca (o 6 g de fresca), y 40 g de fruta: 25 g de pasas y 15 g de cítricos confitados.</p>
<code class="formula">masa = molde × 1,1 × panettones<br>harina = masa ÷ 2,608<br>cada ingrediente = harina × su porcentaje</code>
<h2>Ejemplo</h2>
<p>Para un panettone de 750 g hacen falta 825 g de masa: <strong>316 g de harina, 63 ml de leche, algo más de 1 huevo y 3 o 4 yemas, 79 g de azúcar y 95 g de mantequilla</strong>, con 79 g de pasas y 47 g de fruta confitada.</p>
<h2>Consejos</h2>
<p>Usa una harina de mucha fuerza (W 350 o más). Amasa la harina con la leche, los huevos, las yemas y la levadura, añade el azúcar poco a poco y, cuando la masa esté elástica, la mantequilla blanda en varias veces. Aromatiza con vainilla y ralladura de naranja y limón, y añade la fruta al final, a mano. Deja doblar la masa, bolea, mete en el molde y deja que suba hasta casi el borde. Hornea a 170 °C (unos 30 minutos el de 500 g y 45-50 el de 1 kg, hasta 92-94 °C en el centro) y, nada más sacarlo, cuélgalo boca abajo atravesado con dos brochetas hasta que se enfríe, para que no se hunda.</p>
""",
        "faq": [
            ("¿Por qué el panettone se cuelga boca abajo?", "Porque su miga es tan tierna y rica en grasa que, recién horneado, se hundiría por su propio peso. Colgado boca abajo se enfría sin perder altura."),
            ("¿Cuánta masa lleva un molde de panettone de 1 kg?", "Unos 1.100 g de masa: un 10 % más que el peso del molde, porque se pierde agua en el horno."),
            ("¿Se puede hacer panettone sin masa madre?", "Sí, con levadura de panadería como en esta receta. Sale bueno, aunque menos aromático y se seca antes que el tradicional de masa madre."),
        ],
        "relacionadas": ["masa-brioche", "roscon-de-reyes-masa", "levadura-fresca-seca", "fermentacion-masa-tiempo"],
    },
    {
        "slug": "masa-pan-centeno",
        "titulo": "Calculadora de pan de centeno según el porcentaje de centeno",
        "titulo_seo": "Ingredientes para pan de centeno casero: harina, agua y levadura según el % de centeno",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina de centeno y de trigo, el agua, la sal y la levadura para hacer pan de centeno según el peso del pan y el porcentaje de centeno.",
        "palabras": ["pan de centeno receta", "pan de centeno casero", "hidratacion pan centeno", "pan centeno 50 %", "pan 100 % centeno", "harina de centeno cantidades", "pan de centeno y trigo"],
        "intro": "Pon cuánto quieres que pese la masa y qué parte de la harina es de centeno. Cuanto más centeno, más agua admite la masa y más denso y sabroso queda el pan.",
        "campos": [
            {"id": "p", "etiqueta": "Peso total de la masa", "valor": 900, "paso": "any", "min": 100, "unidad": "g"},
            {"id": "c", "etiqueta": "Porcentaje de centeno en la harina", "valor": 50, "paso": 5, "min": 0, "max": 100, "unidad": "%"},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var p = +v.p, c = +v.c / 100;
if (!(p > 0)) return "Pon el peso de la masa.";
if (!(c >= 0 && c <= 1)) return "El porcentaje de centeno tiene que estar entre 0 y 100.";
var h = 0.65 + 0.15 * c, lv = v.lev === "fresca" ? 0.03 : 0.01;
var H = p / (1 + h + 0.02 + lv);
return [["Harina de centeno (g)", H * c, "int"], ["Harina de trigo (g)", H * (1 - c), "int"], ["Agua (ml)", H * h, "int"],
        ["Hidratación", h * 100, "pct"], ["Sal (g)", H * 0.02, "num"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", H * lv, "num"], ["Peso aproximado del pan horneado (g)", p * 0.85, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La harina de centeno absorbe mucha más agua que la de trigo. Por eso la hidratación sube con el porcentaje de centeno: se parte del <strong>65 % para un pan solo de trigo y se llega al 80 % para un pan 100 % de centeno</strong>. Se añade un 2 % de sal y un 1 % de levadura seca (o un 3 % de fresca) sobre el total de harina.</p>
<code class="formula">hidratación = 65 % + 15 % × proporción de centeno<br>harina total = masa ÷ (1 + hidratación + 0,02 + levadura)<br>centeno = harina total × % de centeno</code>
<h2>Ejemplo</h2>
<p>Para 900 g de masa al 50 % de centeno con levadura seca, la hidratación es del 72,5 %: <strong>257 g de harina de centeno, 257 g de harina de trigo y 372 ml de agua</strong>, con 10 g de sal y 5 g de levadura seca. El pan horneado pesará unos 765 g.</p>
<h2>Consejos</h2>
<p>El centeno casi no forma gluten: a partir del 50-60 % la masa es pegajosa, no se amasa como la de trigo y conviene hornearla en molde, con las manos o la espátula mojadas. Los panes con mucho centeno quedan mejor con masa madre, porque su acidez mejora la miga. Hornea a 230 °C los primeros 10 minutos y a 200 °C el resto (unos 40-50 minutos para un pan de 900 g) y espera al menos unas horas antes de cortarlo: la miga de centeno termina de asentarse al enfriarse.</p>
""",
        "faq": [
            ("¿Cuánta agua lleva el pan de centeno?", "Más que el de trigo: entre el 70 y el 80 % del peso de la harina según cuánto centeno lleve. La harina de centeno integral admite aún más."),
            ("¿Se puede hacer pan 100 % centeno con levadura?", "Sí, pero queda mejor con masa madre. Con levadura, hornéalo en molde y déjalo reposar un día antes de cortarlo."),
            ("¿Por qué mi pan de centeno sale pegajoso por dentro?", "Suele ser por falta de horno o por cortarlo demasiado pronto. El pan de centeno necesita enfriarse por completo."),
        ],
        "relacionadas": ["hidratacion-masa-pan", "masa-madre-proporciones", "masa-pan-de-molde-cantidades", "levadura-fresca-seca"],
    },
    {
        "slug": "masa-tortas-de-aceite",
        "titulo": "Calculadora de tortas de aceite caseras",
        "titulo_seo": "Ingredientes para tortas de aceite caseras según cuántas quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el aceite de oliva, el agua, el azúcar, el anís, el ajonjolí y la levadura para hacer tortas de aceite caseras según las unidades.",
        "palabras": ["tortas de aceite receta", "tortas de aceite caseras", "tortas de aceite cantidades", "torta de aceite sevillana", "como hacer tortas de aceite", "tortas de anis caseras"],
        "intro": "Pon cuántas tortas quieres. Son las tortas finas y crujientes de Andalucía, hechas con aceite de oliva, anís en grano y ajonjolí, con azúcar por encima. Cada torta lleva unos 40 g de masa.",
        "campos": [
            {"id": "n", "etiqueta": "Número de tortas", "valor": 12, "paso": 1, "min": 1},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "seca",
             "opciones": [("seca", "Levadura seca de panadería"), ("fresca", "Levadura fresca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántas tortas quieres.";
var M = n * 40, H = M / 1.85, lv = v.lev === "fresca" ? 0.03 : 0.01;
return [["Harina de trigo (g)", H, "int"], ["Aceite de oliva virgen extra (ml)", H * 0.3, "int"], ["Agua tibia (ml)", H * 0.4, "int"],
        ["Azúcar para la masa (g)", H * 0.1, "int"], ["Anís en grano o matalahúva (g)", H * 0.01, "num"], ["Ajonjolí o sésamo (g)", H * 0.02, "num"],
        [v.lev === "fresca" ? "Levadura fresca (g)" : "Levadura seca (g)", H * lv, "num"], ["Sal (g)", H * 0.01, "num"],
        ["Azúcar para espolvorear (g)", n * 3, "int"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada torta lleva unos 40 g de masa. La receta va en porcentaje sobre la harina: por cada 100 g de harina, <strong>30 ml de aceite de oliva, 40 ml de agua y 10 g de azúcar</strong>, con 1 g de anís en grano, 2 g de ajonjolí, 1 g de sal y 1 g de levadura seca (o 3 g de fresca). Cada 100 g de harina dan 185 g de masa. Por encima, unos 3 g de azúcar por torta.</p>
<code class="formula">masa = tortas × 40 g<br>harina = masa ÷ 1,85<br>cada ingrediente = harina × su porcentaje</code>
<h2>Ejemplo</h2>
<p>Para 12 tortas hacen falta 480 g de masa: <strong>259 g de harina, 78 ml de aceite, 104 ml de agua y 26 g de azúcar</strong>, con 2,6 g de anís, 5 g de ajonjolí y 2,6 g de levadura seca. Para espolvorear, 36 g de azúcar.</p>
<h2>Consejos</h2>
<p>Calienta el aceite con el anís en grano y una tira de piel de limón, déjalo enfriar y úsalo para la masa: así da mucho más aroma. Amasa, deja reposar la masa una hora y haz bolitas de 40 g. Estíralas muy finas, casi transparentes, sobre papel de horno con las manos untadas en aceite. Espolvorea con azúcar y hornea a 200 °C unos 10-12 minutos, hasta que estén doradas por los bordes. Se endurecen y quedan crujientes al enfriarse.</p>
""",
        "faq": [
            ("¿Qué aceite se usa para las tortas de aceite?", "Aceite de oliva virgen extra, que es el que les da el sabor. Si es muy intenso, puedes mezclarlo con un aceite de oliva suave."),
            ("¿Por qué mis tortas de aceite no quedan crujientes?", "Suele ser porque están demasiado gruesas o les falta horno. Tienen que quedar muy finas y doradas, y se terminan de endurecer al enfriarse."),
            ("¿Cuánto duran las tortas de aceite caseras?", "Guardadas en una lata o un tarro hermético, se mantienen crujientes una o dos semanas."),
        ],
        "relacionadas": ["galletas-caseras-cantidades", "levadura-fresca-seca", "masa-focaccia-bandeja", "polvorones-mantecados-cantidades"],
    },
    {
        "slug": "masa-coca-de-llardons",
        "titulo": "Calculadora de coca de llardons (chicharrones) según la bandeja",
        "titulo_seo": "Ingredientes para una coca de llardons o de chicharrones según el tamaño de la bandeja",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, los chicharrones, el azúcar, el huevo, la levadura y los piñones para una coca de llardons casera según el tamaño de la bandeja.",
        "palabras": ["coca de llardons receta", "coca de chicharrones", "coca de llardons casera", "coca sant joan llardons", "coca de llardons cantidades", "coca de chicharrones receta"],
        "intro": "Pon el largo y el ancho de la bandeja. La coca de llardons es la coca dulce con chicharrones, piñones y azúcar típica de Cataluña, sobre todo por Sant Joan y en Carnaval.",
        "campos": [
            {"id": "l", "etiqueta": "Largo de la bandeja", "valor": 35, "paso": "any", "min": 5, "unidad": "cm"},
            {"id": "a", "etiqueta": "Ancho de la bandeja", "valor": 25, "paso": "any", "min": 5, "unidad": "cm"},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Levadura fresca de panadería"), ("seca", "Levadura seca de panadería")]},
        ],
        "calculo": r"""
var l = +v.l, a = +v.a;
if (!(l > 0 && a > 0)) return "Pon el largo y el ancho de la bandeja.";
var S = l * a, M = S * 0.6, lv = v.lev === "seca" ? 0.016 : 0.05;
var H = M / (1.966 + lv);
return [["Harina de fuerza (g)", H, "int"], ["Chicharrones (llardons) picados (g)", H * 0.35, "int"], ["Azúcar para la masa (g)", H * 0.15, "int"],
        ["Huevos (unidades)", H * 0.1 / 50, "num"], ["Leche o agua tibia (ml)", H * 0.3, "int"], ["Anís dulce (ml)", H * 0.06, "int"],
        [v.lev === "seca" ? "Levadura seca (g)" : "Levadura fresca (g)", H * lv, "num"], ["Sal (g)", H * 0.006, "num"],
        ["Piñones para cubrir (g)", S * 0.057, "int"], ["Azúcar para cubrir (g)", S * 0.06, "int"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para una coca de un centímetro escaso de grosor se calculan unos <strong>0,6 g de masa por cada cm² de bandeja</strong>. La masa va en porcentaje sobre la harina: por cada 100 g de harina, 35 g de chicharrones, 15 g de azúcar, 10 g de huevo, 30 ml de leche o agua, 6 ml de anís, 0,6 g de sal y 5 g de levadura fresca (o 1,6 g de seca). Por encima, unos 5,7 g de piñones y 6 g de azúcar por cada 100 cm².</p>
<code class="formula">superficie = largo × ancho<br>masa = superficie × 0,6<br>harina = masa ÷ (1,966 + levadura)</code>
<h2>Ejemplo</h2>
<p>Una bandeja de 35 × 25 cm tiene 875 cm² y lleva 525 g de masa: <strong>260 g de harina, 91 g de chicharrones, 39 g de azúcar y medio huevo</strong>, con 78 ml de leche, 16 ml de anís y 13 g de levadura fresca. Para cubrir, 50 g de piñones y 53 g de azúcar.</p>
<h2>Consejos</h2>
<p>Pica los chicharrones finos y mézclalos con la masa al final del amasado. Deja subir la masa, estírala en la bandeja con las manos untadas de aceite y hunde los dedos para hacer hoyos. Pinta con huevo batido, cubre con los piñones y el azúcar, rocía con un poco de anís y deja que vuelva a subir media hora. Hornea a 190 °C unos 20-25 minutos, hasta que esté dorada.</p>
""",
        "faq": [
            ("¿Qué son los llardons?", "Son chicharrones: los trocitos crujientes que quedan al derretir la grasa del cerdo. Para la coca se usan picados finos."),
            ("¿Cuándo se come la coca de llardons?", "En Cataluña es típica del Jueves Lardero, al empezar el Carnaval, y también de la verbena de Sant Joan."),
            ("¿Se puede hacer la coca con hojaldre?", "Sí, hay una versión rápida con una lámina de hojaldre, chicharrones, piñones y azúcar, pero la tradicional es de masa con levadura."),
        ],
        "relacionadas": ["roscon-de-reyes-masa", "masa-focaccia-bandeja", "levadura-fresca-seca", "masa-ensaimada"],
    },
    {
        "slug": "masa-rosquillas-fritas",
        "titulo": "Calculadora de rosquillas fritas caseras",
        "titulo_seo": "Ingredientes para rosquillas fritas de anís según cuántas quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, los huevos, el azúcar, la leche, el aceite, el anís y la levadura química para hacer rosquillas fritas caseras según las unidades.",
        "palabras": ["rosquillas fritas receta", "rosquillas de anis", "rosquillas caseras cantidades", "rosquillas de la abuela", "rosquillas de semana santa", "como hacer rosquillas fritas"],
        "intro": "Pon cuántas rosquillas quieres. Son las rosquillas de toda la vida, de anís y limón, fritas en aceite y rebozadas en azúcar. Cada rosquilla lleva unos 30 g de masa.",
        "campos": [
            {"id": "n", "etiqueta": "Número de rosquillas", "valor": 30, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántas rosquillas quieres.";
var M = n * 30, H = M / 1.812, hv = H * 0.2 / 50;
return [["Harina de trigo (g)", H, "int"], ["Huevos (unidades)", hv, "num"], ["Azúcar (g)", H * 0.2, "int"],
        ["Leche (ml)", H * 0.2, "int"], ["Aceite de oliva suave o girasol para la masa (ml)", H * 0.15, "int"],
        ["Anís dulce (ml)", H * 0.03, "int"], ["Levadura química (g)", H * 0.032, "num"], ["Sobres de levadura química de 16 g", H * 0.032 / 16, "num"],
        ["Limones para rallar", Math.max(1, Math.round(hv / 2)), "int"], ["Azúcar para rebozar (g)", n * 4, "int"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada rosquilla lleva unos 30 g de masa. La receta va en porcentaje sobre la harina: por cada 100 g de harina, <strong>20 g de huevo, 20 g de azúcar, 20 ml de leche, 15 ml de aceite</strong>, 3 ml de anís y 3,2 g de levadura química. Es la proporción de la receta clásica de 500 g de harina, 2 huevos, 100 g de azúcar, 100 ml de leche, 75 ml de aceite y un sobre de levadura.</p>
<code class="formula">masa = rosquillas × 30 g<br>harina = masa ÷ 1,812<br>cada ingrediente = harina × su porcentaje</code>
<h2>Ejemplo</h2>
<p>Para 30 rosquillas hacen falta 900 g de masa: <strong>497 g de harina, 2 huevos, 99 g de azúcar, 99 ml de leche y 75 ml de aceite</strong>, con 15 ml de anís y un sobre de levadura química. Para rebozar, 120 g de azúcar.</p>
<h2>Consejos</h2>
<p>Bate los huevos con el azúcar, añade la leche, el aceite, el anís y la ralladura de limón, y después la harina tamizada con la levadura, poco a poco, hasta que la masa no se pegue a las manos. Déjala reposar media hora, haz bolitas, aplánalas y abre el agujero con el dedo. Fríelas en abundante aceite a fuego medio (unos 170 °C), dándoles la vuelta cuando suban, y rebózalas en azúcar todavía calientes, después de escurrirlas en papel absorbente. Con el aceite demasiado caliente se doran por fuera y quedan crudas por dentro.</p>
""",
        "faq": [
            ("¿Por qué mis rosquillas absorben mucho aceite?", "Porque el aceite está demasiado frío. Tiene que estar a unos 170 °C: cuando eches una rosquilla, debe subir a la superficie en pocos segundos."),
            ("¿Se pueden hacer rosquillas al horno?", "Sí, a 180 °C unos 15-20 minutos. Quedan más secas, parecidas a un bizcocho, y conviene pintarlas con huevo."),
            ("¿Cuánto duran las rosquillas caseras?", "Guardadas en una lata o un recipiente cerrado, unos 4 o 5 días."),
        ],
        "relacionadas": ["masa-donuts-caseros", "masa-bunuelos-cantidades", "cantidad-torrijas-personas", "masa-pestinos"],
    },
    {
        "slug": "masa-pestinos",
        "titulo": "Calculadora de pestiños caseros",
        "titulo_seo": "Ingredientes para pestiños caseros con miel o azúcar según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el aceite, el vino blanco, el anís en grano y la miel para hacer pestiños caseros según las unidades.",
        "palabras": ["pestiños receta", "pestiños caseros", "pestiños cantidades", "pestiños con miel", "pestiños de semana santa", "como hacer pestiños"],
        "intro": "Pon cuántos pestiños quieres y cómo los terminas. Son el dulce frito andaluz de Semana Santa y Navidad: masa de aceite y vino aromatizada con anís, frita y bañada en miel o rebozada en azúcar. Cada pestiño lleva unos 20 g de masa.",
        "campos": [
            {"id": "n", "etiqueta": "Número de pestiños", "valor": 40, "paso": 1, "min": 1},
            {"id": "fin", "etiqueta": "Cómo los terminas", "tipo": "opciones", "valor": "miel",
             "opciones": [("miel", "Bañados en miel"), ("azucar", "Rebozados en azúcar")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos pestiños quieres.";
var M = n * 20, H = M / 1.625;
var r = [["Harina de trigo (g)", H, "int"], ["Aceite de oliva para la masa (ml)", H * 0.3, "int"], ["Vino blanco (ml)", H * 0.3, "int"],
         ["Anís en grano o matalahúva (g)", H * 0.01, "num"], ["Ajonjolí o sésamo (g)", H * 0.01, "num"], ["Sal (g)", H * 0.005, "num"]];
if (v.fin === "azucar") r.push(["Azúcar para rebozar (g)", n * 4, "int"]);
else { r.push(["Miel para el baño (g)", n * 8, "int"]); r.push(["Agua para aligerar la miel (ml)", n * 2, "int"]); }
r.push(["Masa total (g)", M, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada pestiño lleva unos 20 g de masa. La masa va en porcentaje sobre la harina: por cada 100 g de harina, <strong>30 ml de aceite de oliva y 30 ml de vino blanco</strong>, 1 g de anís en grano, 1 g de ajonjolí y una pizca de sal. Para terminarlos, unos 8 g de miel (aligerada con 2 ml de agua) o 4 g de azúcar por pestiño.</p>
<code class="formula">masa = pestiños × 20 g<br>harina = masa ÷ 1,625<br>cada ingrediente = harina × su porcentaje</code>
<h2>Ejemplo</h2>
<p>Para 40 pestiños hacen falta 800 g de masa: <strong>492 g de harina, 148 ml de aceite y 148 ml de vino blanco</strong>, con 5 g de anís y 5 g de ajonjolí. Para bañarlos, 320 g de miel con 80 ml de agua.</p>
<h2>Consejos</h2>
<p>Fríe en el aceite de la masa una cáscara de naranja o limón y el anís en grano, retira la cáscara y deja templar el aceite antes de mezclarlo con la harina, el vino y la sal. Amasa hasta que quede una masa lisa, déjala reposar una hora y estírala muy fina. Corta cuadrados de unos 8 cm y une dos puntas opuestas en el centro. Fríelos en abundante aceite de oliva a fuego medio hasta que estén dorados, escúrrelos y báñalos en la miel caliente aligerada con agua, o rebózalos en azúcar.</p>
""",
        "faq": [
            ("¿Qué vino se usa para los pestiños?", "Vino blanco, mejor seco o un fino. Algunas recetas usan mitad vino y mitad zumo de naranja."),
            ("¿Por qué mis pestiños salen duros?", "Suele ser por estirar la masa demasiado gruesa o por freírlos con el aceite poco caliente, que tarda en dorarlos y los seca."),
            ("¿Cuánto duran los pestiños caseros?", "Los de azúcar aguantan una o dos semanas en una lata; los de miel, unos días, porque se van reblandeciendo."),
        ],
        "relacionadas": ["masa-rosquillas-fritas", "masa-bunuelos-cantidades", "masa-tortas-de-aceite", "cantidad-torrijas-personas"],
    },
    {
        "slug": "masa-carquinyolis",
        "titulo": "Calculadora de carquiñoles caseros con almendra",
        "titulo_seo": "Ingredientes para carquiñoles (carquinyolis) caseros según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el azúcar, los huevos, la almendra y la levadura química para hacer carquiñoles o carquinyolis caseros según las unidades.",
        "palabras": ["carquiñoles receta", "carquinyolis receta", "carquiñoles caseros", "carquiñoles de almendra", "carquinyolis cantidades", "como hacer carquiñoles"],
        "intro": "Pon cuántos carquiñoles quieres. Son las galletas secas y crujientes de almendra entera de Cataluña, Aragón y Valencia, que se hornean dos veces: primero en barra y luego en rodajas. Cada carquiñol lleva unos 15 g de masa.",
        "campos": [
            {"id": "n", "etiqueta": "Número de carquiñoles", "valor": 40, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos carquiñoles quieres.";
var M = n * 15, H = M / 2.236;
return [["Harina de trigo (g)", H, "int"], ["Azúcar (g)", H * 0.5, "int"], ["Huevos para la masa (unidades)", H * 0.3 / 50, "num"],
        ["Almendra cruda entera con piel (g)", H * 0.4, "int"], ["Levadura química (g)", H * 0.032, "num"], ["Sal (g)", H * 0.004, "num"],
        ["Huevos para pintar (unidades)", Math.max(1, Math.round(n / 50)), "int"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada carquiñol lleva unos 15 g de masa. La receta va en porcentaje sobre la harina: por cada 100 g de harina, <strong>50 g de azúcar, 30 g de huevo y 40 g de almendra entera</strong>, con 3,2 g de levadura química y una pizca de sal. Es la proporción de la receta clásica de 500 g de harina, 250 g de azúcar, 3 huevos, 200 g de almendra y un sobre de levadura. Un huevo pesa unos 50 g sin cáscara.</p>
<code class="formula">masa = carquiñoles × 15 g<br>harina = masa ÷ 2,236<br>cada ingrediente = harina × su porcentaje</code>
<h2>Ejemplo</h2>
<p>Para 40 carquiñoles hacen falta 600 g de masa: <strong>268 g de harina, 134 g de azúcar, 1,6 huevos y 107 g de almendra</strong>, con 8,6 g de levadura química. Aparte, un huevo batido para pintar las barras.</p>
<h2>Consejos</h2>
<p>Mezcla la harina con la levadura, el azúcar, la sal y ralladura de limón, añade los huevos batidos y, al final, las almendras enteras. Forma barras de unos 4 cm de ancho y 2 de alto, píntalas con huevo y hornéalas a 180 °C unos 20 minutos. Sácalas, córtalas en rodajas de 1 cm en caliente con un cuchillo de sierra y vuelve a hornearlas unos 10 minutos, hasta que estén secas y doradas.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre carquiñoles y cantuccini?", "Son casi iguales: galletas de almendra horneadas dos veces. Los cantuccini italianos suelen llevar algo de mantequilla o anís; los carquiñoles clásicos solo harina, azúcar, huevo y almendra."),
            ("¿Por qué los carquiñoles se cortan en caliente?", "Porque al enfriarse la barra se endurece y se rompe al cortarla. Recién salida del horno se corta limpia."),
            ("¿Cuánto duran los carquiñoles?", "Al estar muy secos, guardados en una lata o un tarro hermético aguantan semanas crujientes."),
        ],
        "relacionadas": ["galletas-caseras-cantidades", "masa-tortas-de-aceite", "polvorones-mantecados-cantidades", "mazapan-casero-cantidades"],
    },
    {
        "slug": "masa-filloas",
        "titulo": "Calculadora de masa de filloas gallegas según las personas",
        "titulo_seo": "Ingredientes para filloas gallegas según las personas: harina, huevos y leche",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, los huevos, la leche o el caldo y el azúcar para hacer filloas gallegas según las personas y las filloas que come cada una.",
        "palabras": ["filloas receta", "masa de filloas", "filloas gallegas cantidades", "filloas de leche", "filloas de caldo", "como hacer filloas"],
        "intro": "Pon cuántas personas sois, cuántas filloas come cada una y con qué líquido las haces. Las filloas son las tortitas finas de Galicia, parecidas a las crepes, típicas del Entroido. Cada filloa de una sartén de 20-22 cm lleva unos 50 g de masa.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "f", "etiqueta": "Filloas por persona", "valor": 4, "paso": 1, "min": 1},
            {"id": "liq", "etiqueta": "Líquido de la masa", "tipo": "opciones", "valor": "leche",
             "opciones": [("leche", "Leche"), ("mitad", "Mitad leche y mitad agua"), ("caldo", "Caldo de cocido (filloas de caldo)")]},
            {"id": "tipo", "etiqueta": "Cómo las vas a comer", "tipo": "opciones", "valor": "dulce",
             "opciones": [("dulce", "Dulces, con azúcar o miel"), ("salada", "Saladas o rellenas")]},
        ],
        "calculo": r"""
var p = Math.round(v.p), f = Math.round(v.f);
if (!(p >= 1 && f >= 1)) return "Pon las personas y las filloas por persona.";
var n = p * f, L = n * 25;
var r = [["Filloas", n, "int"], ["Harina de trigo (g)", n * 12.5, "int"], ["Huevos (unidades)", n * 0.2, "num"]];
if (v.liq === "caldo") r.push(["Caldo de cocido desgrasado (ml)", L, "int"]);
else if (v.liq === "mitad") { r.push(["Leche (ml)", L / 2, "int"]); r.push(["Agua (ml)", L / 2, "int"]); }
else r.push(["Leche (ml)", L, "int"]);
r.push(["Sal (g)", n * 0.1, "num"]);
if (v.tipo === "dulce") r.push(["Azúcar para la masa (g)", n * 2.5, "int"]);
r.push(["Unto o mantequilla para la sartén (g)", n, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta clásica de 250 g de harina, 4 huevos y medio litro de leche da unas 20 filloas en una sartén de 20-22 cm. Por cada filloa salen <strong>12,5 g de harina, 0,2 huevos y 25 ml de líquido</strong>, con una pizca de sal. Para las dulces se añaden unos 2,5 g de azúcar por filloa, y para engrasar la sartén, alrededor de 1 g de unto o mantequilla por filloa.</p>
<code class="formula">filloas = personas × filloas por persona<br>harina = filloas × 12,5 g<br>líquido = filloas × 25 ml</code>
<h2>Ejemplo</h2>
<p>Para 4 personas a 4 filloas cada una salen 16 filloas: <strong>200 g de harina, 3,2 huevos y 400 ml de leche</strong>, con 1,6 g de sal y 40 g de azúcar si son dulces. Para la sartén, unos 16 g de unto o mantequilla.</p>
<h2>Consejos</h2>
<p>Bate los huevos con la leche y la sal, añade la harina poco a poco hasta que no queden grumos y deja reposar la masa al menos media hora en la nevera: tiene que quedar muy líquida, como una nata ligera. Engrasa la sartén bien caliente con un trozo de unto o tocino pinchado en un tenedor, echa un cucharón pequeño, gira la sartén para que cubra todo el fondo y dale la vuelta cuando se despegue sola por los bordes. Las de caldo se hacen igual, con el caldo del cocido ya frío y sin grasa.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre filloas y crepes?", "Son muy parecidas. Las filloas suelen ser más finas, se hacen con unto o tocino en lugar de mantequilla y pueden llevar caldo de cocido o agua en lugar de leche."),
            ("¿Por qué se rompen mis filloas?", "Suele ser porque la sartén no está bastante caliente o engrasada, o porque la masa no ha reposado. También ayuda no darles la vuelta hasta que se despeguen solas."),
            ("¿Con qué se comen las filloas?", "Las dulces, con azúcar, miel o crema pastelera; las de caldo o saladas, solas o rellenas de marisco, verduras o carne."),
        ],
        "relacionadas": ["masa-crepes-cantidades", "masa-tortitas-pancakes", "cantidad-torrijas-personas", "masa-bunuelos-cantidades"],
    },
    {
        "slug": "leche-frita-cantidades",
        "titulo": "Calculadora de leche frita según las raciones",
        "titulo_seo": "Ingredientes para leche frita casera según las raciones y el tamaño del molde",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la leche, la maicena, el azúcar, las yemas y el rebozado para hacer leche frita casera según las raciones, con el tamaño de la fuente.",
        "palabras": ["leche frita receta", "leche frita cantidades", "leche frita casera", "leche frita con maicena", "leche frita para 6", "como hacer leche frita"],
        "intro": "Pon cuántas raciones quieres. La leche frita es el postre de crema espesa de leche, cortada en cuadrados, rebozada, frita y pasada por azúcar y canela. Cada ración son 3 o 4 cuadrados.",
        "campos": [
            {"id": "r", "etiqueta": "Raciones", "valor": 6, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var r = Math.round(v.r);
if (!(r >= 1)) return "Pon cuántas raciones quieres.";
var area = r * 400 / 6;
return [["Leche entera (ml)", r * 1000 / 6, "int"], ["Maicena (g)", r * 100 / 6, "int"], ["Azúcar para la crema (g)", r * 25, "int"],
        ["Yemas de huevo (unidades)", r * 4 / 6, "num"], ["Mantequilla (g)", r * 5, "int"],
        ["Harina para rebozar (g)", r * 15, "int"], ["Huevos para rebozar (unidades)", r / 3, "num"],
        ["Azúcar para el rebozado final (g)", r * 10, "int"], ["Canela molida (g)", r * 0.5, "num"],
        ["Fuente cuadrada de lado (cm)", Math.sqrt(area), "num"], ["Superficie de la fuente (cm²)", area, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de la receta clásica para 6 raciones: <strong>1 litro de leche, 100 g de maicena, 150 g de azúcar, 4 yemas y 30 g de mantequilla</strong>, con piel de limón y una rama de canela para infusionar. Para rebozar, 90 g de harina y 2 huevos, y para terminar, 60 g de azúcar con 3 g de canela. Todo se multiplica por las raciones que quieres.</p>
<p>La fuente se calcula para que la crema quede de 2,5 a 3 cm de grosor: unos 67 cm² por ración. Para 6 raciones, una fuente de 20 × 20 cm.</p>
<code class="formula">cada ingrediente = cantidad para 6 × raciones ÷ 6<br>superficie de la fuente = raciones × 67 cm²</code>
<h2>Ejemplo</h2>
<p>Para 6 raciones: <strong>1.000 ml de leche, 100 g de maicena, 150 g de azúcar, 4 yemas y 30 g de mantequilla</strong>. Para rebozar, 90 g de harina y 2 huevos; para terminar, 60 g de azúcar y 3 g de canela. La crema cabe en una fuente de 20 × 20 cm.</p>
<h2>Consejos</h2>
<p>Infusiona la leche con la piel de limón y la canela. Disuelve la maicena en un vaso de leche fría con las yemas y el azúcar, y añádelo a la leche caliente sin dejar de remover hasta que espese mucho, unos 8-10 minutos a fuego medio. Viértela en la fuente untada de mantequilla, tapa con film a piel y deja enfriar al menos 4 horas en la nevera. Corta cuadrados, pásalos por harina y huevo, fríelos en aceite bien caliente y rebózalos en azúcar con canela.</p>
""",
        "faq": [
            ("¿Por qué se me deshace la leche frita al freírla?", "Casi siempre porque la crema no estaba bastante espesa o fría. Tiene que cocer hasta que se despegue de las paredes del cazo y enfriarse varias horas, mejor de un día para otro."),
            ("¿Se puede hacer leche frita con harina en vez de maicena?", "Sí, muchas recetas mezclan harina y maicena. Con solo harina queda algo más pastosa y necesita cocer un poco más para que no sepa a crudo."),
            ("¿Se puede hacer leche frita sin freír?", "Puedes dorarla en la freidora de aire o al horno después de rebozarla con pan rallado, pero la textura crujiente de la fritura no es la misma."),
        ],
        "relacionadas": ["cantidad-crema-catalana-natillas", "cantidad-torrijas-personas", "flan-casero-cantidades", "cantidad-arroz-con-leche"],
    },
    {
        "slug": "masa-alfajores",
        "titulo": "Calculadora de alfajores de maicena caseros",
        "titulo_seo": "Ingredientes para alfajores de maicena con dulce de leche según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la maicena, la harina, la mantequilla, el azúcar, las yemas, el dulce de leche y el coco para hacer alfajores de maicena según las unidades.",
        "palabras": ["alfajores de maicena receta", "alfajores caseros", "alfajores de maicena cantidades", "receta alfajores argentinos", "alfajores con dulce de leche", "como hacer alfajores de maicena"],
        "intro": "Pon cuántos alfajores quieres y de qué tamaño. Son los alfajores de maicena de Argentina, Uruguay y Chile: dos tapitas que se deshacen en la boca, unidas con dulce de leche y con el borde pasado por coco rallado.",
        "campos": [
            {"id": "n", "etiqueta": "Número de alfajores", "valor": 30, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tamaño", "tipo": "opciones", "valor": "m",
             "opciones": [("p", "Pequeños (tapitas de 4 cm)"), ("m", "Medianos (tapitas de 5-6 cm)"), ("g", "Grandes (tapitas de 7-8 cm)")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos alfajores quieres.";
var tapa = {p: 8, m: 12, g: 18}[v.t] || 12, dl = {p: 10, m: 15, g: 22}[v.t] || 15;
var M = n * 2 * tapa, k = M / 943;
return [["Maicena (g)", 300 * k, "int"], ["Harina de trigo (g)", 200 * k, "int"], ["Mantequilla blanda (g)", 200 * k, "int"],
        ["Azúcar glas (g)", 150 * k, "int"], ["Yemas de huevo (unidades)", 3 * k, "num"], ["Coñac o licor (ml)", 15 * k, "num"],
        ["Esencia de vainilla (ml)", 5 * k, "num"], ["Bicarbonato (g)", 5 * k, "num"], ["Levadura química (g)", 8 * k, "num"],
        ["Dulce de leche repostero (g)", n * dl, "int"], ["Coco rallado para el borde (g)", n * (tapa / 6), "int"],
        ["Tapitas", n * 2, "int"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de una receta clásica que da unos 943 g de masa: <strong>300 g de maicena, 200 g de harina, 200 g de mantequilla, 150 g de azúcar glas y 3 yemas</strong>, con 15 ml de coñac, 5 ml de vainilla, 5 g de bicarbonato y 8 g de levadura química. Cada alfajor lleva dos tapitas de 8, 12 o 18 g de masa según el tamaño, y entre 10 y 22 g de dulce de leche.</p>
<code class="formula">masa = alfajores × 2 × peso de la tapita<br>cada ingrediente = cantidad de la receta × masa ÷ 943</code>
<h2>Ejemplo</h2>
<p>Para 30 alfajores medianos hacen falta 60 tapitas de 12 g, 720 g de masa: <strong>229 g de maicena, 153 g de harina, 153 g de mantequilla, 115 g de azúcar glas y 2,3 yemas</strong>, con 3,8 g de bicarbonato y 6,1 g de levadura química. Para rellenar, 450 g de dulce de leche, y 60 g de coco para el borde.</p>
<h2>Consejos</h2>
<p>Bate la mantequilla con el azúcar glas, añade las yemas, el coñac, la vainilla y ralladura de limón, y después la maicena tamizada con la harina, el bicarbonato y la levadura. Junta la masa sin amasar, envuélvela en film y déjala media hora en la nevera. Estírala a 5 mm, corta las tapitas y hornéalas a 170 °C unos 10 minutos: tienen que quedar blancas por arriba, apenas doradas por debajo. Rellénalas ya frías y pasa el borde por coco rallado.</p>
""",
        "faq": [
            ("¿Por qué mis alfajores de maicena se rompen?", "Es normal que sean frágiles: la maicena los hace muy tiernos. Déjalos enfriar del todo en la bandeja antes de moverlos y no los hornees de más."),
            ("¿Qué dulce de leche se usa para los alfajores?", "El repostero, que es más espeso y no se escurre. El dulce de leche normal se sale por los lados."),
            ("¿Cuánto duran los alfajores caseros?", "En un recipiente cerrado, unos 5 a 7 días. De un día para otro quedan incluso mejor, porque la tapita se humedece un poco con el dulce de leche."),
        ],
        "relacionadas": ["galletas-caseras-cantidades", "polvorones-mantecados-cantidades", "masa-carquinyolis", "magdalenas-caseras-cantidades"],
    },
    {
        "slug": "masa-panellets",
        "titulo": "Calculadora de panellets de piñones caseros",
        "titulo_seo": "Ingredientes para panellets de piñones caseros: almendra, azúcar, patata y piñones",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la almendra molida, el azúcar, la patata o el boniato, los piñones y el huevo para hacer panellets de piñones caseros según las unidades.",
        "palabras": ["panellets receta", "panellets de piñones", "panellets caseros cantidades", "panellets con patata", "panellets con boniato", "como hacer panellets"],
        "intro": "Pon cuántos panellets quieres y con qué haces la base. Los panellets son los dulces de mazapán de Cataluña para la Castanyera y Todos los Santos. Cada panellet lleva unos 22 g de mazapán, más los piñones de fuera.",
        "campos": [
            {"id": "n", "etiqueta": "Número de panellets", "valor": 30, "paso": 1, "min": 1},
            {"id": "base", "etiqueta": "Base del mazapán", "tipo": "opciones", "valor": "patata",
             "opciones": [("patata", "Patata cocida"), ("boniato", "Boniato asado")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos panellets quieres.";
var M = n * 22, A = M / 2.56;
return [["Almendra cruda molida (g)", A, "int"], ["Azúcar (g)", A, "int"],
        [v.base === "boniato" ? "Boniato asado y pelado (g)" : "Patata cocida y pelada (g)", A * 0.5, "int"],
        ["Claras de huevo para el mazapán (unidades)", A * 0.06 / 30, "num"], ["Piñones crudos para cubrir (g)", n * 4.5, "int"],
        ["Huevos para pintar (unidades)", Math.max(1, Math.round(n / 30)), "int"], ["Mazapán total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada panellet lleva unos 22 g de mazapán. El mazapán va en partes iguales de <strong>almendra molida y azúcar</strong>, con la mitad de ese peso de patata cocida (o boniato) y un poco de clara para ligar: unos 6 g por cada 100 g de almendra, que es una clara por cada medio kilo. Cada panellet se cubre con unos 4,5 g de piñones.</p>
<code class="formula">mazapán = panellets × 22 g<br>almendra = azúcar = mazapán ÷ 2,56<br>patata = almendra × 0,5</code>
<h2>Ejemplo</h2>
<p>Para 30 panellets hacen falta 660 g de mazapán: <strong>258 g de almendra molida, 258 g de azúcar y 129 g de patata cocida</strong>, con media clara. Para cubrirlos, 135 g de piñones y un huevo batido para pintar.</p>
<h2>Consejos</h2>
<p>Cuece la patata con piel, pélala y cháfala bien en caliente. Ya fría, mézclala con el azúcar, la almendra, la clara y ralladura de limón hasta tener una masa que no se pegue, y déjala reposar en la nevera unas horas o toda la noche. Haz bolitas de 22 g, mójalas en clara, rebózalas en piñones apretando con las manos y píntalas con yema batida. Hornéalas a 200 °C unos 10 minutos, solo hasta que los piñones se doren.</p>
""",
        "faq": [
            ("¿Por qué se le pone patata al panellet?", "La patata o el boniato hacen el mazapán más tierno y jugoso, y abaratan la receta. Los panellets de pastelería fina se hacen a veces solo con almendra, azúcar y clara."),
            ("¿Por qué se me caen los piñones de los panellets?", "Porque la bolita estaba seca. Pásala por clara antes de rebozarla y aprieta los piñones con la palma para que se claven en el mazapán."),
            ("¿Se pueden hacer panellets de otros sabores?", "Sí, con la misma base: de coco, de almendra picada, de café, de chocolate o de membrillo, cambiando el rebozado o añadiendo el sabor al mazapán."),
        ],
        "relacionadas": ["mazapan-casero-cantidades", "turron-casero-proporciones", "polvorones-mantecados-cantidades", "masa-carquinyolis"],
    },
    {
        "slug": "masa-mona-de-pascua",
        "titulo": "Calculadora de mona de Pascua casera según el tamaño",
        "titulo_seo": "Ingredientes para una mona de Pascua casera según el tamaño y cuántas haces",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el azúcar, los huevos, la mantequilla, la leche, la levadura y los huevos duros para hacer monas de Pascua caseras según el tamaño.",
        "palabras": ["mona de pascua receta", "mona de pascua casera", "mona de pascua cantidades", "masa mona de pascua", "mona de pascua tradicional", "como hacer mona de pascua"],
        "intro": "Pon cuántas monas quieres y de qué tamaño. Es la mona de Pascua tradicional de Cataluña, Valencia y Murcia: un bollo dulce y esponjoso, de masa tipo brioche, con huevos duros encima. Una mona pequeña lleva unos 150 g de masa; una mediana, 400 g; una grande, 800 g.",
        "campos": [
            {"id": "n", "etiqueta": "Número de monas", "valor": 1, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tamaño de cada mona", "tipo": "opciones", "valor": "m",
             "opciones": [("p", "Pequeña o individual (150 g de masa)"), ("m", "Mediana (400 g de masa)"), ("g", "Grande (800 g de masa)")]},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Levadura fresca de panadería"), ("seca", "Levadura seca de panadería")]},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántas monas quieres.";
var pm = {p: 150, m: 400, g: 800}[v.t] || 400, hd = {p: 1, m: 2, g: 3}[v.t] || 2;
var M = n * pm, lv = v.lev === "seca" ? 0.017 : 0.05, H = M / (1.93 + lv);
return [["Harina de fuerza (g)", H, "int"], ["Azúcar (g)", H * 0.2, "int"], ["Huevos para la masa (unidades)", H * 0.3 / 50, "num"],
        ["Mantequilla blanda (g)", H * 0.2, "int"], ["Leche tibia (ml)", H * 0.2, "int"],
        [v.lev === "seca" ? "Levadura seca (g)" : "Levadura fresca (g)", H * lv, "num"], ["Sal (g)", H * 0.01, "num"],
        ["Agua de azahar (ml)", H * 0.02, "num"], ["Huevos duros para decorar", n * hd, "int"],
        ["Huevos para pintar (unidades)", Math.max(1, Math.round(M / 600)), "int"], ["Azúcar para decorar (g)", M * 0.03, "int"],
        ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La masa va en porcentaje sobre la harina: por cada 100 g de harina de fuerza, <strong>20 g de azúcar, 30 g de huevo, 20 g de mantequilla y 20 ml de leche</strong>, con 5 g de levadura fresca (o 1,7 g de seca), 1 g de sal y 2 ml de agua de azahar, además de ralladura de naranja y limón. Se pone un huevo duro en las monas pequeñas, dos en las medianas y tres en las grandes, aunque cada familia tiene su costumbre.</p>
<code class="formula">masa = monas × peso de cada mona<br>harina = masa ÷ (1,93 + levadura)<br>cada ingrediente = harina × su porcentaje</code>
<h2>Ejemplo</h2>
<p>Una mona mediana de 400 g con levadura fresca lleva <strong>202 g de harina, 40 g de azúcar, 1,2 huevos, 40 g de mantequilla y 40 ml de leche</strong>, con 10 g de levadura fresca, 2 g de sal y 4 ml de agua de azahar. Encima, 2 huevos duros, un huevo batido para pintar y unos 12 g de azúcar.</p>
<h2>Consejos</h2>
<p>Disuelve la levadura en la leche tibia y mézclala con la harina, el azúcar, los huevos, la sal, el azahar y las ralladuras. Amasa hasta que la masa esté lisa y añade la mantequilla blanda poco a poco. Deja que doble su volumen, dale forma de rosca o de bollo, coloca los huevos duros hundiéndolos un poco y deja que vuelva a subir. Pinta con huevo, espolvorea azúcar y hornea a 180 °C: unos 15 minutos las pequeñas y de 25 a 35 las grandes.</p>
""",
        "faq": [
            ("¿Cuándo se come la mona de Pascua?", "El lunes de Pascua, al terminar la Semana Santa. Tradicionalmente el padrino o la madrina se la regala a sus ahijados."),
            ("¿Los huevos de la mona se ponen cocidos o crudos?", "Se pueden poner crudos y se cuecen en el horno, o ya duros. Con huevos crudos lávalos bien antes y cuenta con que tardarán un poco más."),
            ("¿Qué diferencia hay entre la mona tradicional y la de chocolate?", "La tradicional es el bollo con huevos duros. La de pastelería catalana moderna es un bizcocho o una figura de chocolate, que no se hace con esta masa."),
        ],
        "relacionadas": ["roscon-de-reyes-masa", "masa-ensaimada", "levadura-fresca-seca", "masa-panettone"],
    },
    {
        "slug": "masa-coca-de-sant-joan",
        "titulo": "Calculadora de coca de Sant Joan según la bandeja",
        "titulo_seo": "Ingredientes para una coca de Sant Joan con fruta confitada según el tamaño de la bandeja",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, los huevos, la mantequilla, la levadura, la fruta confitada, los piñones y la crema para una coca de Sant Joan casera según la bandeja.",
        "palabras": ["coca de sant joan receta", "coca de san juan", "coca de sant joan casera", "coca de fruta confitada", "coca de crema sant joan", "coca de sant joan cantidades"],
        "intro": "Pon el largo y el ancho de la bandeja y si lleva crema. La coca de Sant Joan es la coca dulce de masa de brioche de la verbena del 23 de junio en Cataluña, con fruta confitada, piñones y azúcar, y a veces crema pastelera.",
        "campos": [
            {"id": "l", "etiqueta": "Largo de la bandeja", "valor": 40, "paso": "any", "min": 5, "unidad": "cm"},
            {"id": "a", "etiqueta": "Ancho de la bandeja", "valor": 25, "paso": "any", "min": 5, "unidad": "cm"},
            {"id": "cr", "etiqueta": "Cobertura", "tipo": "opciones", "valor": "fruta",
             "opciones": [("fruta", "Fruta confitada y piñones"), ("crema", "Con crema pastelera, fruta y piñones")]},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Levadura fresca de panadería"), ("seca", "Levadura seca de panadería")]},
        ],
        "calculo": r"""
var l = +v.l, a = +v.a;
if (!(l > 0 && a > 0)) return "Pon el largo y el ancho de la bandeja.";
var S = l * a, M = S * 0.6, lv = v.lev === "seca" ? 0.016 : 0.05, H = M / (1.89 + lv), c = S / 100;
var r = [["Harina de fuerza (g)", H, "int"], ["Azúcar para la masa (g)", H * 0.18, "int"], ["Huevos para la masa (unidades)", H * 0.3 / 50, "num"],
         ["Mantequilla blanda (g)", H * 0.15, "int"], ["Leche tibia (ml)", H * 0.25, "int"],
         [v.lev === "seca" ? "Levadura seca (g)" : "Levadura fresca (g)", H * lv, "num"], ["Sal (g)", H * 0.01, "num"],
         ["Fruta confitada (g)", c * 15, "int"], ["Piñones (g)", c * 4, "int"], ["Azúcar para cubrir (g)", c * 5, "int"]];
if (v.cr === "crema") { r.push(["Leche para la crema (ml)", c * 30, "int"]); r.push(["Azúcar para la crema (g)", c * 6, "int"]);
  r.push(["Maicena para la crema (g)", c * 2.5, "int"]); r.push(["Yemas para la crema (unidades)", c * 0.3, "num"]); }
r.push(["Masa total (g)", M, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para una coca de un centímetro de grosor antes de hornear se calculan unos <strong>0,6 g de masa por cada cm² de bandeja</strong>. La masa va en porcentaje sobre la harina: por cada 100 g de harina, 18 g de azúcar, 30 g de huevo, 15 g de mantequilla, 25 ml de leche, 1 g de sal y 5 g de levadura fresca (o 1,6 g de seca), con ralladura de limón. Por cada 100 cm² se ponen encima 15 g de fruta confitada, 4 g de piñones y 5 g de azúcar. La crema lleva, por cada 100 cm², 30 ml de leche, 6 g de azúcar, 2,5 g de maicena y un tercio de yema.</p>
<code class="formula">superficie = largo × ancho<br>masa = superficie × 0,6<br>harina = masa ÷ (1,89 + levadura)</code>
<h2>Ejemplo</h2>
<p>Una bandeja de 40 × 25 cm tiene 1.000 cm² y lleva 600 g de masa: <strong>309 g de harina, 56 g de azúcar, 1,9 huevos, 46 g de mantequilla y 77 ml de leche</strong>, con 15 g de levadura fresca. Encima, 150 g de fruta confitada, 40 g de piñones y 50 g de azúcar. Con crema, 300 ml de leche, 60 g de azúcar, 25 g de maicena y 3 yemas.</p>
<h2>Consejos</h2>
<p>Amasa todo menos la mantequilla, añádela blanda al final y deja que la masa doble su volumen. Estírala en forma ovalada sobre la bandeja con papel de horno, deja que vuelva a subir y píntala con huevo. Si lleva crema, ponla con una manga en líneas. Reparte la fruta confitada cortada en tiras, los piñones y el azúcar mojado con unas gotas de agua o anís. Hornea a 180 °C unos 20-25 minutos, hasta que esté dorada.</p>
""",
        "faq": [
            ("¿Cuándo se come la coca de Sant Joan?", "En la verbena de Sant Joan, la noche del 23 al 24 de junio, sobre todo en Cataluña, la Comunidad Valenciana y Baleares."),
            ("¿Qué fruta confitada lleva la coca de Sant Joan?", "Lo típico es cereza, naranja, pera y melón confitados, cortados en tiras o láminas. También se puede poner piel de naranja confitada sola."),
            ("¿Se puede hacer la coca de Sant Joan con hojaldre?", "Sí, la coca de hojaldre con crema y piñones es otra versión típica, más rápida. Esta calculadora es para la de masa de brioche."),
        ],
        "relacionadas": ["masa-coca-de-llardons", "roscon-de-reyes-masa", "masa-mona-de-pascua", "levadura-fresca-seca"],
    },
    {
        "slug": "masa-pan-de-maiz-broa",
        "titulo": "Calculadora de pan de maíz o broa casera",
        "titulo_seo": "Ingredientes para pan de maíz o broa gallega según el peso y el porcentaje de maíz",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina de maíz, la harina de trigo, el agua, la sal y la levadura para hacer pan de maíz o broa casera según el peso del pan y el porcentaje de maíz.",
        "palabras": ["pan de maiz receta", "broa gallega receta", "pan de broa casero", "pan de maiz casero", "broa de maiz cantidades", "como hacer pan de maiz"],
        "intro": "Pon cuánto quieres que pese el pan ya cocido y qué parte de la harina es de maíz. La broa es el pan de maíz de Galicia, Asturias y el norte de Portugal: denso, de miga amarilla y corteza gruesa. La harina de maíz no tiene gluten, así que se mezcla con trigo.",
        "campos": [
            {"id": "p", "etiqueta": "Peso del pan cocido", "valor": 1000, "paso": "any", "min": 100, "unidad": "g"},
            {"id": "m", "etiqueta": "Harina de maíz sobre el total de harina", "valor": 50, "paso": "any", "min": 20, "max": 70, "unidad": "%"},
            {"id": "lev", "etiqueta": "Levadura que usas", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Levadura fresca de panadería"), ("seca", "Levadura seca de panadería")]},
        ],
        "calculo": r"""
var p = +v.p, m = +v.m / 100;
if (!(p > 0)) return "Pon el peso del pan.";
if (!(m >= 0.2 && m <= 0.7)) return "El maíz tiene que ser entre el 20 y el 70 % de la harina: con más, el pan no sube.";
var M = p / 0.85, hid = 0.65 + 0.25 * m, lv = v.lev === "seca" ? 0.007 : 0.02, H = M / (1 + hid + 0.02 + lv);
return [["Harina de maíz (g)", H * m, "int"], ["Harina de trigo de fuerza (g)", H * (1 - m), "int"], ["Agua total (ml)", H * hid, "int"],
        ["De esa agua, hirviendo para escaldar el maíz (ml)", H * m * 0.8, "int"], ["Sal (g)", H * 0.02, "num"],
        [v.lev === "seca" ? "Levadura seca (g)" : "Levadura fresca (g)", H * lv, "num"],
        ["Hidratación (%)", hid * 100, "num"], ["Masa antes de hornear (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al hornear, el pan pierde alrededor del 15 % de su peso en agua, así que la masa tiene que pesar el peso final dividido entre 0,85. La harina de maíz absorbe más agua que la de trigo, por eso la hidratación sube con el maíz: se parte del 65 % y se suma un 0,25 % por cada punto de maíz. La sal es el 2 % de la harina y la levadura fresca otro 2 % (o 0,7 % de seca). Parte del agua se echa hirviendo sobre la harina de maíz para escaldarla: unos 80 ml por cada 100 g de maíz.</p>
<code class="formula">masa = peso del pan ÷ 0,85<br>hidratación = 65 % + 0,25 × % de maíz<br>harina total = masa ÷ (1 + hidratación + sal + levadura)</code>
<h2>Ejemplo</h2>
<p>Para un pan de 1 kg con la mitad de maíz hacen falta 1.176 g de masa y la hidratación es del 77,5 %: <strong>324 g de harina de maíz, 324 g de harina de trigo y 502 ml de agua</strong>, de los que 259 ml van hirviendo sobre el maíz, con 13 g de sal y 13 g de levadura fresca.</p>
<h2>Consejos</h2>
<p>Echa el agua hirviendo sobre la harina de maíz con la sal, mezcla con una cuchara y deja que se temple: así el maíz se hidrata, la masa se vuelve más manejable y el pan queda más tierno. Después añade la harina de trigo, la levadura disuelta en el resto del agua tibia y amasa. La masa queda pegajosa: no le añadas más harina. Deja que suba, dale forma de bola con las manos enharinadas de maíz y hornea a 230 °C los primeros 15 minutos y a 200 °C hasta completar unos 50-60 minutos para un pan de 1 kg.</p>
""",
        "faq": [
            ("¿Se puede hacer pan solo con harina de maíz?", "Con levadura no sube, porque el maíz no tiene gluten. Sale una torta densa, como la boroña o la torta de maíz. Para que el pan suba hace falta al menos un 30 % de trigo o centeno."),
            ("¿Qué harina de maíz se usa para la broa?", "Harina de maíz fina, a ser posible molida a la piedra. No sirve la maicena, que es almidón de maíz, ni la sémola gruesa de polenta."),
            ("¿Por qué se escalda la harina de maíz?", "El agua hirviendo gelatiniza el almidón del maíz: la masa liga mejor y el pan queda más jugoso y se conserva más tiempo."),
        ],
        "relacionadas": ["masa-pan-centeno", "hidratacion-masa-pan", "levadura-fresca-seca", "masa-madre-proporciones"],
    },
    {
        "slug": "masa-sobaos",
        "titulo": "Calculadora de sobaos pasiegos caseros",
        "titulo_seo": "Ingredientes para sobaos pasiegos caseros según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la mantequilla, el azúcar, la harina, los huevos, el ron y la levadura química para hacer sobaos pasiegos caseros según las unidades.",
        "palabras": ["sobaos pasiegos receta", "sobaos caseros", "sobaos pasiegos cantidades", "receta sobaos de cantabria", "como hacer sobaos", "sobaos con mantequilla"],
        "intro": "Pon cuántos sobaos quieres. Son los bizcochos de mantequilla de los valles pasiegos de Cantabria, que se hornean en cápsulas de papel cuadradas. Cada sobao lleva unos 55 g de masa.",
        "campos": [
            {"id": "n", "etiqueta": "Número de sobaos", "valor": 16, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos sobaos quieres.";
var M = n * 55, H = M / 3.916;
return [["Mantequilla blanda (g)", H, "int"], ["Azúcar (g)", H, "int"], ["Harina de trigo (g)", H, "int"],
        ["Huevos (unidades)", H * 0.8 / 50, "num"], ["Ron o anís (ml)", H * 0.08, "int"], ["Levadura química (g)", H * 0.032, "num"],
        ["Sal (g)", H * 0.004, "num"], ["Azúcar para espolvorear (g)", n * 2, "int"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada sobao lleva unos 55 g de masa. La receta pasiega va a partes iguales de <strong>mantequilla, azúcar y harina</strong>, con un 80 % de ese peso en huevo, un 8 % de ron o anís, un 3,2 % de levadura química y una pizca de sal, además de ralladura de limón. Es la receta de 250 g de mantequilla, 250 g de azúcar, 250 g de harina y 4 huevos.</p>
<code class="formula">masa = sobaos × 55 g<br>mantequilla = azúcar = harina = masa ÷ 3,916<br>huevo = harina × 0,8</code>
<h2>Ejemplo</h2>
<p>Para 16 sobaos hacen falta 880 g de masa: <strong>225 g de mantequilla, 225 g de azúcar, 225 g de harina y 3,6 huevos</strong>, con 18 ml de ron y 7,2 g de levadura química. Para espolvorear, 32 g de azúcar.</p>
<h2>Consejos</h2>
<p>Bate la mantequilla blanda con el azúcar hasta que blanquee y quede cremosa: es el paso que les da su textura. Añade los huevos de uno en uno, el ron y la ralladura, y después la harina tamizada con la levadura y la sal, mezclando lo justo. Llena las cápsulas de papel hasta algo más de la mitad, espolvorea azúcar y hornea a 180 °C unos 20 minutos, hasta que estén dorados. Guárdalos tapados: de un día para otro están más jugosos.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre un sobao y una magdalena?", "El sobao lleva mucha más mantequilla (tanto como harina) y la masa se bate más, así que queda más denso y mantecoso. La magdalena suele llevar aceite y es más esponjosa."),
            ("¿Dónde compro cápsulas para sobaos?", "Son cápsulas de papel rectangulares que se venden en tiendas de repostería. Si no tienes, puedes usar cápsulas de magdalena grandes o un molde rectangular y cortarlos después."),
            ("¿Cuánto duran los sobaos caseros?", "En un recipiente cerrado o una bolsa, unos 5 a 7 días. También se pueden congelar."),
        ],
        "relacionadas": ["magdalenas-caseras-cantidades", "bizcocho-molde-cantidades", "masa-ensaimada", "masa-bizcochos-soletilla"],
    },
    {
        "slug": "masa-bizcochos-soletilla",
        "titulo": "Calculadora de bizcochos de soletilla caseros",
        "titulo_seo": "Ingredientes para bizcochos de soletilla caseros según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula los huevos, el azúcar, la harina y el azúcar glas para hacer bizcochos de soletilla caseros según las unidades, para tiramisú o carlotas.",
        "palabras": ["bizcochos de soletilla receta", "soletillas caseras", "bizcochos de soletilla cantidades", "soletillas para tiramisu", "lady fingers caseros", "como hacer bizcochos de soletilla"],
        "intro": "Pon cuántos bizcochos quieres. Las soletillas son los bizcochos alargados y ligeros que se usan para el tiramisú, las carlotas y la sopa borracha, o para mojar en leche o chocolate. Cada una mide unos 10 cm y lleva unos 13 g de masa.",
        "campos": [
            {"id": "n", "etiqueta": "Número de bizcochos", "valor": 30, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos bizcochos quieres.";
var H = n * 13 / 4;
return [["Huevos (unidades)", H * 2 / 50, "num"], ["Azúcar (g)", H, "int"], ["Harina floja de repostería (g)", H, "int"],
        ["Azúcar glas para espolvorear (g)", n, "int"], ["Sal (g)", H * 0.005, "num"], ["Masa total (g)", n * 13, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada soletilla de unos 10 cm lleva unos 13 g de masa. La masa va a partes iguales de <strong>azúcar y harina</strong>, con el doble de ese peso en huevo: es la receta de 4 huevos, 100 g de azúcar y 100 g de harina, que da unas 30 soletillas. Un huevo pesa unos 50 g sin cáscara. Para espolvorear, 1 g de azúcar glas por bizcocho.</p>
<code class="formula">harina = azúcar = bizcochos × 13 ÷ 4<br>huevos = harina × 2 ÷ 50</code>
<h2>Ejemplo</h2>
<p>Para 30 soletillas hacen falta 390 g de masa: <strong>3,9 huevos (4), 98 g de azúcar y 98 g de harina</strong>, con 30 g de azúcar glas para espolvorear.</p>
<h2>Consejos</h2>
<p>Separa las claras de las yemas. Monta las claras con una pizca de sal y la mitad del azúcar hasta punto de nieve firme, y bate aparte las yemas con el resto del azúcar hasta que blanqueen. Mezcla las dos con movimientos envolventes, añade la harina tamizada en dos veces sin batir, y forma tiras de 10 cm con una manga de boquilla lisa. Espolvorea dos veces con azúcar glas y hornea a 190 °C unos 8-10 minutos, hasta que estén apenas dorados.</p>
""",
        "faq": [
            ("¿Cuántos bizcochos de soletilla lleva un tiramisú?", "Para una fuente de 20 × 20 cm con dos capas suelen hacer falta unos 24 o 30 bizcochos."),
            ("¿Por qué mis soletillas quedan planas?", "Porque las claras se han bajado al mezclar. Tienen que estar muy firmes y la harina se incorpora con suavidad, sin batir. Hornéalas en cuanto las formes."),
            ("¿Para qué sirve espolvorear azúcar glas antes de hornear?", "Forma la costra fina y perlada típica de la soletilla y ayuda a que mantenga la forma en el horno."),
        ],
        "relacionadas": ["bizcocho-molde-cantidades", "masa-sobaos", "magdalenas-caseras-cantidades", "galletas-caseras-cantidades"],
    },
    {
        "slug": "masa-casadielles",
        "titulo": "Calculadora de casadielles asturianas",
        "titulo_seo": "Ingredientes para casadielles asturianas de nuez según cuántas quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el vino blanco, el aceite, las nueces, el azúcar y el anís para hacer casadielles asturianas rellenas de nuez según las unidades.",
        "palabras": ["casadielles receta", "casadielles asturianas", "casadielles de nuez", "casadielles cantidades", "como hacer casadielles", "casadielles fritas"],
        "intro": "Pon cuántas casadielles quieres. Son las empanadillas dulces de Asturias rellenas de nuez, azúcar y anís, fritas y rebozadas en azúcar, típicas del Antroxu. Cada casadiella lleva unos 30 g de masa y 20 g de relleno.",
        "campos": [
            {"id": "n", "etiqueta": "Número de casadielles", "valor": 12, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántas casadielles quieres.";
var M = n * 30, H = M / 1.71, R = n * 20;
return [["Harina de trigo (g)", H, "int"], ["Vino blanco (ml)", H * 0.25, "int"], ["Aceite de girasol u oliva suave (ml)", H * 0.25, "int"],
        ["Agua (ml)", H * 0.2, "int"], ["Sal (g)", H * 0.01, "num"], ["Nueces peladas y picadas (g)", R * 0.6, "int"],
        ["Azúcar para el relleno (g)", R * 0.3, "int"], ["Anís dulce para el relleno (ml)", R * 0.1, "int"],
        ["Azúcar para rebozar (g)", n * 4, "int"], ["Masa total (g)", M, "int"], ["Relleno total (g)", R, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada casadiella lleva unos 30 g de masa y 20 g de relleno. La masa va en porcentaje sobre la harina: por cada 100 g de harina, <strong>25 ml de vino blanco, 25 ml de aceite y 20 ml de agua</strong>, con 1 g de sal. El relleno es un 60 % de nuez picada, un 30 % de azúcar y un 10 % de anís. Para rebozarlas, unos 4 g de azúcar por casadiella.</p>
<code class="formula">masa = casadielles × 30 g<br>harina = masa ÷ 1,71<br>relleno = casadielles × 20 g</code>
<h2>Ejemplo</h2>
<p>Para 12 casadielles hacen falta 360 g de masa y 240 g de relleno: <strong>211 g de harina, 53 ml de vino, 53 ml de aceite y 42 ml de agua</strong>, con 2 g de sal. El relleno lleva 144 g de nueces, 72 g de azúcar y 24 ml de anís, y para rebozarlas, 48 g de azúcar.</p>
<h2>Consejos</h2>
<p>Mezcla los líquidos con la sal, añade la harina poco a poco hasta tener una masa suave que no se pegue y déjala reposar media hora tapada. Pica las nueces muy finas y mézclalas con el azúcar y el anís hasta que la pasta se pueda moldear. Estira la masa fina, corta rectángulos de unos 10 × 8 cm, pon un cilindro de relleno, enrolla y cierra los extremos apretando con un tenedor. Fríelas en abundante aceite caliente hasta que estén doradas y rebózalas en azúcar todavía templadas.</p>
""",
        "faq": [
            ("¿Cuándo se comen las casadielles?", "Son típicas del Antroxu, el Carnaval asturiano, aunque hoy se hacen todo el año en las confiterías de Asturias."),
            ("¿Se pueden hacer casadielles al horno?", "Sí: píntalas con huevo y hornéalas a 180 °C unos 20 minutos, hasta que estén doradas. Quedan más secas que las fritas."),
            ("¿Se pueden hacer con hojaldre?", "Sí, hay quien usa masa de hojaldre o de empanadilla comprada. La masa tradicional casera es la de vino y aceite."),
        ],
        "relacionadas": ["masa-pestinos", "masa-rosquillas-fritas", "masa-bunuelos-cantidades", "masa-filloas"],
    },
    {
        "slug": "masa-frixuelos",
        "titulo": "Calculadora de frixuelos asturianos",
        "titulo_seo": "Ingredientes para frixuelos asturianos según las personas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la leche, los huevos, la mantequilla, el azúcar y el anís para hacer frixuelos asturianos según las personas y cuántos come cada una.",
        "palabras": ["frixuelos receta", "frixuelos asturianos", "frisuelos cantidades", "masa de frixuelos", "como hacer frixuelos", "frixuelos para 4 personas"],
        "intro": "Pon cuántas personas sois y cuántos frixuelos come cada una. Los frixuelos (o frisuelos) son las tortitas finas de Asturias y León, parecidas a las crepes, que se toman con azúcar, miel o crema. Cada frixuelo de sartén mediana lleva unos 55 g de masa.",
        "campos": [
            {"id": "p", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 1},
            {"id": "u", "etiqueta": "Frixuelos por persona", "valor": 3, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var p = Math.round(v.p), u = Math.round(v.u);
if (!(p >= 1 && u >= 1)) return "Pon las personas y los frixuelos por persona.";
var n = p * u, M = n * 55, H = M / 3.79;
return [["Frixuelos", n, "int"], ["Harina de trigo (g)", H, "int"], ["Leche (ml)", H * 2, "int"], ["Huevos (unidades)", H * 0.6 / 50, "num"],
        ["Mantequilla derretida (g)", H * 0.1, "int"], ["Azúcar para la masa (g)", H * 0.04, "num"], ["Anís (ml)", H * 0.04, "num"],
        ["Sal (g)", H * 0.008, "num"], ["Azúcar para espolvorear (g)", n * 5, "int"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada frixuelo de una sartén de unos 22 cm lleva unos 55 g de masa. La masa va en proporción a la harina: por cada 100 g de harina, <strong>200 ml de leche, 60 g de huevo (algo más de un huevo), 10 g de mantequilla derretida</strong>, 4 g de azúcar, 4 ml de anís y una pizca de sal. Es la receta de casa de 250 g de harina, medio litro de leche y 3 huevos, que da unos 17 frixuelos. Para espolvorear, unos 5 g de azúcar por frixuelo.</p>
<code class="formula">frixuelos = personas × frixuelos por persona<br>masa = frixuelos × 55 g<br>harina = masa ÷ 3,79<br>leche = harina × 2</code>
<h2>Ejemplo</h2>
<p>Para 4 personas a 3 frixuelos son 12 frixuelos y 660 g de masa: <strong>174 g de harina, 348 ml de leche y 2,1 huevos</strong>, con 17 g de mantequilla, 7 g de azúcar, 7 ml de anís y 1,4 g de sal. Para espolvorear, 60 g de azúcar.</p>
<h2>Consejos</h2>
<p>Bate los huevos con la leche, el anís, el azúcar y la sal, añade la harina poco a poco para que no se formen grumos y, al final, la mantequilla derretida. Deja reposar la masa en la nevera al menos media hora: así se cuajan mejor y no se rompen. Unta una sartén con un poco de mantequilla o tocino, echa un cucharón, muévela para que la masa cubra todo el fondo y dale la vuelta cuando los bordes se despeguen.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre frixuelos y crepes?", "Son casi iguales. Los frixuelos llevan algo más de huevo, a menudo un chorrito de anís, y se fríen en una sartén untada con mantequilla o tocino; se toman sobre todo dulces, con azúcar o miel."),
            ("¿Por qué se me rompen los frixuelos?", "Suele ser porque la masa no ha reposado, la sartén no está bastante caliente o está muy espesa. Deja reposar la masa media hora y, si la notas espesa, añade un poco de leche."),
            ("¿Se pueden rellenar?", "Sí, de crema pastelera, de nata, de mermelada o de chocolate. Los tradicionales se toman enrollados con azúcar por encima."),
        ],
        "relacionadas": ["masa-crepes-cantidades", "masa-filloas", "masa-tortitas-pancakes", "masa-casadielles"],
    },
    {
        "slug": "masa-quesada-pasiega",
        "titulo": "Calculadora de quesada pasiega según el molde",
        "titulo_seo": "Ingredientes para quesada pasiega casera según el tamaño del molde",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el queso fresco, el azúcar, los huevos, la mantequilla, la harina y la leche para hacer una quesada pasiega casera según el tamaño del molde.",
        "palabras": ["quesada pasiega receta", "quesada pasiega casera", "quesada cantidades molde", "receta quesada cantabria", "como hacer quesada pasiega", "quesada de queso fresco"],
        "intro": "Elige la forma del molde y pon sus medidas. La quesada es el postre de los valles pasiegos de Cantabria, hecho con queso fresco o cuajada, huevo, azúcar y mantequilla, aromatizado con limón y canela. La receta de base es para un molde redondo de 22 cm y unos 4 cm de alto.",
        "campos": [
            {"id": "f", "etiqueta": "Forma del molde", "tipo": "opciones", "valor": "red",
             "opciones": [("red", "Redondo"), ("rect", "Cuadrado o rectangular")]},
            {"id": "d", "etiqueta": "Diámetro", "valor": 22, "paso": "any", "min": 1, "unidad": "cm",
             "segun": {"f": {"rect": "Largo"}}},
            {"id": "a", "etiqueta": "Ancho", "valor": 20, "paso": "any", "min": 1, "unidad": "cm",
             "segun": {"f": {"red": None}}},
        ],
        "calculo": r"""
var d = +v.d, a = +v.a, area;
if (v.f === "rect") { if (!(d > 0 && a > 0)) return "Pon el largo y el ancho del molde."; area = d * a; }
else { if (!(d > 0)) return "Pon el diámetro del molde."; area = Math.PI * d * d / 4; }
var k = area / (Math.PI * 121);
return [["Queso fresco o requesón (g)", 500 * k, "int"], ["Azúcar (g)", 150 * k, "int"], ["Huevos (unidades)", 3 * k, "num"],
        ["Mantequilla derretida (g)", 75 * k, "int"], ["Harina de trigo (g)", 50 * k, "int"], ["Leche entera (ml)", 100 * k, "int"],
        ["Canela molida (g)", 2 * k, "num"], ["Ralladura de limón (limones)", k, "num"], ["Superficie del molde (cm²)", area, "int"],
        ["Veces la receta base (molde de 22 cm)", k, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta de base es para un molde redondo de 22 cm, que tiene 380 cm² de superficie: <strong>500 g de queso fresco, 150 g de azúcar, 3 huevos, 75 g de mantequilla, 50 g de harina y 100 ml de leche</strong>, con 2 g de canela y la ralladura de un limón. Para otro molde, todos los ingredientes se multiplican por la relación entre su superficie y la del molde de base, de modo que la quesada sale con la misma altura, unos 3,5 cm.</p>
<code class="formula">superficie redonda = π × diámetro² ÷ 4<br>superficie rectangular = largo × ancho<br>factor = superficie ÷ 380,1 cm²</code>
<h2>Ejemplo</h2>
<p>Un molde rectangular de 22 × 20 cm tiene 440 cm², 1,16 veces el de base: lleva <strong>579 g de queso, 174 g de azúcar, 3,5 huevos, 87 g de mantequilla, 58 g de harina y 116 ml de leche</strong>.</p>
<h2>Consejos</h2>
<p>Lo ideal es el queso fresco pasiego o una cuajada escurrida; si no tienes, sirve el requesón o un queso fresco de Burgos bien escurrido. Bate el queso con el azúcar y los huevos hasta que no quede ningún grumo, añade la mantequilla derretida, la leche, la ralladura y la canela, y por último la harina. Hornea a 180 °C unos 45-50 minutos, hasta que esté dorada por arriba y al pinchar en el centro salga casi limpio. Déjala enfriar del todo antes de desmoldar: se asienta al enfriarse.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre la quesada y la tarta de queso?", "La quesada pasiega se hace con queso fresco o cuajada, que es menos graso que el queso crema, y lleva canela y limón. Queda más densa y menos cremosa que una tarta de queso tipo New York."),
            ("¿Se puede hacer con requesón?", "Sí, es el sustituto más habitual del queso pasiego. Escúrrelo bien en un colador si suelta suero, o la quesada quedará húmeda."),
            ("¿Cuánto dura la quesada en la nevera?", "Unos 3 o 4 días bien tapada. Está más rica a temperatura ambiente, así que sácala un rato antes de servirla."),
        ],
        "relacionadas": ["tarta-de-queso-molde-cantidades", "cambiar-molde-receta", "masa-sobaos", "bizcocho-molde-cantidades"],
    },
    {
        "slug": "masa-bartolillos",
        "titulo": "Calculadora de bartolillos madrileños",
        "titulo_seo": "Ingredientes para bartolillos madrileños rellenos de crema según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el vino, el aceite, la leche, las yemas, el azúcar y la maicena para hacer bartolillos madrileños rellenos de crema según las unidades.",
        "palabras": ["bartolillos receta", "bartolillos madrileños", "bartolillos de crema", "bartolillos cantidades", "como hacer bartolillos", "dulces de cuaresma madrid"],
        "intro": "Pon cuántos bartolillos quieres. Son las empanadillas dulces fritas de Madrid, rellenas de crema pastelera y rebozadas en azúcar, típicas de Cuaresma y Semana Santa. Cada bartolillo lleva unos 22 g de masa y 30 g de crema.",
        "campos": [
            {"id": "n", "etiqueta": "Número de bartolillos", "valor": 16, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos bartolillos quieres.";
var M = n * 22, H = M / 1.61, C = n * 30, L = C / 1.3;
return [["Harina de trigo (g)", H, "int"], ["Vino blanco (ml)", H * 0.2, "int"], ["Aceite de oliva suave (ml)", H * 0.2, "int"],
        ["Agua (ml)", H * 0.2, "int"], ["Sal (g)", H * 0.01, "num"], ["Leche para la crema (ml)", L, "int"],
        ["Yemas de huevo para la crema", L / 125, "num"], ["Azúcar para la crema (g)", L * 0.2, "int"], ["Maicena (g)", L * 0.08, "int"],
        ["Azúcar para rebozar (g)", n * 4, "int"], ["Masa total (g)", M, "int"], ["Crema total (g)", C, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada bartolillo lleva unos 22 g de masa y 30 g de crema. La masa va en proporción a la harina: por cada 100 g de harina, <strong>20 ml de vino blanco, 20 ml de aceite y 20 ml de agua</strong>, con 1 g de sal. La crema pastelera se hace con 4 yemas, 100 g de azúcar y 40 g de maicena por cada medio litro de leche; al espesar pierde agua, así que se calcula que salen unos 1,3 g de crema por cada mililitro de leche. Para rebozarlos, unos 4 g de azúcar por bartolillo.</p>
<code class="formula">harina = bartolillos × 22 ÷ 1,61<br>leche = bartolillos × 30 ÷ 1,3<br>yemas = leche ÷ 125</code>
<h2>Ejemplo</h2>
<p>Para 16 bartolillos hacen falta 352 g de masa: <strong>219 g de harina, 44 ml de vino, 44 ml de aceite y 44 ml de agua</strong>. La crema lleva 369 ml de leche, 3 yemas, 74 g de azúcar y 30 g de maicena. Para rebozarlos, 64 g de azúcar.</p>
<h2>Consejos</h2>
<p>Haz la crema primero y déjala enfriar del todo tapada con film a piel, porque tiene que estar firme para rellenar. Para la masa, calienta el aceite con una piel de limón, déjalo templar y mézclalo con el vino, el agua y la sal; añade la harina hasta tener una masa lisa y déjala reposar media hora. Estírala muy fina, corta cuadrados o círculos, pon una cucharada de crema, cierra en triángulo o media luna sellando bien los bordes y fríelos en aceite caliente. Escúrrelos y rebózalos en azúcar.</p>
""",
        "faq": [
            ("¿Cuándo se comen los bartolillos?", "Son un dulce tradicional de Madrid de Cuaresma y Semana Santa, junto con las torrijas y los buñuelos, aunque algunas pastelerías los hacen todo el año."),
            ("¿Por qué se abren al freírlos?", "Porque los bordes no están bien sellados o hay demasiada crema. Humedece los bordes con un poco de agua o clara, aprieta con un tenedor y no los llenes en exceso."),
            ("¿Se pueden hacer al horno?", "Sí: píntalos con huevo batido y hornéalos a 190 °C unos 15-20 minutos. Quedan más ligeros, pero menos crujientes que fritos."),
        ],
        "relacionadas": ["masa-casadielles", "masa-empanadillas-obleas", "cantidad-crema-catalana-natillas", "cantidad-torrijas-personas"],
    },
    {
        "slug": "masa-miguelitos",
        "titulo": "Calculadora de miguelitos de hojaldre y crema",
        "titulo_seo": "Ingredientes para miguelitos de La Roda caseros según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el hojaldre, la leche, las yemas, el azúcar, la maicena y el azúcar glas para hacer miguelitos de La Roda caseros según las unidades.",
        "palabras": ["miguelitos receta", "miguelitos de la roda", "miguelitos caseros", "miguelitos cantidades", "como hacer miguelitos", "hojaldre con crema y azucar glas"],
        "intro": "Pon cuántos miguelitos quieres. Son los pastelitos de hojaldre rellenos de crema y cubiertos de azúcar glas de La Roda (Albacete). Cada miguelito, de unos 6 × 5 cm, lleva unos 20 g de hojaldre y 25 g de crema.",
        "campos": [
            {"id": "n", "etiqueta": "Número de miguelitos", "valor": 20, "paso": 1, "min": 1},
            {"id": "lam", "etiqueta": "Peso de una lámina de hojaldre", "valor": 275, "paso": "any", "min": 1, "unidad": "g"},
        ],
        "calculo": r"""
var n = Math.round(v.n), lam = +v.lam;
if (!(n >= 1 && lam > 0)) return "Pon cuántos miguelitos quieres y el peso de la lámina de hojaldre.";
var Hj = n * 20, C = n * 25, L = C / 1.3;
return [["Hojaldre (g)", Hj, "int"], ["Láminas de hojaldre", Math.ceil(Hj / lam - 1e-9), "int"], ["Leche para la crema (ml)", L, "int"],
        ["Yemas de huevo para la crema", L / 125, "num"], ["Azúcar para la crema (g)", L * 0.2, "int"], ["Maicena (g)", L * 0.08, "int"],
        ["Azúcar glas para cubrir (g)", n * 4, "int"], ["Crema total (g)", C, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada miguelito lleva unos 20 g de hojaldre y 25 g de crema pastelera. Las láminas de hojaldre que se venden en el supermercado pesan entre 230 y 275 g, y se redondea hacia arriba. La crema se hace con 4 yemas, 100 g de azúcar y 40 g de maicena por cada medio litro de leche, que dan unos 1,3 g de crema por mililitro de leche. Para cubrirlos, unos 4 g de azúcar glas por miguelito.</p>
<code class="formula">hojaldre = miguelitos × 20 g<br>leche = miguelitos × 25 ÷ 1,3<br>yemas = leche ÷ 125</code>
<h2>Ejemplo</h2>
<p>Para 20 miguelitos hacen falta <strong>400 g de hojaldre (2 láminas de 275 g)</strong> y 500 g de crema, que se hace con 385 ml de leche, 3,1 yemas, 77 g de azúcar y 31 g de maicena. Para cubrirlos, 80 g de azúcar glas.</p>
<h2>Consejos</h2>
<p>Corta el hojaldre en rectángulos de unos 6 × 5 cm, pínchalos con un tenedor y hornéalos a 200 °C unos 15 minutos con otra bandeja encima, para que suban poco y de forma pareja. Cuando estén fríos, ábrelos por la mitad con un cuchillo, rellénalos con la crema fría con una manga pastelera y cúbrelos con abundante azúcar glas. Se comen el mismo día: con la humedad de la crema, el hojaldre se ablanda.</p>
""",
        "faq": [
            ("¿De dónde son los miguelitos?", "De La Roda, en Albacete, donde se elaboran desde los años sesenta. Son uno de los dulces más conocidos de Castilla-La Mancha."),
            ("¿Se pueden rellenar de otra cosa?", "La receta tradicional es de crema pastelera, pero también se hacen de chocolate, de nata o de cabello de ángel."),
            ("¿Por qué el hojaldre sube demasiado?", "Porque no se ha pinchado o no lleva peso encima. Para los miguelitos interesa que suba poco y quede crujiente: hornéalo con una bandeja o papel de horno y un peso encima."),
        ],
        "relacionadas": ["masa-croissant-hojaldre", "masa-bartolillos", "cantidad-crema-catalana-natillas", "masa-pasta-choux-profiteroles"],
    },
    {
        "slug": "masa-huesos-de-santo",
        "titulo": "Calculadora de huesos de santo caseros",
        "titulo_seo": "Ingredientes para huesos de santo de mazapán y yema según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la almendra molida, el azúcar, el agua, las yemas y el azúcar glas para hacer huesos de santo de mazapán rellenos de yema según las unidades.",
        "palabras": ["huesos de santo receta", "huesos de santo caseros", "huesos de santo cantidades", "mazapan huesos de santo", "dulce de todos los santos", "como hacer huesos de santo"],
        "intro": "Pon cuántos huesos de santo quieres. Son los canutillos de mazapán rellenos de yema dulce que se comen el día de Todos los Santos. Cada hueso, de unos 7 cm, lleva unos 15 g de mazapán y 8 g de relleno.",
        "campos": [
            {"id": "n", "etiqueta": "Número de huesos de santo", "valor": 24, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos huesos de santo quieres.";
var M = n * 15, R = n * 8, G = n * 4;
return [["Almendra molida cruda (g)", M * 0.44, "int"], ["Azúcar para el mazapán (g)", M * 0.44, "int"], ["Agua para el mazapán (ml)", M * 0.12, "int"],
        ["Yemas de huevo para el relleno", R * 0.5 / 18, "num"], ["Azúcar para el relleno (g)", R * 0.35, "int"], ["Agua para el relleno (ml)", R * 0.15, "int"],
        ["Azúcar glas para el baño (g)", G, "int"], ["Agua o zumo de limón para el baño (ml)", G * 0.2, "num"],
        ["Mazapán total (g)", M, "int"], ["Relleno total (g)", R, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada hueso de santo lleva unos 15 g de mazapán y 8 g de relleno de yema. El mazapán va a partes iguales de <strong>almendra molida y azúcar</strong>, que se hace almíbar con agua: un 44 % de almendra, un 44 % de azúcar y un 12 % de agua. El relleno es la mitad de su peso en yema (una yema pesa unos 18 g), con un 35 % de azúcar y un 15 % de agua para el almíbar. El baño lleva unos 4 g de azúcar glas por hueso, desleído con un poco de agua o limón.</p>
<code class="formula">mazapán = huesos × 15 g → almendra = azúcar = 44 %<br>relleno = huesos × 8 g → yemas = relleno × 0,5 ÷ 18</code>
<h2>Ejemplo</h2>
<p>Para 24 huesos de santo hacen falta 360 g de mazapán: <strong>158 g de almendra molida, 158 g de azúcar y 43 ml de agua</strong>. El relleno lleva 5,3 yemas, 67 g de azúcar y 29 ml de agua, y el baño, 96 g de azúcar glas.</p>
<h2>Consejos</h2>
<p>Haz un almíbar con el azúcar y el agua, añade la almendra fuera del fuego y mezcla hasta tener una pasta; déjala reposar en la nevera unas horas. Para el relleno, haz otro almíbar, déjalo templar, échalo sobre las yemas batidas sin dejar de remover y espésalo a fuego muy suave. Estira el mazapán entre dos papeles, corta rectángulos de 7 × 5 cm, enróllalos en un palo redondo y déjalos secar un día. Rellénalos con una manga y báñalos en el glaseado.</p>
""",
        "faq": [
            ("¿Cuándo se comen los huesos de santo?", "En torno al 1 de noviembre, el día de Todos los Santos, sobre todo en Madrid y el centro de España, junto con los buñuelos de viento y los panellets en Cataluña."),
            ("¿Por qué se agrieta el mazapán al enrollarlo?", "Porque está demasiado seco o frío. Amásalo un poco con las manos para que se temple y, si sigue agrietándose, añade unas gotas de agua o clara."),
            ("¿Se pueden rellenar de otra cosa?", "Sí: además de la yema, se hacen de chocolate, de crema de castaña, de fresa o de coco."),
        ],
        "relacionadas": ["mazapan-casero-cantidades", "masa-panellets", "masa-bunuelos-cantidades", "turron-casero-proporciones"],
    },
    {
        "slug": "masa-roscos-de-vino",
        "titulo": "Calculadora de roscos de vino caseros",
        "titulo_seo": "Ingredientes para roscos de vino caseros según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, el vino, el aceite, el azúcar, el anís en grano y el ajonjolí para hacer roscos de vino caseros según las unidades.",
        "palabras": ["roscos de vino receta", "roscos de vino caseros", "roscos de vino cantidades", "roscos de vino andaluces", "como hacer roscos de vino", "dulces de navidad caseros"],
        "intro": "Pon cuántos roscos quieres. Son los roscos de vino dulce, aceite y anís típicos de la Navidad en Andalucía, Castilla y Extremadura, que se rebozan en azúcar glas al salir del horno. Cada rosco lleva unos 25 g de masa.",
        "campos": [
            {"id": "n", "etiqueta": "Número de roscos", "valor": 30, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántos roscos quieres.";
var M = n * 25, H = M / 1.65;
return [["Harina de trigo (g)", H, "int"], ["Vino dulce o moscatel (ml)", H * 0.2, "int"], ["Aceite de oliva (ml)", H * 0.22, "int"],
        ["Azúcar (g)", H * 0.2, "int"], ["Anís en grano o matalahúva (g)", H * 0.01, "num"], ["Ajonjolí o sésamo (g)", H * 0.02, "num"],
        ["Azúcar glas para rebozar (g)", n * 4, "int"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada rosco lleva unos 25 g de masa. La masa va en proporción a la harina: por cada 100 g de harina, <strong>20 ml de vino dulce, 22 ml de aceite de oliva y 20 g de azúcar</strong>, con 1 g de anís en grano y 2 g de ajonjolí. Es la receta de medio kilo de harina, un vaso pequeño de vino y otro de aceite, que da unos 33 roscos. Para rebozarlos, unos 4 g de azúcar glas por rosco.</p>
<code class="formula">masa = roscos × 25 g<br>harina = masa ÷ 1,65<br>vino = harina × 0,2 · aceite = harina × 0,22</code>
<h2>Ejemplo</h2>
<p>Para 30 roscos hacen falta 750 g de masa: <strong>455 g de harina, 91 ml de vino dulce, 100 ml de aceite y 91 g de azúcar</strong>, con 4,5 g de anís en grano y 9,1 g de ajonjolí. Para rebozarlos, 120 g de azúcar glas.</p>
<h2>Consejos</h2>
<p>Fríe el aceite con una cáscara de naranja o limón, retírala y deja que se temple; así quita el sabor crudo del aceite. Tuesta un poco el anís y el ajonjolí en una sartén, mézclalos con el aceite, el vino y el azúcar, y añade la harina hasta tener una masa que no se pegue a las manos. Haz bolitas, aplánalas, ábreles un agujero en el centro con el dedo y hornéalas a 180 °C unos 15-20 minutos, hasta que estén apenas doradas por debajo. Rebózalas en azúcar glas cuando estén templadas.</p>
""",
        "faq": [
            ("¿Qué vino se usa para los roscos?", "Lo tradicional es un vino dulce: moscatel, Pedro Ximénez o vino de Málaga. También se hacen con vino blanco, añadiendo algo más de azúcar a la masa."),
            ("¿Por qué los roscos quedan duros?", "Por exceso de harina o de horno. La masa tiene que quedar blanda y aceitosa, y los roscos se sacan del horno cuando aún están claros por arriba: se endurecen un poco al enfriarse."),
            ("¿Cuánto duran los roscos de vino?", "En una lata o un táper cerrado, unas tres semanas. Por eso son un dulce clásico para tener preparado en Navidad."),
        ],
        "relacionadas": ["masa-tortas-de-aceite", "polvorones-mantecados-cantidades", "masa-rosquillas-fritas", "galletas-caseras-cantidades"],
    },
    {
        "slug": "masa-perrunillas",
        "titulo": "Calculadora de perrunillas extremeñas",
        "titulo_seo": "Ingredientes para perrunillas extremeñas caseras según cuántas quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la harina, la manteca de cerdo, el azúcar, los huevos, la levadura y la canela para hacer perrunillas extremeñas caseras según las unidades.",
        "palabras": ["perrunillas receta", "perrunillas extremeñas", "perrunillas caseras", "perrunillas cantidades", "como hacer perrunillas", "perrunillas con manteca"],
        "intro": "Pon cuántas perrunillas quieres. Son los dulces de manteca de cerdo de Extremadura y Salamanca, parecidos a un mantecado, que se pintan con huevo y se hornean hasta que se agrietan por arriba. Cada perrunilla lleva unos 35 g de masa.",
        "campos": [
            {"id": "n", "etiqueta": "Número de perrunillas", "valor": 30, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántas perrunillas quieres.";
var M = n * 35, H = M / 2.12;
return [["Harina de trigo (g)", H, "int"], ["Manteca de cerdo (g)", H * 0.5, "int"], ["Azúcar (g)", H * 0.4, "int"],
        ["Huevos para la masa (unidades)", H * 0.2 / 50, "num"], ["Levadura química (g)", H * 0.016, "num"], ["Canela molida (g)", H * 0.004, "num"],
        ["Huevos para pintar (unidades)", n / 30, "num"], ["Masa total (g)", M, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada perrunilla lleva unos 35 g de masa. La masa va en proporción a la harina: por cada 100 g de harina, <strong>50 g de manteca de cerdo, 40 g de azúcar y 20 g de huevo</strong>, con 1,6 g de levadura química y una pizca de canela, además de ralladura de limón. Es la receta de 500 g de harina, 250 g de manteca, 200 g de azúcar y 2 huevos, que da unas 30 perrunillas. Para pintarlas, un huevo batido por cada 30.</p>
<code class="formula">masa = perrunillas × 35 g<br>harina = masa ÷ 2,12<br>manteca = harina × 0,5 · azúcar = harina × 0,4</code>
<h2>Ejemplo</h2>
<p>Para 30 perrunillas hacen falta 1.050 g de masa: <strong>495 g de harina, 248 g de manteca, 198 g de azúcar y 2 huevos</strong>, con 7,9 g de levadura y 2 g de canela, y un huevo más para pintarlas.</p>
<h2>Consejos</h2>
<p>La manteca tiene que estar a temperatura ambiente. Bátela con el azúcar hasta que quede una crema blanca, añade los huevos y la ralladura, y después la harina tamizada con la levadura y la canela, mezclando con las manos solo hasta que se una. Haz bolas, aplánalas un poco, píntalas con huevo batido y, si quieres, pon una almendra encima. Hornéalas a 180 °C unos 20 minutos: se agrietan por arriba y tienen que quedar doradas. Déjalas enfriar en la bandeja, porque en caliente se rompen.</p>
""",
        "faq": [
            ("¿Se pueden hacer perrunillas sin manteca de cerdo?", "Sí, con mantequilla o con aceite de oliva suave, aunque cambian la textura y el sabor. La manteca es la que les da su miga arenosa típica."),
            ("¿Por qué se llaman perrunillas?", "No hay una explicación segura. Se suele decir que viene de «perruna», por ser un dulce sencillo y humilde, de pueblo."),
            ("¿Cuánto duran las perrunillas?", "En una lata cerrada, unas dos semanas. Con los días se vuelven más tiernas."),
        ],
        "relacionadas": ["polvorones-mantecados-cantidades", "masa-roscos-de-vino", "galletas-caseras-cantidades", "masa-tortas-de-aceite"],
    },
    {
        "slug": "masa-tejas-almendra",
        "titulo": "Calculadora de tejas de almendra caseras",
        "titulo_seo": "Ingredientes para tejas de almendra caseras según cuántas quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula las claras, el azúcar, la harina, la mantequilla y la almendra laminada para hacer tejas de almendra caseras según las unidades.",
        "palabras": ["tejas de almendra receta", "tejas de almendra caseras", "tejas de almendra cantidades", "tejas de toledo", "como hacer tejas de almendra", "galletas tejas"],
        "intro": "Pon cuántas tejas quieres. Son las galletas finas y curvadas de almendra laminada, típicas de Toledo y de muchas pastelerías, que se doblan sobre un rodillo al salir del horno. Cada teja de unos 7 cm lleva unos 13 g de masa.",
        "campos": [
            {"id": "n", "etiqueta": "Número de tejas", "valor": 25, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n);
if (!(n >= 1)) return "Pon cuántas tejas quieres.";
var M = n * 13, A = M / 3.3;
return [["Azúcar (g)", A, "int"], ["Claras de huevo (unidades)", A * 0.6 / 30, "num"], ["Harina de trigo (g)", A * 0.3, "int"],
        ["Mantequilla derretida (g)", A * 0.4, "int"], ["Almendra laminada (g)", A, "int"], ["Masa total (g)", M, "int"],
        ["Bandejas de horno (unas 12 tejas por bandeja)", Math.ceil(n / 12 - 1e-9), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada teja de unos 7 cm lleva unos 13 g de masa. La masa va en proporción al azúcar: por cada 100 g de azúcar, <strong>60 g de clara (unas 2 claras), 30 g de harina, 40 g de mantequilla derretida y 100 g de almendra laminada</strong>. Es la receta de 2 claras, 100 g de azúcar, 30 g de harina, 40 g de mantequilla y 100 g de almendra, que da unas 25 tejas. Como se extienden mucho en el horno, caben unas 12 por bandeja.</p>
<code class="formula">masa = tejas × 13 g<br>azúcar = almendra = masa ÷ 3,3<br>claras = azúcar × 0,6 ÷ 30 g</code>
<h2>Ejemplo</h2>
<p>Para 25 tejas hacen falta 325 g de masa: <strong>98 g de azúcar, 2 claras, 30 g de harina, 39 g de mantequilla y 98 g de almendra laminada</strong>, en 3 bandejas.</p>
<h2>Consejos</h2>
<p>Mezcla las claras con el azúcar sin montarlas, solo hasta que se disuelva un poco, añade la harina, la mantequilla derretida y templada y, por último, la almendra. Deja reposar la masa media hora en la nevera. Pon cucharaditas muy separadas sobre papel de horno y aplástalas con un tenedor mojado hasta que queden finas. Hornea a 180 °C unos 6-8 minutos, hasta que los bordes estén dorados, y dóblalas enseguida sobre un rodillo o una botella: en unos segundos se endurecen y ya no se pueden curvar.</p>
""",
        "faq": [
            ("¿Por qué se rompen las tejas al doblarlas?", "Porque se han enfriado. Hay que doblarlas nada más salir del horno; si se endurecen, mete la bandeja un minuto más en el horno para que se ablanden."),
            ("¿Qué hago con las claras que sobran de otras recetas?", "Las tejas son una de las mejores formas de aprovecharlas, junto con el merengue y los macarons. Las claras se pueden congelar y usar después."),
            ("¿Cómo se conservan crujientes?", "En una lata bien cerrada, lejos de la humedad. Si se ablandan, un par de minutos en el horno las recupera."),
        ],
        "relacionadas": ["merengue-proporciones", "galletas-caseras-cantidades", "masa-panellets", "turron-casero-proporciones"],
    },
    {
        "slug": "masa-carbayones",
        "titulo": "Calculadora de carbayones de Oviedo",
        "titulo_seo": "Ingredientes para carbayones de Oviedo caseros según cuántos quieres",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el hojaldre, la almendra molida, el azúcar, los huevos y el azúcar glas del baño para hacer carbayones de Oviedo caseros según las unidades.",
        "palabras": ["carbayones receta", "carbayones de oviedo", "carbayones caseros", "carbayones cantidades", "como hacer carbayones", "dulces asturianos de almendra"],
        "intro": "Pon cuántos carbayones quieres. Son los pasteles de Oviedo con una base de hojaldre rellena de crema de almendra y cubierta con un baño de yema y otro de azúcar. Cada carbayón lleva unos 25 g de hojaldre, 35 g de relleno y un baño de unos 10 g.",
        "campos": [
            {"id": "n", "etiqueta": "Número de carbayones", "valor": 12, "paso": 1, "min": 1},
            {"id": "lam", "etiqueta": "Peso de una lámina de hojaldre", "valor": 275, "paso": "any", "min": 1, "unidad": "g"},
        ],
        "calculo": r"""
var n = Math.round(v.n), lam = +v.lam;
if (!(n >= 1 && lam > 0)) return "Pon cuántos carbayones quieres y el peso de la lámina de hojaldre.";
var Hj = n * 25, R = n * 35;
return [["Hojaldre (g)", Hj, "int"], ["Láminas de hojaldre", Math.ceil(Hj / lam - 1e-9), "int"],
        ["Almendra molida (g)", R * 0.4, "int"], ["Azúcar para el relleno (g)", R * 0.35, "int"], ["Huevos para el relleno (unidades)", R * 0.25 / 50, "num"],
        ["Yemas para el baño de yema", n / 6, "num"], ["Azúcar glas para el baño (g)", n * 8, "int"], ["Zumo de limón o agua para el baño (ml)", n * 1.6, "num"],
        ["Relleno total (g)", R, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada carbayón lleva unos 25 g de hojaldre y 35 g de relleno. El relleno es un 40 % de <strong>almendra molida</strong>, un 35 % de azúcar y un 25 % de huevo batido, con un poco de licor o ralladura de limón si quieres. Por encima lleva primero una capa fina de yema (una yema por cada 6 carbayones) y luego un baño de azúcar glas desleído con zumo de limón: unos 8 g de azúcar glas y 1,6 ml de zumo por pastel.</p>
<code class="formula">hojaldre = carbayones × 25 g<br>relleno = carbayones × 35 g → almendra 40 %, azúcar 35 %, huevo 25 %</code>
<h2>Ejemplo</h2>
<p>Para 12 carbayones hacen falta <strong>300 g de hojaldre (2 láminas de 275 g)</strong> y 420 g de relleno: 168 g de almendra molida, 147 g de azúcar y 2,1 huevos. El baño lleva 2 yemas, 96 g de azúcar glas y 19 ml de zumo de limón.</p>
<h2>Consejos</h2>
<p>Forra moldes de tartaleta ovalados o de magdalena con el hojaldre estirado fino y pínchalo. Bate los huevos con el azúcar, añade la almendra y llena los moldes hasta casi arriba. Hornea a 180 °C unos 20-25 minutos, hasta que el relleno esté cuajado y dorado. Ya fríos, pinta la parte de arriba con la yema y, cuando se seque, cubre con el glaseado de azúcar glas y limón, que tiene que quedar espeso y blanco. Déjalos secar una hora antes de servirlos.</p>
""",
        "faq": [
            ("¿Por qué se llaman carbayones?", "Por el carbayu, el roble en asturiano. Carbayón es también el gentilicio popular de los habitantes de Oviedo, por un gran roble que había en el centro de la ciudad. El pastel se creó en Oviedo en los años veinte."),
            ("¿Se pueden hacer sin el baño de yema?", "Sí, con solo el glaseado de azúcar quedan bien, aunque el doble baño es el de la receta tradicional y les da su color amarillo debajo del blanco."),
            ("¿Qué moldes se usan?", "Moldes pequeños ovalados, de tipo barquita o tartaleta. Si no tienes, sirven los de magdalena o los de muffin."),
        ],
        "relacionadas": ["masa-casadielles", "masa-croissant-hojaldre", "masa-miguelitos", "masa-tarta-de-santiago"],
    },
    {
        "slug": "masa-tarta-de-santiago",
        "titulo": "Calculadora de tarta de Santiago según el molde",
        "titulo_seo": "Ingredientes para tarta de Santiago casera según el tamaño del molde",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula la almendra molida, el azúcar, los huevos, la canela, el limón y el azúcar glas para hacer una tarta de Santiago casera según el molde.",
        "palabras": ["tarta de santiago receta", "tarta de santiago casera", "tarta de santiago cantidades", "tarta de almendra gallega", "como hacer tarta de santiago", "tarta de santiago molde 24"],
        "intro": "Elige la forma del molde y pon sus medidas. La tarta de Santiago es la tarta gallega de almendra, azúcar y huevo, sin harina ni mantequilla, que se decora con la cruz de Santiago en azúcar glas. La receta de base es para un molde redondo de 24 cm.",
        "campos": [
            {"id": "f", "etiqueta": "Forma del molde", "tipo": "opciones", "valor": "red",
             "opciones": [("red", "Redondo"), ("rect", "Cuadrado o rectangular")]},
            {"id": "d", "etiqueta": "Diámetro", "valor": 24, "paso": "any", "min": 1, "unidad": "cm",
             "segun": {"f": {"rect": "Largo"}}},
            {"id": "a", "etiqueta": "Ancho", "valor": 20, "paso": "any", "min": 1, "unidad": "cm",
             "segun": {"f": {"red": None}}},
        ],
        "calculo": r"""
var d = +v.d, a = +v.a, area;
if (v.f === "rect") { if (!(d > 0 && a > 0)) return "Pon el largo y el ancho del molde."; area = d * a; }
else { if (!(d > 0)) return "Pon el diámetro del molde."; area = Math.PI * d * d / 4; }
var k = area / (Math.PI * 144);
return [["Almendra molida cruda (g)", 250 * k, "int"], ["Azúcar (g)", 250 * k, "int"], ["Huevos (unidades)", 5 * k, "num"],
        ["Canela molida (g)", 1.5 * k, "num"], ["Ralladura de limón (limones)", k, "num"], ["Azúcar glas para decorar (g)", 20 * k, "int"],
        ["Superficie del molde (cm²)", area, "int"], ["Veces la receta base (molde de 24 cm)", k, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La receta de base es para un molde redondo de 24 cm, que tiene 452 cm² de superficie: <strong>250 g de almendra molida, 250 g de azúcar y 5 huevos</strong>, con 1,5 g de canela (media cucharadita) y la ralladura de un limón, y unos 20 g de azúcar glas para decorar. Para otro molde se multiplica todo por la relación entre su superficie y la del molde de base, de modo que la tarta sale con la misma altura, unos 2,5 a 3 cm.</p>
<code class="formula">superficie redonda = π × diámetro² ÷ 4<br>superficie rectangular = largo × ancho<br>factor = superficie ÷ 452,4 cm²</code>
<h2>Ejemplo</h2>
<p>Un molde redondo de 20 cm tiene 314 cm², 0,69 veces el de base: lleva <strong>174 g de almendra, 174 g de azúcar y 3,5 huevos</strong>, con 1 g de canela y 14 g de azúcar glas para decorar.</p>
<h2>Consejos</h2>
<p>Bate los huevos con el azúcar hasta que blanqueen y doblen su volumen, añade la ralladura y la canela y después la almendra con movimientos envolventes. Vierte la masa en el molde engrasado y forrado con papel en la base, y hornea a 180 °C unos 30-35 minutos, hasta que esté dorada y al pinchar salga limpio. Cuando esté fría, pon en el centro una plantilla de papel con la cruz de Santiago, espolvorea el azúcar glas por toda la superficie y retira la plantilla con cuidado.</p>
""",
        "faq": [
            ("¿La tarta de Santiago lleva harina?", "No. La receta tradicional es solo almendra, azúcar y huevo, así que es apta para celíacos si la almendra no tiene trazas de gluten. Algunas versiones llevan una base fina de masa quebrada, pero la más conocida no."),
            ("¿Qué almendra se usa?", "Almendra cruda molida, a ser posible marcona o de buena calidad. Si la mueles en casa, que no quede muy fina para que la tarta tenga algo de textura."),
            ("¿Tiene denominación de origen?", "Sí, es Indicación Geográfica Protegida desde 2010. Para llevar el sello tiene que elaborarse en Galicia y llevar al menos un 33 % de almendra."),
        ],
        "relacionadas": ["bizcocho-molde-cantidades", "cambiar-molde-receta", "masa-quesada-pasiega", "mazapan-casero-cantidades"],
    },
    {
        "slug": "coste-luz-por-receta-horno",
        "titulo": "Cuánto cuesta en luz una receta al horno",
        "titulo_seo": "Coste de luz de una receta al horno: precalentado, cocción y precio por ración",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto cuesta en luz hacer una receta al horno eléctrico según la potencia, los minutos de precalentado y de cocción, y el coste por ración.",
        "palabras": ["cuanto cuesta encender el horno", "coste luz horno receta", "cuanto gasta el horno en una hora", "precio hacer bizcocho horno luz", "coste horno por receta", "cuanto cuesta hornear", "gasto horno electrico receta"],
        "intro": "Pon la potencia del horno (viene en la etiqueta de la puerta o en el manual), los minutos que lo precalientas y los de cocción, y cuántas raciones salen de la receta.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia del horno", "valor": 2500, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Los hornos domésticos suelen tener entre 2.000 y 3.500 W."},
            {"id": "pre", "etiqueta": "Minutos de precalentado", "valor": 10, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "coc", "etiqueta": "Minutos de cocción", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "fr", "etiqueta": "Temperatura de la receta", "tipo": "opciones", "valor": "0.5",
             "opciones": [("0.4", "Baja: 150-170 °C (resistencias encendidas alrededor del 40 % del tiempo)"), ("0.5", "Media: 180-200 °C (alrededor del 50 %)"), ("0.65", "Alta: 220-250 °C o gratinar (alrededor del 65 %)")]},
            {"id": "rac", "etiqueta": "Raciones que salen", "valor": 4, "paso": 1, "min": 1},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = +v.w, pre = +v.pre || 0, coc = +v.coc, f = Number(v.fr), rac = Math.round(+v.rac), p = +v.p;
if (!(w > 0)) return "Pon la potencia del horno en vatios.";
if (pre < 0) return "El precalentado no puede ser negativo.";
if (!(coc > 0)) return "Pon los minutos de cocción.";
if (!(f > 0)) return "Elige la temperatura de la receta.";
if (!(rac >= 1)) return "Pon cuántas raciones salen.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var kp = w / 1000 * pre / 60, kc = w / 1000 * f * coc / 60, k = kp + kc;
return [["Coste de la receta", k * p, "eur"], ["Coste por ración", k * p / rac, "eur"], ["Consumo total (kWh)", k, "num"], ["Del precalentado (kWh)", kp, "num"],
  ["De la cocción (kWh)", kc, "num"], ["Coste del precalentado", kp * p, "eur"], ["Ahorro si apagas el horno 5 minutos antes", w / 1000 * f * Math.min(5, coc) / 60 * p, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh del precalentado = potencia (W) ÷ 1.000 × minutos ÷ 60<br>kWh de la cocción = potencia (W) ÷ 1.000 × fracción encendida × minutos ÷ 60<br>coste por ración = (kWh totales × precio) ÷ raciones</code>
<p>Mientras precalienta, el horno va a toda potencia. Cuando llega a la temperatura, el termostato enciende y apaga las resistencias para mantenerla: cuanto más alta es la temperatura, más tiempo pasan encendidas, porque el horno pierde más calor. La fracción elegida es una aproximación de ese tiempo encendido.</p>
<h2>Ejemplo</h2>
<p>Una receta de 45 minutos a 180 °C en un horno de 2.500 W, con 10 minutos de precalentado: 2,5 × 10 ÷ 60 = 0,42 kWh de precalentado y 2,5 × 0,5 × 45 ÷ 60 = 0,94 kWh de cocción. En total, 1,35 kWh: <strong>unos 20 céntimos</strong> a 0,15 €/kWh, 5 céntimos por ración si salen cuatro.</p>
<h2>Cómo interpretarlo</h2>
<p>Hornear sale más barato de lo que parece, pero el precalentado pesa mucho en las recetas cortas: en unas galletas de 12 minutos puede ser casi la mitad del gasto. Para ahorrar, aprovecha cada encendido para hornear varias cosas a la vez, no abras la puerta durante la cocción y apaga el horno unos minutos antes de acabar, que el calor residual termina el trabajo. Muchas recetas de asados y guisos al horno no necesitan precalentado.</p>
""",
        "faq": [
            ("¿Cuánto cuesta encender el horno una hora?", "Un horno de 2.500 W a 180-200 °C gasta de media 1,2 a 1,5 kWh en una hora, contando el precalentado: entre 18 y 23 céntimos a 0,15 €/kWh."),
            ("¿Cuánto cuesta en luz hacer un bizcocho?", "Un bizcocho de 35-40 minutos a 180 °C con 10 de precalentado gasta alrededor de 1,2 kWh, unos 18 céntimos a 0,15 €/kWh."),
            ("¿Gasta menos el horno con ventilador?", "Suele poder hornearse a unos 20 °C menos y a veces en menos tiempo, así que gasta algo menos para la misma receta."),
        ],
        "relacionadas": ["consumo-horno-electrico-anual", "coste-receta-racion", "horno-convencional-ventilador", "coste-cocinar-induccion-gas"],
    },
    {
        "slug": "coste-luz-freidora-aire-receta",
        "titulo": "Cuánto cuesta en luz una receta en la freidora de aire frente al horno",
        "titulo_seo": "Freidora de aire u horno: cuánto cuesta en luz cada receta y cuánto ahorras",
        "categoria": "cocina-y-recetas",
        "descripcion": "Compara cuánto cuesta en luz hacer una receta en la freidora de aire y en el horno eléctrico, con el precalentado y las tandas, y cuánto ahorras con cada uno.",
        "palabras": ["freidora de aire o horno que gasta mas", "coste luz freidora de aire receta", "freidora de aire vs horno consumo", "cuanto cuesta usar la airfryer", "ahorro freidora de aire horno", "airfryer o horno luz", "freidora de aire ahorra luz"],
        "intro": "Pon la potencia y los minutos de la receta en cada aparato. Si en la freidora no cabe todo de una vez, pon cuántas tandas tienes que hacer.",
        "campos": [
            {"id": "wf", "etiqueta": "Potencia de la freidora de aire", "valor": 1500, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "pf", "etiqueta": "Precalentado de la freidora", "valor": 3, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "mf", "etiqueta": "Minutos de cada tanda en la freidora", "valor": 15, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "tf", "etiqueta": "Tandas en la freidora", "valor": 1, "paso": 1, "min": 1},
            {"id": "wh", "etiqueta": "Potencia del horno", "valor": 2500, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "ph", "etiqueta": "Precalentado del horno", "valor": 10, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "mh", "etiqueta": "Minutos de cocción en el horno", "valor": 25, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var wf = +v.wf, pf = +v.pf || 0, mf = +v.mf, tf = Math.round(+v.tf), wh = +v.wh, ph = +v.ph || 0, mh = +v.mh, p = +v.p;
if (!(wf > 0) || !(wh > 0)) return "Pon la potencia de la freidora y la del horno.";
if (!(mf > 0) || !(mh > 0)) return "Pon los minutos de la receta en cada aparato.";
if (!(tf >= 1)) return "Las tandas tienen que ser al menos 1.";
if (pf < 0 || ph < 0) return "El precalentado no puede ser negativo.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var kf = wf / 1000 * (pf + 0.7 * mf * tf) / 60, kh = wh / 1000 * (ph + 0.5 * mh) / 60, d = (kh - kf) * p;
var gana = kf < kh ? "La freidora de aire" : kf > kh ? "El horno" : "Gastan lo mismo";
return [["Más barato", gana, "texto"], ["Coste en la freidora de aire", kf * p, "eur"], ["Coste en el horno", kh * p, "eur"],
  [d >= 0 ? "Ahorro con la freidora" : "Ahorro con el horno", Math.abs(d), "eur"], ["Diferencia de consumo", kh > 0 ? Math.abs(kh - kf) / Math.max(kh, kf) * 100 : 0, "pct"],
  ["Consumo de la freidora (kWh)", kf, "num"], ["Consumo del horno (kWh)", kh, "num"], ["Ahorro al año si la haces una vez a la semana", Math.abs(d) * 52, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh de la freidora = potencia ÷ 1.000 × (precalentado + 0,7 × minutos × tandas) ÷ 60<br>kWh del horno = potencia ÷ 1.000 × (precalentado + 0,5 × minutos) ÷ 60</code>
<p>Durante el precalentado los dos van a toda potencia. Después, el termostato enciende y apaga la resistencia: se supone que en la freidora está encendida alrededor del 70 % del tiempo y en el horno, a 180-200 °C, alrededor del 50 %. La freidora pierde más calor en proporción por su ventilador y su cesta abierta, pero calienta un espacio mucho más pequeño y en menos tiempo.</p>
<h2>Ejemplo</h2>
<p>Unas patatas o unos nuggets: 15 minutos en una freidora de 1.500 W con 3 de precalentado gastan 1,5 × (3 + 0,7 × 15) ÷ 60 = 0,34 kWh, unos 5 céntimos. En un horno de 2.500 W, 25 minutos con 10 de precalentado gastan 2,5 × (10 + 0,5 × 25) ÷ 60 = 0,94 kWh, unos 14 céntimos. La freidora <strong>ahorra unos 9 céntimos</strong>, un 64 % menos de luz.</p>
<h2>Cómo interpretarlo</h2>
<p>Para raciones de una o dos personas, la freidora de aire casi siempre gana. Si para una familia tienes que hacer tres o cuatro tandas, o si la receta necesita un molde grande, el horno puede salir igual o más barato, sobre todo si aprovechas para hornear varias cosas a la vez. Son estimaciones: con un enchufe medidor puedes ver el consumo real de tus aparatos.</p>
""",
        "faq": [
            ("¿Ahorra luz la freidora de aire frente al horno?", "Sí, para cantidades pequeñas: suele gastar entre la mitad y un tercio, porque tiene menos potencia, precalienta antes y cocina más rápido."),
            ("¿Cuándo sale más barato el horno?", "Cuando hay que hacer muchas tandas en la freidora o cuando el horno se aprovecha para varias bandejas a la vez."),
            ("¿Cómo paso una receta del horno a la freidora de aire?", "Como regla general, baja unos 20 °C la temperatura y acorta el tiempo entre un 20 y un 25 %. En la calculadora de horno a freidora de aire lo tienes paso a paso."),
        ],
        "relacionadas": ["freidora-de-aire", "coste-luz-por-receta-horno", "consumo-freidora-aire-anual", "coste-cocinar-induccion-gas"],
    },
    {
        "slug": "coste-luz-olla-lenta-receta",
        "titulo": "Cuánto cuesta en luz un guiso en la olla lenta frente a la vitrocerámica",
        "titulo_seo": "Olla lenta o vitrocerámica: cuánto cuesta en luz un guiso y cuál gasta menos",
        "categoria": "cocina-y-recetas",
        "descripcion": "Compara cuánto cuesta en luz un guiso de horas en la olla lenta (slow cooker) y en la vitrocerámica o la inducción, y cuánto ahorras al año.",
        "palabras": ["olla lenta consumo", "cuanto gasta una olla lenta", "slow cooker consumo luz", "olla lenta o vitroceramica", "coste luz guiso", "crock pot consumo", "olla de coccion lenta gasta mucho"],
        "intro": "Pon la potencia y las horas de la olla lenta, y lo que tardarías con el mismo guiso en el fuego. Si cocinas con inducción, cambia la potencia y el porcentaje de tiempo encendido.",
        "campos": [
            {"id": "wo", "etiqueta": "Potencia de la olla lenta", "valor": 200, "paso": "any", "min": 0, "unidad": "W", "ayuda": "La que pone la etiqueta para el modo que uses: suele ser de 150 a 250 W en bajo y de 250 a 350 W en alto."},
            {"id": "ho", "etiqueta": "Horas en la olla lenta", "valor": 8, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "wv", "etiqueta": "Potencia del fuego de la vitrocerámica", "valor": 1800, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "cv", "etiqueta": "Minutos a toda potencia para que rompa a hervir", "valor": 10, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "mv", "etiqueta": "Minutos de cocción a fuego lento", "valor": 120, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "fv", "etiqueta": "Tiempo encendido a fuego lento", "valor": 40, "paso": "any", "min": 1, "max": 100, "unidad": "%", "ayuda": "A fuego bajo el fuego se enciende y apaga solo; un 30-40 % es lo habitual."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "n", "etiqueta": "Guisos al mes", "valor": 4, "paso": 1, "min": 0},
        ],
        "calculo": r"""
var wo = +v.wo, ho = +v.ho, wv = +v.wv, cv = +v.cv || 0, mv = +v.mv, fv = +v.fv / 100, p = +v.p, n = +v.n || 0;
if (!(wo > 0) || !(ho > 0)) return "Pon la potencia y las horas de la olla lenta.";
if (!(wv > 0) || !(mv > 0)) return "Pon la potencia del fuego y los minutos de cocción.";
if (!(fv > 0 && fv <= 1)) return "El tiempo encendido tiene que estar entre el 1 y el 100 %.";
if (cv < 0 || !(p >= 0) || n < 0) return "Los minutos, el precio y los guisos no pueden ser negativos.";
var ko = wo / 1000 * ho * 0.8, kv = wv / 1000 * (cv + fv * mv) / 60, d = (kv - ko) * p;
return [["Más barato", ko < kv ? "La olla lenta" : ko > kv ? "La vitrocerámica" : "Gastan lo mismo", "texto"],
  ["Coste en la olla lenta", ko * p, "eur"], ["Coste en la vitrocerámica", kv * p, "eur"],
  [d >= 0 ? "Ahorro por guiso con la olla lenta" : "Ahorro por guiso con la vitrocerámica", Math.abs(d), "eur"],
  ["Consumo de la olla lenta (kWh)", ko, "num"], ["Consumo de la vitrocerámica (kWh)", kv, "num"],
  ["Diferencia al año", Math.abs(d) * n * 12, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh de la olla lenta = potencia ÷ 1.000 × horas × 0,8<br>kWh de la vitrocerámica = potencia ÷ 1.000 × (minutos hasta hervir + % encendido × minutos a fuego lento) ÷ 60<br>coste = kWh × precio de la luz</code>
<p>La olla lenta tiene poca potencia pero está muchas horas encendida. Se toma que, de media, consume un 80 % de su potencia nominal, porque al llegar a temperatura muchas regulan o pasan a mantener caliente. En la vitrocerámica, el fuego va a tope hasta que rompe a hervir y luego se enciende y apaga solo para mantener el hervor suave.</p>
<h2>Ejemplo</h2>
<p>Un cocido de 8 horas en una olla lenta de 200 W gasta 0,2 × 8 × 0,8 = 1,28 kWh: <strong>19 céntimos</strong>. En un fuego de 1.800 W, 10 minutos a tope y 2 horas a fuego lento con el 40 % del tiempo encendido gastan 1,8 × (10 + 48) ÷ 60 = 1,74 kWh: <strong>26 céntimos</strong>. La olla lenta ahorra unos 7 céntimos por guiso, unos 3,3 € al año con cuatro guisos al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>La diferencia de luz es pequeña: la ventaja de la olla lenta es sobre todo que se queda sola mientras trabajas. Si el guiso es corto (una hora en el fuego) o usas la olla en alto muchas horas, puede salir más cara. La olla exprés es la que menos gasta, porque reduce el tiempo a la tercera parte. Para saber lo que gastan tus aparatos de verdad, usa un enchufe medidor.</p>
""",
        "faq": [
            ("¿Gasta mucho una olla lenta?", "No. Con 150 a 250 W en bajo, un guiso de 8 horas gasta de 1 a 1,6 kWh, entre 15 y 25 céntimos con la luz a 0,15 €/kWh."),
            ("¿Qué gasta más, la olla lenta en alto o en bajo?", "En alto consume más por hora pero el guiso tarda menos. Al final la energía es parecida; en bajo la carne suele quedar más tierna."),
            ("¿Y la olla exprés?", "Gasta menos que las dos, porque cocina el mismo guiso en la tercera o la cuarta parte del tiempo."),
        ],
        "relacionadas": ["coste-luz-por-receta-horno", "coste-cocinar-induccion-gas", "consumo-vitroceramica-anual", "coste-luz-freidora-aire-receta"],
    },
    {
        "slug": "coste-luz-panificadora-pan",
        "titulo": "Cuánto cuesta hacer pan en la panificadora frente a comprarlo",
        "titulo_seo": "Panificadora: cuánto cuesta en luz e ingredientes cada pan y cuánto ahorras frente a comprarlo",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto cuesta un pan hecho en la panificadora con la luz y los ingredientes, cuánto ahorras frente al pan comprado y cuándo amortizas la máquina.",
        "palabras": ["cuanto gasta una panificadora", "panificadora consumo luz", "sale a cuenta la panificadora", "coste pan casero panificadora", "pan casero o comprado precio", "panificadora ahorro", "cuanto cuesta hacer pan en casa"],
        "intro": "Pon lo que gasta tu panificadora en un ciclo completo, los ingredientes de un pan y lo que pagas por el pan que compras.",
        "campos": [
            {"id": "kw", "etiqueta": "Consumo de un ciclo completo", "valor": 0.4, "paso": "any", "min": 0, "unidad": "kWh", "ayuda": "Muchas panificadoras gastan de 0,3 a 0,6 kWh por pan: amasado, levado y horneado. Lo puedes medir con un enchufe medidor."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "h", "etiqueta": "Harina por pan", "valor": 500, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "ph", "etiqueta": "Precio de la harina", "valor": 0.9, "paso": "any", "min": 0, "unidad": "€/kg"},
            {"id": "o", "etiqueta": "Resto de ingredientes por pan (levadura, sal, aceite…)", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pp", "etiqueta": "Peso del pan que sale", "valor": 750, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "pc", "etiqueta": "Precio del pan que compras", "valor": 3, "paso": "any", "min": 0, "unidad": "€/kg"},
            {"id": "s", "etiqueta": "Panes a la semana", "valor": 2, "paso": "any", "min": 0},
            {"id": "m", "etiqueta": "Precio de la panificadora", "valor": 90, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var kw = +v.kw, p = +v.p, h = +v.h / 1000, ph = +v.ph, o = +v.o || 0, pp = +v.pp / 1000, pc = +v.pc, s = +v.s || 0, m = +v.m || 0;
if (!(kw >= 0) || !(p >= 0)) return "El consumo y el precio de la luz no pueden ser negativos.";
if (!(h > 0) || !(ph >= 0) || o < 0) return "Pon la harina por pan y su precio.";
if (!(pp > 0)) return "Pon el peso del pan que sale.";
if (!(pc >= 0)) return "Pon el precio del pan que compras.";
var luz = kw * p, ing = h * ph + o, c = luz + ing, cc = pp * pc, d = cc - c;
var r = [["Coste de un pan en la panificadora", c, "eur"], ["Precio del mismo peso de pan comprado", cc, "eur"],
  [d >= 0 ? "Ahorro por pan" : "Sobrecoste por pan", Math.abs(d), "eur"], ["Coste por kilo del pan casero", c / pp, "eur"],
  ["De ese coste, luz", luz, "eur"], ["De ese coste, ingredientes", ing, "eur"]];
if (s > 0) r.push([d >= 0 ? "Ahorro al año" : "Sobrecoste al año", Math.abs(d) * s * 52, "eur"]);
if (m > 0 && d > 0) { r.push(["Panes para amortizar la máquina", Math.ceil(m / d), "int"]); if (s > 0) r.push(["Semanas para amortizarla", m / d / s, "num"]); }
else if (m > 0) r.push(["Amortización", "Con estos precios la máquina no se amortiza", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">luz = kWh del ciclo × precio de la luz<br>coste del pan = luz + harina × precio de la harina + resto de ingredientes<br>ahorro = peso del pan × precio del pan comprado − coste del pan<br>panes para amortizar = precio de la máquina ÷ ahorro por pan</code>
<p>Un ciclo de una panificadora dura de 2,5 a 3,5 horas, pero la resistencia solo funciona a tope durante el horneado, así que el gasto real suele quedarse entre 0,3 y 0,6 kWh por pan.</p>
<h2>Ejemplo</h2>
<p>Un pan de 750 g con 500 g de harina a 0,90 €/kg: 0,45 € de harina, 0,15 € del resto y 0,4 kWh × 0,15 = 0,06 € de luz. En total, <strong>0,66 €</strong> (0,88 € el kilo). El mismo peso de pan a 3 €/kg cuesta 2,25 €: se ahorran 1,59 € por pan, unos 165 € al año con dos panes a la semana. Una panificadora de 90 € se amortiza en 57 panes, unas 28 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>La luz es la parte más pequeña del coste: lo que más pesa es la harina. El ahorro depende sobre todo del pan con el que compares: frente a una barra de supermercado a 1-1,5 €/kg apenas hay diferencia, pero frente a un pan de panadería o de molde especial a 3-5 €/kg sí. Si haces pan integral o de semillas, sube el precio de la harina y del resto de ingredientes.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta una panificadora?", "Entre 0,3 y 0,6 kWh por pan en un ciclo completo, de 5 a 9 céntimos con la luz a 0,15 €/kWh."),
            ("¿Sale más barato hacer pan en la panificadora o en el horno?", "Para un solo pan, la panificadora suele gastar menos luz que el horno, que tiene que calentar un espacio mucho mayor. Si horneas varios panes a la vez, el horno se iguala."),
            ("¿Cuánto tarda en amortizarse una panificadora?", "Depende del pan con el que compares y de cuántos hagas. Haciendo dos panes a la semana y comparando con pan de panadería, suele amortizarse en menos de un año."),
        ],
        "relacionadas": ["masa-pan-de-molde-cantidades", "coste-luz-por-receta-horno", "coste-luz-olla-lenta-receta", "porcentaje-panadero"],
    },
    {
        "slug": "coste-luz-yogurtera-yogur",
        "titulo": "Cuánto cuesta hacer yogur en la yogurtera y el precio por yogur",
        "titulo_seo": "Yogurtera: cuánto cuesta en luz cada tanda y el precio por yogur frente a comprarlos",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto gasta en luz la yogurtera, el precio de cada yogur casero con la leche y el fermento, y cuánto ahorras frente a comprarlos.",
        "palabras": ["cuanto gasta una yogurtera", "yogurtera consumo luz", "precio yogur casero", "sale a cuenta hacer yogur", "coste yogur casero yogurtera", "yogur casero o comprado", "ahorro yogurtera"],
        "intro": "Pon la potencia de la yogurtera, las horas de fermentación, la leche que usas y lo que te cuesta cada yogur comprado.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de la yogurtera", "valor": 20, "paso": "any", "min": 0, "unidad": "W", "ayuda": "Suele ser de 10 a 40 W; la pone la etiqueta de debajo."},
            {"id": "hh", "etiqueta": "Horas de fermentación", "valor": 9, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "l", "etiqueta": "Leche por tanda", "valor": 1, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "pl", "etiqueta": "Precio de la leche", "valor": 1, "paso": "any", "min": 0, "unidad": "€/L"},
            {"id": "f", "etiqueta": "Fermento por tanda (un yogur o un sobre)", "valor": 0.3, "paso": "any", "min": 0, "unidad": "€", "ayuda": "Pon 0 si usas un yogur de la tanda anterior."},
            {"id": "y", "etiqueta": "Yogures por tanda", "valor": 8, "paso": 1, "min": 1},
            {"id": "pc", "etiqueta": "Precio de un yogur comprado", "valor": 0.25, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "s", "etiqueta": "Tandas al mes", "valor": 4, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var w = +v.w, hh = +v.hh, p = +v.p, l = +v.l, pl = +v.pl, f = +v.f || 0, y = Math.round(+v.y), pc = +v.pc, s = +v.s || 0;
if (!(w >= 0) || !(hh >= 0) || !(p >= 0)) return "La potencia, las horas y el precio de la luz no pueden ser negativos.";
if (!(l > 0) || !(pl >= 0) || f < 0) return "Pon la leche por tanda y su precio.";
if (!(y >= 1)) return "Pon cuántos yogures salen en cada tanda.";
if (!(pc >= 0)) return "Pon el precio de un yogur comprado.";
var kwh = w / 1000 * hh, luz = kwh * p, t = luz + l * pl + f, u = t / y, d = pc - u;
var r = [["Precio de cada yogur casero", u, "eur"], ["Coste de una tanda", t, "eur"], ["De ella, luz", luz, "eur"], ["Consumo de una tanda (kWh)", kwh, "num"],
  ["Precio de los mismos yogures comprados", pc * y, "eur"], [d >= 0 ? "Ahorro por yogur" : "Sobrecoste por yogur", Math.abs(d), "eur"]];
if (s > 0) r.push([d >= 0 ? "Ahorro al año" : "Sobrecoste al año", Math.abs(d) * y * s * 12, "eur"], ["Yogures al año", y * s * 12, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh de una tanda = potencia ÷ 1.000 × horas<br>coste de la tanda = kWh × precio de la luz + litros de leche × precio + fermento<br>precio por yogur = coste de la tanda ÷ yogures</code>
<p>Una yogurtera solo mantiene la leche a unos 40-45 °C, así que tiene muy poca potencia y se toma que funciona todo el tiempo a la de la etiqueta.</p>
<h2>Ejemplo</h2>
<p>Una yogurtera de 20 W durante 9 horas gasta 0,18 kWh: menos de <strong>3 céntimos</strong>. Con 1 litro de leche a 1 € y un yogur de 0,30 € como fermento, la tanda de 8 yogures cuesta 1,33 €: <strong>0,17 € por yogur</strong>. Frente a un yogur comprado de 0,25 €, se ahorran 8 céntimos por yogur, unos 32 € al año con cuatro tandas al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>En el yogur casero casi todo el coste es la leche: la luz apenas cuenta. El ahorro crece si usas un yogur de la tanda anterior como fermento o si comparas con yogures griegos, ecológicos o bebibles, que son más caros. Si quieres un yogur más espeso, añade leche en polvo y súmala al resto del coste.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta una yogurtera?", "Muy poca: con 10 a 40 W durante 8 a 12 horas, entre 0,1 y 0,5 kWh por tanda, menos de 8 céntimos con la luz a 0,15 €/kWh."),
            ("¿Se puede usar un yogur casero como fermento para la siguiente tanda?", "Sí, durante varias tandas. Con el tiempo el fermento pierde fuerza y conviene empezar con un yogur comprado o un sobre nuevo."),
            ("¿Cuántos yogures salen con un litro de leche?", "Unos 8 yogures de 125 g, que es lo que suelen tener las yogurteras de vasitos."),
        ],
        "relacionadas": ["coste-luz-panificadora-pan", "coste-luz-olla-lenta-receta", "coste-receta-racion", "coste-luz-por-receta-horno"],
    },
    {
        "slug": "coste-luz-deshidratador-fruta",
        "titulo": "Cuánto cuesta deshidratar fruta en el deshidratador",
        "titulo_seo": "Deshidratador de fruta: cuánto gasta en luz y el precio por kilo de fruta seca",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto gasta en luz el deshidratador, cuántos kilos de fruta seca salen y el precio por kilo frente a comprarla hecha.",
        "palabras": ["cuanto gasta un deshidratador", "deshidratador consumo luz", "coste deshidratar fruta", "precio fruta deshidratada casera", "sale a cuenta deshidratador", "deshidratador kwh", "fruta seca casera coste"],
        "intro": "Pon la potencia del deshidratador, las horas, la fruta fresca que metes y lo que pesa una vez seca. El resultado es el coste por kilo de fruta seca.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia del deshidratador", "valor": 400, "paso": "any", "min": 0, "unidad": "W", "ayuda": "La pone la etiqueta; los de bandejas suelen tener de 250 a 600 W."},
            {"id": "uso", "etiqueta": "Parte del tiempo que calienta la resistencia", "valor": 70, "paso": "any", "min": 0, "max": 100, "unidad": "%", "ayuda": "El termostato apaga y enciende la resistencia. Si no lo sabes, deja 70 %; pon 100 % para el caso más caro."},
            {"id": "hh", "etiqueta": "Horas de secado", "valor": 10, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "kg", "etiqueta": "Fruta fresca, ya pelada y cortada", "valor": 2, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "pf", "etiqueta": "Precio de la fruta fresca", "valor": 2, "paso": "any", "min": 0, "unidad": "€/kg"},
            {"id": "rd", "etiqueta": "Peso que queda después de secar", "valor": 15, "paso": "any", "min": 1, "max": 100, "unidad": "%", "ayuda": "Pesa la fruta antes y después. Si no lo sabes: manzana o pera, 12-15 %; plátano, 20-25 %; tomate, 6-10 %."},
            {"id": "pc", "etiqueta": "Precio de la fruta seca comprada", "valor": 25, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
var w = +v.w, uso = +v.uso, hh = +v.hh, p = +v.p, kg = +v.kg, pf = +v.pf, rd = +v.rd, pc = +v.pc;
if (!(w >= 0) || !(hh >= 0) || !(p >= 0)) return "La potencia, las horas y el precio de la luz no pueden ser negativos.";
if (!(uso >= 0 && uso <= 100)) return "La parte del tiempo que calienta tiene que estar entre 0 y 100 %.";
if (!(kg > 0) || !(pf >= 0)) return "Pon los kilos de fruta fresca y su precio.";
if (!(rd > 0 && rd <= 100)) return "El peso que queda tiene que estar entre 1 y 100 %.";
if (!(pc >= 0)) return "Pon el precio de la fruta seca comprada.";
var kwh = w / 1000 * hh * uso / 100, luz = kwh * p, seca = kg * rd / 100, t = luz + kg * pf, pk = t / seca, d = pc - pk;
return [["Precio por kilo de fruta seca casera", pk, "eur"], ["Fruta seca que sale (gramos)", seca * 1000, "int"], ["Coste de la luz", luz, "eur"], ["Consumo (kWh)", kwh, "num"],
  ["Coste de la fruta fresca", kg * pf, "eur"], ["Coste total de la tanda", t, "eur"], ["Luz por kilo de fruta seca", luz / seca, "eur"],
  [d >= 0 ? "Ahorro por kilo frente a comprarla" : "Sobrecoste por kilo frente a comprarla", Math.abs(d), "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh = potencia ÷ 1.000 × horas × parte del tiempo que calienta<br>fruta seca = kilos frescos × peso que queda ÷ 100<br>precio por kilo seco = (kWh × precio de la luz + kilos frescos × precio de la fruta) ÷ kilos secos</code>
<p>El ventilador del deshidratador consume muy poco: casi todo el gasto es la resistencia, que el termostato enciende y apaga para mantener la temperatura.</p>
<h2>Ejemplo</h2>
<p>Un deshidratador de 400 W que calienta el 70 % del tiempo durante 10 horas gasta 400 ÷ 1.000 × 10 × 0,7 = 2,8 kWh: <strong>0,42 €</strong> con la luz a 0,15 €/kWh. Con 2 kg de manzana a 2 €/kg que se quedan en el 15 % de su peso salen 300 g de fruta seca. La tanda cuesta 4,42 €: <strong>14,73 € por kilo</strong>, unos 10 € menos que comprarla a 25 €/kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Al deshidratar, la fruta pierde casi toda el agua: de 1 kg de manzana quedan unos 120-150 g. Por eso el precio por kilo de fruta seca es muchas veces el de la fresca, y la luz suele pesar bastante menos que la fruta. Sale más a cuenta con fruta de temporada barata, del huerto o a punto de estropearse, y llenando todas las bandejas en cada tanda. Para saber el consumo real, enchufa el deshidratador a un medidor de consumo.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta un deshidratador?", "Uno de 400 W que calienta el 70 % del tiempo gasta unos 0,28 kWh por hora: con 10 horas, 2,8 kWh, unos 42 céntimos con la luz a 0,15 €/kWh."),
            ("¿Cuánto pesa la fruta después de deshidratarla?", "Depende de su agua: la manzana y la pera se quedan en un 12-15 % de su peso, el plátano en un 20-25 % y el tomate en menos del 10 %. Lo más fiable es pesarla antes y después."),
            ("¿Cuántas horas se tarda en deshidratar fruta?", "Entre 6 y 12 horas a unos 55-60 °C para la mayoría de frutas en láminas finas; las piezas gruesas o muy jugosas tardan más."),
        ],
        "relacionadas": ["coste-luz-yogurtera-yogur", "coste-luz-olla-lenta-receta", "coste-luz-por-receta-horno", "coste-receta-racion"],
    },
    {
        "slug": "coste-luz-sous-vide-receta",
        "titulo": "Cuánto cuesta en luz cocinar a baja temperatura (sous vide)",
        "titulo_seo": "Sous vide: cuánto gasta en luz el roner según los litros, la temperatura y las horas",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta luz gasta una cocción sous vide con roner: la energía para calentar el agua y la de mantenerla durante las horas de cocción.",
        "palabras": ["cuanto gasta un roner", "sous vide consumo luz", "coste luz baja temperatura", "roner kwh", "gasto sous vide", "cocina baja temperatura consumo", "termocirculador consumo"],
        "intro": "Pon los litros de agua del recipiente, a qué temperatura está el agua al empezar y a cuál cocinas, las horas de cocción y si el recipiente está tapado.",
        "campos": [
            {"id": "l", "etiqueta": "Agua del recipiente", "valor": 8, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "t0", "etiqueta": "Temperatura del agua al empezar", "valor": 15, "paso": "any", "unidad": "°C", "ayuda": "La del grifo: unos 10-20 °C según la época."},
            {"id": "tc", "etiqueta": "Temperatura de cocción", "valor": 60, "paso": "any", "unidad": "°C"},
            {"id": "hh", "etiqueta": "Horas de cocción", "valor": 4, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "tapa", "etiqueta": "Recipiente", "tipo": "opciones", "valor": "film", "opciones": [["abierto", "Sin tapar"], ["film", "Tapado con tapa o film"], ["aislado", "Aislado (nevera de camping o funda)"]]},
            {"id": "pm", "etiqueta": "Pérdida de calor mientras mantiene", "valor": 0, "paso": "any", "min": 0, "unidad": "W", "ayuda": "Déjalo en 0 para usar una estimación según el recipiente. Si has medido el consumo del roner ya caliente, pon aquí los vatios."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var l = +v.l, t0 = +v.t0, tc = +v.tc, hh = +v.hh, p = +v.p, pm = +v.pm || 0;
if (!(l > 0)) return "Pon los litros de agua del recipiente.";
if (!isFinite(t0) || !isFinite(tc)) return "Pon las dos temperaturas.";
if (!(tc > t0)) return "La temperatura de cocción tiene que ser mayor que la del agua al empezar.";
if (tc > 95) return "La cocción sous vide se hace por debajo de 95 °C.";
if (!(hh >= 0) || !(p >= 0) || pm < 0) return "Las horas, la pérdida de calor y el precio de la luz no pueden ser negativos.";
var f = {abierto: 1, film: 0.4, aislado: 0.15}[v.tapa] || 0.4;
var base = 60 * Math.pow(l, 2 / 3) * (tc - 20) / 40;
var wm = pm > 0 ? pm : Math.max(0, base * f);
var kc = l * 4.186 * (tc - t0) / 3600, km = wm * hh / 1000, kt = kc + km;
return [["Coste de la luz", kt * p, "eur"], ["Consumo total (kWh)", kt, "num"], ["Para calentar el agua (kWh)", kc, "num"], ["Para mantener la temperatura (kWh)", km, "num"],
  ["Potencia media para mantener (W)", wm, "int"], ["Coste por hora de cocción", hh > 0 ? km * p / hh : 0, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El roner gasta en dos fases: primero calienta el agua hasta la temperatura de cocción y después solo repone el calor que se escapa.</p>
<code class="formula">calentar (kWh) = litros × 4,186 × (temperatura de cocción − temperatura inicial) ÷ 3.600<br>mantener (kWh) = pérdida de calor en vatios × horas ÷ 1.000<br>coste = (calentar + mantener) × precio de la luz</code>
<p>Si no la has medido, la pérdida de calor se estima con el tamaño del recipiente: un recipiente sin tapar de unos 8 litros a 60 °C pierde unos 240 W, sobre todo por la evaporación; tapado con tapa o film, unos 95 W, y aislado, unos 35 W. Las cifras crecen con el tamaño del recipiente y con la diferencia de temperatura con la cocina. Son aproximadas: la forma del recipiente, las corrientes de aire y la humedad cambian mucho el resultado.</p>
<h2>Ejemplo</h2>
<p>Calentar 8 litros de 15 a 60 °C cuesta 8 × 4,186 × 45 ÷ 3.600 = 0,42 kWh. Con el recipiente tapado, mantener el agua 4 horas son unos 96 W × 4 h = 0,38 kWh. En total, 0,80 kWh: <strong>12 céntimos</strong> con la luz a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>En una cocción corta casi todo el gasto es calentar el agua; en las largas (de 24 a 72 horas) manda lo que se pierde manteniéndola. Tapar el recipiente es lo que más ahorra: además de la luz, evita que se evapore el agua y deje la bolsa al aire. Empezar con agua caliente del grifo solo ahorra si el agua caliente te sale más barata que calentarla con el roner. Para saber el consumo real, enchufa el roner a un medidor de consumo.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta un roner?", "Su potencia (800 a 1.200 W) solo la usa al calentar el agua. Después, para mantenerla, gasta de media unos 30 a 250 W según el tamaño del recipiente y si está tapado, así que una cocción de 4 horas suele costar menos de 30 céntimos."),
            ("¿Es caro cocinar 48 horas a baja temperatura?", "Depende del recipiente. Tapado, con 8 litros a 60 °C, son unos 5 kWh en 48 horas: unos 75 céntimos con la luz a 0,15 €/kWh. Sin tapar, puede llegar a más del doble."),
            ("¿Cómo gasto menos con el sous vide?", "Tapando el recipiente o cubriendo el agua con bolitas aislantes, usando el recipiente más pequeño que permita que circule el agua y aislándolo con una funda o una nevera de camping."),
        ],
        "relacionadas": ["sous-vide-tiempo", "coste-luz-olla-lenta-receta", "coste-luz-por-receta-horno", "coste-luz-yogurtera-yogur"],
    },
    {
        "slug": "coste-luz-maquina-helados",
        "titulo": "Cuánto cuesta hacer helado en la heladera y el precio por litro",
        "titulo_seo": "Heladera o máquina de helados: cuánto gasta en luz y el precio de un litro de helado casero",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto gasta en luz la máquina de helados, el precio de un litro de helado casero con los ingredientes y cuánto ahorras frente a comprarlo.",
        "palabras": ["cuanto gasta una heladera", "maquina de helados consumo", "precio helado casero litro", "sale a cuenta hacer helado", "heladera compresor consumo luz", "coste helado casero", "helado casero o comprado"],
        "intro": "Pon la potencia de la heladera, los minutos que tarda cada tanda, lo que te cuestan los ingredientes y el precio del helado que comprarías.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de la heladera", "valor": 180, "paso": "any", "min": 0, "unidad": "W", "ayuda": "La pone la etiqueta. Las de compresor suelen tener de 100 a 250 W; las de cubeta que se congela, solo un motor de unos 10-15 W."},
            {"id": "mm", "etiqueta": "Minutos por tanda", "valor": 50, "paso": "any", "min": 0, "unidad": "min", "ayuda": "Si la de compresor enfría antes de echar la mezcla, suma también esos minutos."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "ing", "etiqueta": "Coste de los ingredientes por tanda", "valor": 3, "paso": "any", "min": 0, "unidad": "€", "ayuda": "Leche, nata, azúcar, huevos, fruta…"},
            {"id": "l", "etiqueta": "Helado que sale por tanda", "valor": 1, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "pc", "etiqueta": "Precio del helado comprado", "valor": 6, "paso": "any", "min": 0, "unidad": "€/L"},
            {"id": "s", "etiqueta": "Tandas al mes", "valor": 2, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var w = +v.w, mm = +v.mm, p = +v.p, ing = +v.ing, l = +v.l, pc = +v.pc, s = +v.s || 0;
if (!(w >= 0) || !(mm >= 0) || !(p >= 0)) return "La potencia, los minutos y el precio de la luz no pueden ser negativos.";
if (!(ing >= 0)) return "El coste de los ingredientes no puede ser negativo.";
if (!(l > 0)) return "Pon los litros de helado que salen por tanda.";
if (!(pc >= 0)) return "Pon el precio del helado comprado.";
var kwh = w / 1000 * mm / 60, luz = kwh * p, t = luz + ing, pl = t / l, d = pc - pl;
var r = [["Precio por litro de helado casero", pl, "eur"], ["Coste de una tanda", t, "eur"], ["De ella, luz", luz, "eur"], ["Consumo de una tanda (kWh)", kwh, "num"],
  ["Precio del mismo helado comprado", pc * l, "eur"], [d >= 0 ? "Ahorro por litro" : "Sobrecoste por litro", Math.abs(d), "eur"]];
if (s > 0) r.push([d >= 0 ? "Ahorro al año" : "Sobrecoste al año", Math.abs(d) * l * s * 12, "eur"], ["Litros al año", l * s * 12, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh de una tanda = potencia ÷ 1.000 × minutos ÷ 60<br>coste de la tanda = kWh × precio de la luz + ingredientes<br>precio por litro = coste de la tanda ÷ litros de helado</code>
<p>Se toma que la heladera funciona todo el tiempo a la potencia de la etiqueta, así que es el caso más caro. En las de cubeta, el gasto principal es el del congelador al enfriar la cubeta, que ya está en marcha igualmente y no se cuenta aquí.</p>
<h2>Ejemplo</h2>
<p>Una heladera de compresor de 180 W durante 50 minutos gasta 180 ÷ 1.000 × 50 ÷ 60 = 0,15 kWh: poco más de <strong>2 céntimos</strong> con la luz a 0,15 €/kWh. Con 3 € de ingredientes para un litro, el helado casero sale a <strong>3,02 € el litro</strong>. Frente a un helado de 6 €/L, se ahorran casi 3 € por litro, unos 71 € al año con dos tandas al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>En el helado casero, la luz casi no cuenta: lo que marca el precio son los ingredientes, sobre todo la nata, los huevos y la fruta. Sale más a cuenta frente a helados de calidad o artesanos que frente a las tarrinas grandes del súper. Ten en cuenta que el helado casero lleva menos aire que el industrial, así que un litro casero pesa más y cunde más que un litro comprado.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta una máquina de helados?", "Una de compresor de 180 W durante 50 minutos gasta 0,15 kWh, unos 2 céntimos con la luz a 0,15 €/kWh. Una de cubeta gasta todavía menos en la máquina, porque solo mueve la pala."),
            ("¿Qué es mejor, una heladera de compresor o de cubeta?", "La de compresor enfría sola y permite hacer varias tandas seguidas, pero es más cara y más grande. La de cubeta es barata, pero hay que congelar la cubeta entre 12 y 24 horas antes de cada tanda."),
            ("¿Cuánto helado sale con un litro de mezcla?", "Algo más de un litro, porque al batirlo entra aire. En una heladera casera suele crecer entre un 20 y un 30 %, menos que el helado industrial."),
        ],
        "relacionadas": ["helado-casero-mezcla", "coste-luz-yogurtera-yogur", "coste-luz-deshidratador-fruta", "coste-receta-racion"],
    },
    {
        "slug": "coste-luz-plancha-grill-electrica",
        "titulo": "Cuánto cuesta en luz cocinar en la plancha o el grill eléctrico",
        "titulo_seo": "Plancha o grill eléctrico de mesa: cuánto gasta en luz cada uso y al mes",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta luz gasta la plancha o el grill eléctrico de mesa al precalentar y al cocinar, el coste de cada uso y lo que supone al mes.",
        "palabras": ["cuanto gasta una plancha electrica", "plancha de cocina consumo luz", "grill electrico consumo", "coste luz plancha asar", "plancha electrica kwh", "barbacoa electrica consumo", "gasto plancha de mesa"],
        "intro": "Pon la potencia de la plancha, los minutos de precalentado y de cocinado y cuántas veces la usas al mes.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de la plancha o el grill", "valor": 2000, "paso": "any", "min": 0, "unidad": "W", "ayuda": "La pone la etiqueta: las planchas de mesa suelen tener de 1.500 a 2.500 W."},
            {"id": "pre", "etiqueta": "Minutos de precalentado", "valor": 8, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "mm", "etiqueta": "Minutos cocinando", "valor": 20, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "uso", "etiqueta": "Parte del tiempo que calienta mientras cocinas", "valor": 60, "paso": "any", "min": 0, "max": 100, "unidad": "%", "ayuda": "El termostato apaga y enciende la resistencia. Si no lo sabes, deja 60 %; pon 100 % para el caso más caro."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "s", "etiqueta": "Usos al mes", "valor": 8, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var w = +v.w, pre = +v.pre, mm = +v.mm, uso = +v.uso, p = +v.p, s = +v.s || 0;
if (!(w >= 0) || !(pre >= 0) || !(mm >= 0) || !(p >= 0)) return "La potencia, los minutos y el precio de la luz no pueden ser negativos.";
if (!(uso >= 0 && uso <= 100)) return "La parte del tiempo que calienta tiene que estar entre 0 y 100 %.";
var k1 = w / 1000 * pre / 60, k2 = w / 1000 * mm / 60 * uso / 100, kt = k1 + k2, c = kt * p;
var r = [["Coste de cada uso", c, "eur"], ["Consumo de cada uso (kWh)", kt, "num"], ["De ello, precalentando (kWh)", k1, "num"], ["De ello, cocinando (kWh)", k2, "num"]];
if (s > 0) r.push(["Coste al mes", c * s, "eur"], ["Coste al año", c * s * 12, "eur"], ["Consumo al año (kWh)", kt * s * 12, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">precalentado (kWh) = potencia ÷ 1.000 × minutos ÷ 60<br>cocinando (kWh) = potencia ÷ 1.000 × minutos ÷ 60 × parte del tiempo que calienta<br>coste = (precalentado + cocinando) × precio de la luz</code>
<p>Mientras precalienta, la resistencia funciona todo el tiempo. Después, el termostato la enciende y la apaga para mantener la temperatura, y calienta más tiempo cuanto más comida fría echas.</p>
<h2>Ejemplo</h2>
<p>Una plancha de 2.000 W que precalienta 8 minutos gasta 2 × 8 ÷ 60 = 0,27 kWh. Cocinando 20 minutos con la resistencia encendida el 60 % del tiempo gasta 2 × 20 ÷ 60 × 0,6 = 0,40 kWh. En total, 0,67 kWh: <strong>10 céntimos</strong> por uso con la luz a 0,15 €/kWh, unos 9,60 € al año usándola ocho veces al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>Una plancha de mesa gasta poco por uso porque se usa poco rato, aunque tenga mucha potencia. El precalentado pesa bastante: tener la comida preparada antes de encenderla y no dejarla encendida en vacío es lo que más ahorra. Si quieres el dato exacto, enchúfala a un medidor de consumo durante una comida.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta una plancha eléctrica?", "Una de 2.000 W que precalienta 8 minutos y cocina 20 minutos calentando el 60 % del tiempo gasta unos 0,67 kWh: unos 10 céntimos con la luz a 0,15 €/kWh."),
            ("¿Gasta más la plancha eléctrica o la vitrocerámica?", "Para la misma comida suelen gastar algo parecido. La plancha calienta una superficie mayor, pero se usa menos rato que un fuego con una sartén grande."),
            ("¿Cómo gasto menos con la plancha eléctrica?", "No la precalientes más de lo necesario, ten todo preparado antes de encenderla, cocina varias cosas a la vez y apágala unos minutos antes de terminar: el calor que le queda basta para acabar."),
        ],
        "relacionadas": ["coste-luz-por-receta-horno", "consumo-vitroceramica-anual", "coste-luz-olla-lenta-receta", "coste-luz-maquina-helados"],
    },
    {
        "slug": "coste-luz-maquina-cafe-espresso",
        "titulo": "Cuánto cuesta cada café de la cafetera espresso o de cápsulas",
        "titulo_seo": "Cafetera espresso o de cápsulas: cuánto gasta en luz cada café y lo que cuesta al año",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánta luz gasta cada café en la cafetera espresso o de cápsulas, con el calentamiento y la espera, y el coste del café al año.",
        "palabras": ["cuanto gasta una cafetera de capsulas", "cafetera espresso consumo luz", "coste de un cafe en casa", "cafetera nespresso consumo", "cuanto cuesta un cafe de capsula", "cafetera consumo kwh por cafe", "gasto cafetera al año"],
        "intro": "Pon la potencia de la cafetera, cuánto tarda en calentar, cuánto tiempo se queda encendida esperando y lo que te cuesta la cápsula o el café de cada taza.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de la cafetera", "valor": 1300, "paso": "any", "min": 0, "unidad": "W", "ayuda": "La pone la etiqueta: suelen tener de 1.000 a 1.500 W."},
            {"id": "sc", "etiqueta": "Segundos que tarda en calentar al encenderla", "valor": 30, "paso": "any", "min": 0, "unidad": "s", "ayuda": "Las de cápsulas, unos 20-40 s. Las de caldera pueden tardar de 5 a 15 minutos (300-900 s)."},
            {"id": "se", "etiqueta": "Segundos que tarda en hacer cada café", "valor": 30, "paso": "any", "min": 0, "unidad": "s"},
            {"id": "cs", "etiqueta": "Cafés seguidos cada vez que la enciendes", "valor": 1, "paso": "any", "min": 1},
            {"id": "me", "etiqueta": "Minutos que se queda encendida esperando", "valor": 9, "paso": "any", "min": 0, "unidad": "min", "ayuda": "Hasta que se apaga sola o la apagas tú."},
            {"id": "we", "etiqueta": "Consumo medio mientras espera", "valor": 20, "paso": "any", "min": 0, "unidad": "W", "ayuda": "Las de cápsulas con termobloque gastan poco esperando (unos 1-30 W); las de caldera la mantienen caliente y gastan más (unos 50-100 W de media)."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "pc", "etiqueta": "Precio del café de cada taza (cápsula o café molido)", "valor": 0.35, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "cd", "etiqueta": "Cafés al día", "valor": 2, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var w = +v.w, sc = +v.sc, se = +v.se, cs = +v.cs, me = +v.me, we = +v.we, p = +v.p, pc = +v.pc, cd = +v.cd || 0;
if (!(w >= 0) || !(sc >= 0) || !(se >= 0) || !(me >= 0) || !(we >= 0) || !(p >= 0)) return "Las potencias, los tiempos y el precio de la luz no pueden ser negativos.";
if (!(cs >= 1)) return "Pon cuántos cafés haces cada vez que la enciendes.";
if (!(pc >= 0)) return "El precio del café no puede ser negativo.";
var kv = (w * sc + w * se * cs) / 3600000 + we * me / 60000, kc = kv / cs, lc = kc * p, tc = lc + pc;
var r = [["Coste de cada café (luz y café)", tc, "eur"], ["Luz de cada café", lc, "eur"], ["Consumo por café (kWh)", kc, "num"], ["Consumo cada vez que la enciendes (kWh)", kv, "num"]];
if (cd > 0) r.push(["Luz al año", lc * cd * 365, "eur"], ["Café al año", pc * cd * 365, "eur"], ["Total al año", tc * cd * 365, "eur"], ["Consumo al año (kWh)", kc * cd * 365, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh cada vez = potencia × (segundos calentando + segundos por café × cafés) ÷ 3.600.000 + consumo en espera × minutos ÷ 60.000<br>kWh por café = kWh cada vez ÷ cafés seguidos<br>coste por café = kWh por café × precio de la luz + precio del café</code>
<p>Mientras calienta y mientras sale el café, la cafetera funciona a toda su potencia. Después se queda encendida un rato; las de cápsulas apenas gastan en ese tiempo, pero las de caldera recalientan el agua cada poco.</p>
<h2>Ejemplo</h2>
<p>Una cafetera de cápsulas de 1.300 W que tarda 30 segundos en calentar y 30 en hacer el café gasta 1.300 × 60 ÷ 3.600.000 = 0,022 kWh, y en 9 minutos de espera a 20 W otros 0,003 kWh. Son 0,025 kWh, <strong>0,4 céntimos</strong> de luz por café con la luz a 0,15 €/kWh. Con una cápsula de 0,35 €, cada café cuesta 0,354 € y dos cafés al día suman unos 258 € al año, de los que solo 2,70 € son de luz.</p>
<h2>Cómo interpretarlo</h2>
<p>En una cafetera de cápsulas la luz es una parte pequeña del coste de cada café: manda el precio de la cápsula. En las de caldera, dejarlas encendidas toda la mañana puede gastar más que todos los cafés juntos, así que conviene usar el apagado automático o el modo de ahorro. Hacer los cafés seguidos reparte el calentamiento entre varias tazas.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta una cafetera de cápsulas?", "Muy poca por café: con 1.300 W, 30 segundos para calentar, 30 para el café y 9 minutos en espera a 20 W, unos 0,025 kWh, menos de medio céntimo con la luz a 0,15 €/kWh."),
            ("¿Gasta mucho dejar la cafetera encendida?", "Las de cápsulas con termobloque, poco. Las de caldera mantienen el agua caliente y pueden gastar de 50 a 100 W de media: una mañana entera encendida son 0,2 a 0,4 kWh."),
            ("¿Cuánto cuesta un café de cápsula en casa?", "Casi lo que cuesta la cápsula, de 0,25 a 0,50 € según la marca. La luz añade menos de un céntimo."),
        ],
        "relacionadas": ["consumo-cafetera-anual", "cafetera-italiana-cafe-agua", "coste-luz-maquina-helados", "consumo-hervidor-agua-anual"],
    },
]

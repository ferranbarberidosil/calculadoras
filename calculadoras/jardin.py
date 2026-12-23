CALCULADORAS = [
    {
        "slug": "goteo-tiempo-riego",
        "titulo": "Calculadora de tiempo de riego por goteo",
        "titulo_seo": "Tiempo de riego por goteo según los goteros y su caudal",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos minutos regar con goteo para dar a cada planta los litros que necesita, según los goteros y su caudal, y el caudal total del sector.",
        "palabras": ["tiempo riego goteo", "cuanto tiempo regar por goteo", "caudal gotero", "goteros 4 l/h", "riego por goteo litros", "programar riego goteo"],
        "intro": "Pon los litros que quieres dar a cada planta en cada riego, cuántos goteros tiene y su caudal (viene marcado en el gotero, en litros por hora).",
        "campos": [
            {"id": "l", "etiqueta": "Litros por planta en cada riego", "valor": 4, "paso": "any", "min": 0, "unidad": "l"},
            {"id": "g", "etiqueta": "Goteros por planta", "valor": 2, "paso": 1, "min": 1},
            {"id": "q", "etiqueta": "Caudal de cada gotero", "valor": 2, "paso": "any", "min": 0, "unidad": "l/h"},
            {"id": "n", "etiqueta": "Número de plantas en el sector", "valor": 30, "paso": 1, "min": 1},
            {"id": "rs", "etiqueta": "Riegos por semana", "valor": 3, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.l > 0) || !(v.g > 0) || !(v.q > 0) || !(v.n > 0)) return "Pon los litros, los goteros, el caudal y las plantas (mayores que cero).";
var lh = v.g * v.q, min = v.l / lh * 60;
var mm = Math.floor(min), ss = Math.round((min - mm) * 60);
if (ss === 60) { mm++; ss = 0; }
return [["Tiempo de cada riego (minutos)", min, "num"],
        ["Tiempo en minutos y segundos", mm + " min " + ss + " s", "texto"],
        ["Litros por hora que recibe cada planta", lh, "num"],
        ["Caudal total del sector (l/h)", lh * v.n, "num"],
        ["Agua del sector en cada riego (l)", v.l * v.n, "num"],
        ["Agua del sector a la semana (l)", v.l * v.n * v.rs, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada planta recibe el caudal de todos sus goteros. El tiempo es lo que tardan en sumar los litros que quieres:</p>
<code class="formula">tiempo (min) = litros por planta / (goteros · caudal del gotero) · 60</code>
<h2>Ejemplo</h2>
<p>Quieres dar 4 litros a cada tomatera y tiene 2 goteros de 2 l/h: recibe 4 l/h, así que necesitas <strong>60 minutos</strong>. Con 30 plantas, el sector consume 120 l/h y 120 litros por riego.</p>
<h2>Comprueba el caudal total</h2>
<p>El caudal total del sector no debe superar lo que da tu grifo o tu bomba. Un grifo doméstico suele dar entre 600 y 1200 litros por hora; si te pasas, divide el riego en varios sectores. Con tuberías largas o goteros no autocompensantes, los últimos goteros dan menos agua.</p>
<h2>Cuánta agua necesita cada planta</h2>
<p>Depende del cultivo, del suelo y del calor. Como orientación, en pleno verano una hortaliza grande puede necesitar de 2 a 4 litros al día y un árbol frutal joven de 10 a 30 litros. En suelos arenosos es mejor regar menos tiempo y más a menudo.</p>
""",
        "faq": [
            ("¿Qué caudal tienen los goteros?", "Los más habituales son de 2, 4 y 8 litros por hora. El caudal suele venir impreso en el gotero o marcado por su color, según el fabricante."),
            ("¿A qué hora es mejor regar?", "A primera hora de la mañana o al atardecer, cuando se evapora menos agua."),
            ("¿Cómo sé si riego demasiado?", "Escarba a unos 10-15 cm junto al gotero un rato después de regar: la tierra debe estar húmeda pero no encharcada. Si sigue empapada al día siguiente, reduce el tiempo."),
        ],
        "relacionadas": ["deposito-agua-lluvia", "litros-por-minuto-caudal", "plantas-por-metro-cuadrado"],
    },
    {
        "slug": "semillas-cesped",
        "titulo": "Calculadora de semillas de césped por metro cuadrado",
        "titulo_seo": "Cuántos kilos de semilla de césped necesito para mi jardín",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de semilla de césped necesitas para sembrar o resembrar un jardín según los metros cuadrados, y cuántos sacos comprar.",
        "palabras": ["semillas cesped metro cuadrado", "cuanta semilla de cesped", "kilos semilla cesped", "sembrar cesped", "resembrar cesped", "dosis semilla cesped"],
        "intro": "Pon la superficie del jardín y elige si siembras desde cero o resiembras un césped que ya tienes. Si el fabricante indica una dosis, elige «Otra dosis» y escríbela.",
        "campos": [
            {"id": "m2", "etiqueta": "Superficie a sembrar", "valor": 80, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "uso", "etiqueta": "Tipo de siembra", "tipo": "opciones", "valor": "35",
             "opciones": [("35", "Césped nuevo (35 g/m²)"), ("20", "Resiembra de un césped claro (20 g/m²)"), ("otra", "Otra dosis")]},
            {"id": "dosis", "etiqueta": "Dosis", "valor": 30, "paso": "any", "min": 0, "unidad": "g/m²",
             "segun": {"uso": {"35": None, "20": None, "otra": "Dosis del fabricante"}}},
            {"id": "saco", "etiqueta": "Peso de cada saco", "valor": 1, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "mar", "etiqueta": "Margen para bordes y fallos", "valor": 10, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var d = v.uso === "otra" ? v.dosis : Number(v.uso);
if (!(v.m2 > 0) || !(d > 0)) return "Pon la superficie y la dosis.";
var kg = v.m2 * d / 1000 * (1 + v.mar / 100);
var res = [["Semilla necesaria (kg)", kg, "num"], ["Dosis usada (g/m²)", d, "num"], ["Semilla por cada pasada, sembrando en dos pasadas cruzadas (kg)", kg / 2, "num"]];
if (v.saco > 0) res.push(["Sacos que tienes que comprar", Math.ceil(kg / v.saco - 1e-9), "int"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kilos = superficie (m²) · dosis (g/m²) / 1000 · (1 + margen)</code>
<h2>Ejemplo</h2>
<p>Para sembrar 80 m² de césped nuevo a 35 g/m² con un 10 % de margen: 80 · 35 / 1000 · 1,1 = <strong>3,08 kg</strong>. Con sacos de 1 kg, compra 4.</p>
<h2>Qué dosis usar</h2>
<p>Para un césped nuevo se suelen recomendar entre 30 y 40 g/m²; para resembrar zonas claras, entre 15 y 25 g/m². Las mezclas con mucho ray-grass tienen semillas más grandes y piden algo más de dosis; las de festuca fina o agrostis, algo menos. Si el saco indica una dosis, usa la del fabricante. Echar mucha más semilla no da un césped más denso: las plantas compiten entre sí y se debilitan.</p>
<h2>Consejos para la siembra</h2>
<p>Siembra en dos pasadas cruzadas para repartirla bien, cubre ligeramente con tierra o mantillo, pasa un rodillo y mantén la tierra húmeda hasta que nazca. Las mejores épocas son el otoño y la primavera, con temperaturas suaves.</p>
""",
        "faq": [
            ("¿Cuánto tarda en salir el césped?", "Entre 7 y 21 días según la mezcla y la temperatura: el ray-grass nace en una semana; la festuca y la poa pueden tardar dos o tres."),
            ("¿Cuándo hago el primer corte?", "Cuando la hierba mida unos 8-10 cm, cortando solo hasta unos 5-6 cm y con la cuchilla bien afilada."),
            ("¿Cuántos metros siembro con un kilo?", "Con 35 g/m², un kilo da para unos 28 m² de césped nuevo; con 20 g/m², para unos 50 m² de resiembra."),
        ],
        "relacionadas": ["goteo-tiempo-riego", "metros-cuadrados-habitacion", "area-terreno-irregular"],
    },
    {
        "slug": "tierra-macetas-litros",
        "titulo": "Calculadora de litros de sustrato para macetas y jardineras",
        "titulo_seo": "Cuántos litros de tierra necesita una maceta o jardinera",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos litros de tierra o sustrato caben en tus macetas redondas o jardineras rectangulares y cuántos sacos necesitas.",
        "palabras": ["litros tierra maceta", "cuanto sustrato necesito", "litros jardinera", "volumen maceta", "sacos de tierra", "capacidad maceta"],
        "intro": "Elige la forma, mide la maceta por dentro y pon cuántas tienes. En las macetas redondas que se estrechan hacia abajo, mide el diámetro de arriba y el del fondo.",
        "campos": [
            {"id": "f", "etiqueta": "Forma de la maceta", "tipo": "opciones", "valor": "red",
             "opciones": [("red", "Redonda (troncocónica o cilíndrica)"), ("rect", "Rectangular o cuadrada (jardinera)")]},
            {"id": "a", "etiqueta": "Diámetro de arriba", "valor": 30, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"f": {"red": "Diámetro de arriba", "rect": "Largo"}}},
            {"id": "b", "etiqueta": "Diámetro del fondo", "valor": 22, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"f": {"red": "Diámetro del fondo", "rect": "Ancho"}}},
            {"id": "h", "etiqueta": "Altura", "valor": 28, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "n", "etiqueta": "Número de macetas iguales", "valor": 4, "paso": 1, "min": 1},
            {"id": "ll", "etiqueta": "Hasta dónde se llena", "valor": 90, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "ayuda": "Se deja 2-3 cm sin llenar para poder regar."},
            {"id": "saco", "etiqueta": "Litros de cada saco", "valor": 50, "paso": "any", "min": 0, "unidad": "l"},
        ],
        "calculo": r"""
if (!(v.a > 0) || !(v.b > 0) || !(v.h > 0) || !(v.n > 0)) return "Pon las medidas de la maceta y cuántas tienes.";
var cm3 = v.f === "red" ? Math.PI * v.h / 12 * (v.a * v.a + v.a * v.b + v.b * v.b) : v.a * v.b * v.h;
var una = cm3 / 1000, tot = una * v.n * v.ll / 100;
var res = [["Sustrato necesario en total (l)", tot, "num"], ["Capacidad de cada maceta (l)", una, "num"], ["Sustrato por maceta (l)", una * v.ll / 100, "num"]];
if (v.saco > 0) res.push(["Sacos que tienes que comprar", Math.ceil(tot / v.saco - 1e-9), "int"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una maceta redonda que se estrecha hacia el fondo es un tronco de cono; una jardinera es un prisma. Midiendo en centímetros, el volumen sale en centímetros cúbicos, y 1000 cm³ son un litro:</p>
<code class="formula">redonda: V = π · altura / 12 · (D² + D · d + d²) &nbsp;&nbsp; jardinera: V = largo · ancho · altura</code>
<p>Si la maceta es cilíndrica, pon el mismo diámetro arriba y en el fondo.</p>
<h2>Ejemplo</h2>
<p>Una maceta de 30 cm de diámetro arriba, 22 cm en el fondo y 28 cm de altura: π · 28 / 12 · (900 + 660 + 484) = 14 983 cm³, unos <strong>15 litros</strong>. Llenando el 90 %, cuatro macetas necesitan 54 litros: dos sacos de 50 l, o uno de 50 y otro pequeño.</p>
<h2>Un detalle sobre los sacos</h2>
<p>Los sacos de sustrato se venden por litros, pero el sustrato se asienta al regarlo. Si quieres que la maceta quede llena después de unos riegos, compra un 10-15 % más.</p>
""",
        "faq": [
            ("¿Cuántos litros tiene una maceta de 40 cm?", "Una maceta redonda típica de 40 cm de diámetro arriba, unos 30 cm en el fondo y 36 cm de altura tiene unos 35 litros. Depende mucho de la forma: mídela y compruébalo aquí."),
            ("¿Pongo grava en el fondo?", "No es necesario si la maceta tiene buenos agujeros de drenaje; un sustrato de calidad drena bien. Si la pones, resta su altura a la de la maceta."),
            ("¿Cuánto pesa un saco de 50 litros?", "Seco, un sustrato universal pesa entre 15 y 25 kg por cada 50 litros; húmedo, bastante más."),
        ],
        "relacionadas": ["volumen-cono-esfera", "metros-cubicos-litros", "plantas-por-metro-cuadrado"],
    },
    {
        "slug": "deposito-agua-lluvia",
        "titulo": "Calculadora de agua de lluvia que puedes recoger del tejado",
        "titulo_seo": "Cuánta agua de lluvia puedo recoger del tejado y qué depósito necesito",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los litros de lluvia que puedes recoger al año del tejado según su superficie, la lluvia de tu zona y la cubierta, y qué depósito poner.",
        "palabras": ["recoger agua de lluvia", "agua lluvia tejado", "tamaño deposito agua lluvia", "litros lluvia tejado", "aljibe", "cosecha agua lluvia"],
        "intro": "Pon la superficie del tejado en planta (lo que ocupa visto desde arriba, no la de los faldones inclinados), la lluvia anual de tu zona y cuánta agua quieres usar al día.",
        "campos": [
            {"id": "m2", "etiqueta": "Superficie del tejado en planta", "valor": 100, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "mm", "etiqueta": "Lluvia anual de tu zona", "valor": 600, "paso": "any", "min": 0, "unidad": "mm",
             "ayuda": "Búscala en los valores climatológicos de AEMET o del servicio meteorológico de tu país."},
            {"id": "tipo", "etiqueta": "Tipo de cubierta", "tipo": "opciones", "valor": "0.8",
             "opciones": [("0.9", "Chapa metálica o vidrio"), ("0.8", "Teja o pizarra (inclinado)"), ("0.6", "Plano con grava"), ("0.3", "Cubierta vegetal (ajardinada)")]},
            {"id": "fil", "etiqueta": "Rendimiento del filtro", "valor": 90, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "uso", "etiqueta": "Agua que quieres usar al día", "valor": 150, "paso": "any", "min": 0, "unidad": "l/día"},
        ],
        "calculo": r"""
if (!(v.m2 > 0) || !(v.mm > 0)) return "Pon la superficie del tejado y la lluvia anual.";
var anual = v.m2 * v.mm * Number(v.tipo) * v.fil / 100, dem = v.uso * 365;
var base = dem > 0 ? Math.min(anual, dem) : anual;
var dep = base * 21 / 365;
var res = [["Agua de lluvia al año (l)", anual, "int"],
           ["Media al mes (l)", anual / 12, "int"],
           ["Por cada 10 mm de lluvia (l)", v.m2 * 10 * Number(v.tipo) * v.fil / 100, "int"],
           ["Depósito orientativo (3 semanas de reserva, l)", dep, "int"]];
if (dem > 0) res.push(["Parte de tu consumo que cubre la lluvia", Math.min(100, anual / dem * 100), "pct"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un milímetro de lluvia es un litro por metro cuadrado. Parte del agua se pierde por salpicaduras, evaporación o porque la cubierta la retiene, y el filtro desecha otro poco:</p>
<code class="formula">litros al año = superficie en planta (m²) · lluvia (mm) · coeficiente de la cubierta · rendimiento del filtro</code>
<h2>Ejemplo</h2>
<p>Un tejado de teja de 100 m² en una zona con 600 mm al año: 100 · 600 · 0,8 · 0,9 = <strong>43 200 litros al año</strong>, unos 3600 al mes de media. Cada tormenta de 10 mm deja 720 litros.</p>
<h2>El tamaño del depósito</h2>
<p>Un criterio habitual es que el depósito guarde unas tres semanas de agua: el 6 % del menor de dos valores, el agua que recoges al año o la que consumes al año. En el ejemplo, con un uso de 150 litros al día (54 750 al año), la base es la lluvia recogida: 43 200 · 21 / 365 ≈ 2500 litros. En climas con veranos muy secos, como buena parte de España, un depósito mayor ayuda a guardar el agua de la primavera, aunque nunca podrás cubrir todo el verano con un tejado pequeño.</p>
<p>Los coeficientes de cada cubierta son valores orientativos habituales en el diseño de estos sistemas.</p>
""",
        "faq": [
            ("¿Dónde miro la lluvia de mi zona?", "En España, en los valores climatológicos normales de AEMET, por estación meteorológica. Como referencia, en buena parte de la costa mediterránea caen de 300 a 500 mm al año, y en Galicia o la cornisa cantábrica más de 1000 mm."),
            ("¿Se puede beber el agua de lluvia?", "No sin un tratamiento adecuado y controles. Úsala para regar, limpiar o, con una instalación separada, para la cisterna del váter y la lavadora."),
            ("¿Por qué la superficie en planta?", "Porque la lluvia cae en vertical: un tejado inclinado recoge la misma agua que su proyección en el suelo, aunque sus faldones midan más."),
        ],
        "relacionadas": ["mm-lluvia-a-litros", "goteo-tiempo-riego", "capacidad-deposito-litros", "consumo-agua-casa"],
    },
    {
        "slug": "abono-npk",
        "titulo": "Calculadora de abono NPK: cuántos kilos echar",
        "titulo_seo": "Cantidad de abono NPK según los nutrientes que necesita el suelo",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de abono NPK (15-15-15, 8-15-15…) necesitas para aportar el nitrógeno, el fósforo y el potasio que pide tu cultivo en tu superficie.",
        "palabras": ["calculadora abono npk", "cuanto abono echar", "abono 15-15-15", "kilos abono hectarea", "dosis abono huerto", "unidades fertilizantes"],
        "intro": "Pon la superficie, lo que necesita tu cultivo de cada nutriente y la riqueza del abono, que viene en el saco como tres números (por ejemplo 15-15-15: % de N, de P₂O₅ y de K₂O).",
        "campos": [
            {"id": "sup", "etiqueta": "Superficie", "valor": 100, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "un", "etiqueta": "Unidades de las necesidades", "tipo": "opciones", "valor": "g",
             "opciones": [("g", "Gramos por m²"), ("kg", "Kilos por hectárea (unidades fertilizantes)")]},
            {"id": "nn", "etiqueta": "Nitrógeno (N) que necesita", "valor": 10, "paso": "any", "min": 0},
            {"id": "np", "etiqueta": "Fósforo (P₂O₅) que necesita", "valor": 6, "paso": "any", "min": 0},
            {"id": "nk", "etiqueta": "Potasio (K₂O) que necesita", "valor": 12, "paso": "any", "min": 0},
            {"id": "an", "etiqueta": "Riqueza del abono en N", "valor": 15, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "ap", "etiqueta": "Riqueza del abono en P₂O₅", "valor": 15, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "ak", "etiqueta": "Riqueza del abono en K₂O", "valor": 15, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "cub", "etiqueta": "Qué nutriente cubrir", "tipo": "opciones", "valor": "n",
             "opciones": [("n", "El nitrógeno"), ("p", "El fósforo"), ("k", "El potasio"), ("min", "Sin pasarme en ninguno"), ("max", "Todos, aunque sobre de alguno")]},
        ],
        "calculo": r"""
if (!(v.sup > 0)) return "Pon la superficie.";
if (v.an < 0 || v.ap < 0 || v.ak < 0 || v.an + v.ap + v.ak > 100) return "Revisa la riqueza del abono: son porcentajes entre 0 y 100.";
var f = v.un === "kg" ? 0.1 : 1;
var need = { n: v.nn * f, p: v.np * f, k: v.nk * f }, ric = { n: v.an / 100, p: v.ap / 100, k: v.ak / 100 };
var dosis = { n: ric.n > 0 ? need.n / ric.n : null, p: ric.p > 0 ? need.p / ric.p : null, k: ric.k > 0 ? need.k / ric.k : null };
var lista = ["n", "p", "k"].filter(function (x) { return need[x] > 0 && dosis[x] !== null; });
var d;
if (v.cub === "min" || v.cub === "max") {
  if (!lista.length) return "Pon alguna necesidad de un nutriente que lleve tu abono.";
  var vals = lista.map(function (x) { return dosis[x]; });
  d = v.cub === "min" ? Math.min.apply(null, vals) : Math.max.apply(null, vals);
} else {
  if (dosis[v.cub] === null) return "Tu abono no lleva ese nutriente: elige otro para cubrir.";
  d = dosis[v.cub];
}
var kg = d * v.sup / 1000;
var linea = function (x, nombre) {
  var ap = d * ric[x], dif = ap - need[x];
  return [nombre + ": aporta / necesita (g/m²)", (Math.round(ap * 10) / 10).toLocaleString("es-ES") + " / " + (Math.round(need[x] * 10) / 10).toLocaleString("es-ES") +
          (Math.abs(dif) < 0.05 ? " (justo)" : dif > 0 ? " (sobran " + (Math.round(dif * 10) / 10).toLocaleString("es-ES") + ")" : " (faltan " + (Math.round(-dif * 10) / 10).toLocaleString("es-ES") + ")"), "texto"];
};
return [["Abono necesario (kg)", kg, "num"], ["Dosis (g/m²)", d, "num"], ["Dosis (kg/ha)", d * 10, "int"],
        linea("n", "Nitrógeno (N)"), linea("p", "Fósforo (P₂O₅)"), linea("k", "Potasio (K₂O)")];
""",
        "explicacion": """
<h2>Qué significan los números del saco</h2>
<p>Un abono 15-15-15 lleva un 15 % de nitrógeno (N), un 15 % de fósforo expresado como P₂O₅ y un 15 % de potasio expresado como K₂O. Un kilo de ese abono aporta 150 g de cada uno. En agricultura, las necesidades se suelen dar en <strong>unidades fertilizantes</strong>: kilos de nutriente por hectárea (1 kg/ha = 0,1 g/m²).</p>
<h2>Cómo se calcula</h2>
<code class="formula">dosis de abono (g/m²) = nutriente que necesitas (g/m²) / riqueza del abono (en tanto por uno)</code>
<p>Con un abono compuesto casi nunca cuadran los tres nutrientes a la vez: eliges cuál cubrir y se muestra lo que sobra o falta de los otros.</p>
<h2>Ejemplo</h2>
<p>Un huerto de 100 m² que necesita 10 g/m² de N, 6 de P₂O₅ y 12 de K₂O, con un 15-15-15 cubriendo el nitrógeno: 10 / 0,15 = 66,7 g/m², es decir, <strong>6,7 kg</strong> de abono. Aporta 10 g de P₂O₅ (sobran 4) y 10 g de K₂O (faltan 2).</p>
<h2>Antes de abonar</h2>
<p>Las necesidades dependen del cultivo, de la producción esperada y de lo que ya tiene el suelo, así que lo ideal es partir de un análisis de suelo. Abonar de más no aumenta la cosecha, cuesta dinero y el nitrógeno que sobra acaba en los acuíferos. Sigue siempre las indicaciones del envase.</p>
""",
        "faq": [
            ("¿Qué quiere decir 8-15-15?", "Que el abono lleva un 8 % de nitrógeno, un 15 % de P₂O₅ y un 15 % de K₂O. Tiene menos nitrógeno, y se usa a menudo como abono de fondo antes de sembrar."),
            ("¿Cuánto nitrógeno necesita un huerto?", "Varía mucho: una lechuga puede necesitar de 6 a 10 g de N por m² y un tomate o un pimiento con buena producción, de 15 a 25 g/m², repartidos en varias veces. Lo mejor es consultar las guías de abonado de tu comunidad o un análisis de suelo."),
            ("¿Sirve para abono orgánico?", "Sí, si conoces su riqueza: el estiércol de vaca bien hecho ronda el 0,5-0,6 % de N y el de gallina, el 1,5-3 %. Ten en cuenta que el orgánico libera los nutrientes poco a poco."),
        ],
        "relacionadas": ["semillas-cesped", "hectareas-metros", "regla-de-tres"],
    },
]

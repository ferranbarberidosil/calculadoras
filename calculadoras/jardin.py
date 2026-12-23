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
    {
        "slug": "marco-plantacion",
        "titulo": "Calculadora de marco de plantación: cuántas plantas caben",
        "titulo_seo": "Cuántos árboles o plantas caben en un terreno según el marco de plantación",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos árboles, cepas o plantas caben en tu terreno según el marco de plantación (6 x 4, 7 x 7…), en marco real, rectangular o al tresbolillo.",
        "palabras": ["marco de plantacion", "cuantos arboles por hectarea", "plantas por hectarea", "tresbolillo", "marco real", "olivos por hectarea"],
        "intro": "Pon la superficie, elige la disposición y las distancias. En un marco de 6 x 4, la primera distancia es entre filas (6 m) y la segunda entre plantas de la misma fila (4 m).",
        "campos": [
            {"id": "sup", "etiqueta": "Superficie", "valor": 1, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la superficie", "tipo": "opciones", "valor": "ha",
             "opciones": [("ha", "Hectáreas"), ("m2", "Metros cuadrados")]},
            {"id": "disp", "etiqueta": "Disposición", "tipo": "opciones", "valor": "rect",
             "opciones": [("rect", "Rectangular o marco real (filas y columnas)"), ("tres", "Al tresbolillo (triángulos iguales)")]},
            {"id": "a", "etiqueta": "Distancia entre filas", "valor": 6, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"disp": {"rect": "Distancia entre filas", "tres": None}}},
            {"id": "b", "etiqueta": "Distancia entre plantas de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"disp": {"rect": "Distancia entre plantas de la fila", "tres": "Distancia entre cada planta y las de al lado"}}},
            {"id": "pre", "etiqueta": "Precio de cada planta (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var m2 = v.u === "ha" ? v.sup * 10000 : v.sup;
if (!(m2 > 0)) return "Pon la superficie.";
if (!(v.b > 0) || (v.disp === "rect" && !(v.a > 0))) return "Pon las distancias de plantación.";
var cada = v.disp === "rect" ? v.a * v.b : v.b * v.b * Math.sqrt(3) / 2;
var n = Math.floor(m2 / cada + 1e-9);
var res = [["Plantas que caben (aprox.)", n, "int"],
           ["Plantas por hectárea", 10000 / cada, "int"],
           ["Superficie por planta (m²)", cada, "num"]];
if (v.disp === "tres") res.push(["Distancia entre filas del tresbolillo (m)", v.b * Math.sqrt(3) / 2, "num"]);
if (v.pre > 0) res.push(["Coste de las plantas", n * v.pre, "eur"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada planta ocupa un rectángulo (o un rombo, al tresbolillo) de terreno. El número de plantas es la superficie dividida entre lo que ocupa cada una:</p>
<code class="formula">rectangular: plantas = superficie / (a · b) &nbsp;&nbsp; tresbolillo: plantas = superficie / (d² · √3 / 2)</code>
<p>El marco real es el caso rectangular con las dos distancias iguales (7 x 7, por ejemplo). Al tresbolillo, cada planta queda a la misma distancia de las seis que la rodean, y caben un 15,5 % más que en marco real con la misma distancia.</p>
<h2>Ejemplo</h2>
<p>Una hectárea (10 000 m²) con un marco de 6 x 4 m: cada planta ocupa 24 m², así que caben <strong>416 plantas</strong>. Con un marco real de 7 x 7 caben 204, y al tresbolillo a 7 m, 235.</p>
<h2>Ten en cuenta</h2>
<p>El cálculo es teórico: en la realidad se pierden plantas por los bordes, los caminos, las cabeceras para girar con el tractor y la forma irregular de la parcela. Deja libre la franja que necesite la maquinaria y, si la parcela linda con otras, respeta las distancias a los lindes que marquen las normas de tu municipio o comunidad.</p>
""",
        "faq": [
            ("¿Cuántos olivos caben en una hectárea?", "En olivar tradicional, con marcos de 10 x 10 o 12 x 12, unos 70-100; en intensivo, con 7 x 5 o 6 x 6, de 280 a 400, y en superintensivo, con 4 x 1,5, más de 1600."),
            ("¿Qué es mejor, marco real o tresbolillo?", "El tresbolillo aprovecha mejor el terreno y reparte mejor la luz, pero el marco real o rectangular facilita el paso de la maquinaria en dos direcciones."),
            ("¿Cuántas cepas de viña caben en una hectárea?", "Con un marco de 3 x 1,2 m, unas 2777; con 2,5 x 1 m, 4000. Depende de la variedad, el clima y si se cultiva en espaldera o en vaso."),
        ],
        "relacionadas": ["plantas-por-metro-cuadrado", "hectareas-metros", "fanegas-a-hectareas", "area-terreno-irregular"],
    },
    {
        "slug": "lena-estereo-kilos",
        "titulo": "Calculadora de leña: estéreos, metros cúbicos y kilos",
        "titulo_seo": "Cuántos kilos tiene un estéreo de leña de encina, roble o pino",
        "categoria": "jardin-y-campo",
        "descripcion": "Convierte la leña entre estéreos (leña apilada), metros cúbicos a granel, madera maciza y kilos según el tipo de madera, y estima la energía que da.",
        "palabras": ["estereo de leña kilos", "cuantos kilos tiene un estereo", "leña metro cubico kilos", "peso leña encina", "convertir estereos a kilos", "leña a granel"],
        "intro": "Elige la madera, qué medida tienes y la cantidad. Un estéreo es un metro cúbico de leña bien apilada, con los huecos incluidos.",
        "campos": [
            {"id": "mad", "etiqueta": "Tipo de madera", "tipo": "opciones", "valor": "950",
             "opciones": [("950", "Encina"), ("900", "Olivo"), ("800", "Eucalipto"), ("750", "Roble"), ("700", "Haya o fresno"), ("550", "Pino"), ("450", "Chopo"), ("otra", "Otra densidad")]},
            {"id": "den", "etiqueta": "Densidad de la madera seca", "valor": 650, "paso": "any", "min": 0, "unidad": "kg/m³",
             "segun": {"mad": {"950": None, "900": None, "800": None, "750": None, "700": None, "550": None, "450": None, "otra": "Densidad de la madera seca"}}},
            {"id": "med", "etiqueta": "Qué medida tienes", "tipo": "opciones", "valor": "est",
             "opciones": [("est", "Estéreos (leña apilada)"), ("gra", "Metros cúbicos a granel (echada sin apilar)"), ("kg", "Kilos")]},
            {"id": "q", "etiqueta": "Cantidad", "valor": 2, "paso": "any", "min": 0},
            {"id": "fa", "etiqueta": "Madera maciza por estéreo", "valor": 0.7, "paso": "any", "min": 0.3, "max": 1,
             "ayuda": "Unos 0,7 m³ con troncos rectos bien apilados; menos con troncos torcidos o ramas."},
            {"id": "fg", "etiqueta": "Madera maciza por m³ a granel", "valor": 0.45, "paso": "any", "min": 0.2, "max": 1},
        ],
        "calculo": r"""
var d = v.mad === "otra" ? v.den : Number(v.mad);
if (!(v.q > 0)) return "Pon la cantidad.";
if (!(d > 0) || !(v.fa > 0) || !(v.fg > 0)) return "Revisa la densidad y los factores.";
var maciza = v.med === "est" ? v.q * v.fa : v.med === "gra" ? v.q * v.fg : v.q / d;
var kg = maciza * d;
return [["Kilos de leña", kg, "int"],
        ["Estéreos (apilada)", maciza / v.fa, "num"],
        ["Metros cúbicos a granel", maciza / v.fg, "num"],
        ["Madera maciza (m³)", maciza, "num"],
        ["Energía aproximada (kWh, con un 20 % de humedad)", kg * 4, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La leña apilada tiene huecos entre los troncos. Por eso se distingue entre la madera maciza (sin huecos), el estéreo (un metro cúbico apilado) y el metro cúbico a granel (la leña cortada echada sin ordenar, con más huecos):</p>
<code class="formula">madera maciza = estéreos · 0,7 = m³ a granel · 0,45 &nbsp;&nbsp; kilos = madera maciza · densidad</code>
<h2>Ejemplo</h2>
<p>Dos estéreos de encina: 2 · 0,7 = 1,4 m³ de madera maciza, que con unos 950 kg/m³ pesan unos <strong>1330 kg</strong>. Esa misma leña ocupa unos 3,1 m³ si te la traen a granel, y da unos 5300 kWh de calor.</p>
<h2>Valores orientativos</h2>
<p>Las densidades son aproximadas para leña seca, con un 15-20 % de humedad; varían con la zona y el árbol. Los factores de apilado también cambian con la longitud y la forma de los troncos. La leña verde puede pesar un 50 % más por el agua que tiene, y además calienta mucho menos: compra la leña por peso solo si está seca, y por volumen si no sabes cómo está. La energía usa el poder calorífico típico de la leña seca, unos 4 kWh por kilo.</p>
""",
        "faq": [
            ("¿Cuántos kilos tiene un estéreo de encina?", "Bien seca y apilada, unos 650-700 kg. Si los troncos están torcidos o mal apilados, menos, porque hay más huecos."),
            ("¿Qué es mejor, comprar leña por kilos o por estéreos?", "Por kilos solo si está bien seca: si está húmeda, pagas agua. Por estéreos, fíjate en que esté bien apilada."),
            ("¿Cuánta leña gasto en un invierno?", "Depende de la casa, el clima y la estufa. Una vivienda que se calienta solo con leña en una zona fría puede gastar de 4 a 8 toneladas al año; como apoyo, de 1 a 3."),
        ],
        "relacionadas": ["coste-calefaccion-pellets", "gasto-calefaccion", "densidad-masa-volumen"],
    },
    {
        "slug": "rendimiento-cosecha-hectarea",
        "titulo": "Calculadora de rendimiento de una cosecha por hectárea",
        "titulo_seo": "Rendimiento de una cosecha en kilos por hectárea y por metro cuadrado",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el rendimiento de tu cosecha en kilos por hectárea, toneladas por hectárea y kilos por metro cuadrado, y estima la producción y el valor de toda la finca.",
        "palabras": ["rendimiento por hectarea", "kilos por hectarea", "toneladas por hectarea", "rendimiento cosecha", "produccion por hectarea", "calcular rendimiento cultivo"],
        "intro": "Pon los kilos cosechados y la superficie de la que salen. Si has cosechado solo una muestra, pon la superficie total para estimar la producción de toda la finca.",
        "campos": [
            {"id": "kg", "etiqueta": "Kilos cosechados", "valor": 450, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "sup", "etiqueta": "Superficie cosechada", "valor": 1000, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la superficie", "tipo": "opciones", "valor": "m2",
             "opciones": [("m2", "Metros cuadrados"), ("ha", "Hectáreas")]},
            {"id": "tot", "etiqueta": "Superficie total de la finca (opcional)", "valor": 2.5, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pre", "etiqueta": "Precio de venta (opcional)", "valor": 0.4, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
var ha = v.u === "ha" ? v.sup : v.sup / 10000;
if (!(v.kg > 0) || !(ha > 0)) return "Pon los kilos y la superficie.";
var r = v.kg / ha;
var res = [["Rendimiento (kg/ha)", r, "int"],
           ["Rendimiento (t/ha)", r / 1000, "num"],
           ["Kilos por metro cuadrado", r / 10000, "num"]];
if (v.pre > 0) res.push(["Valor por hectárea", r * v.pre, "eur0"]);
if (v.tot > 0) {
  res.push(["Producción estimada de toda la finca (kg)", r * v.tot, "int"]);
  if (v.pre > 0) res.push(["Valor estimado de toda la finca", r * v.tot * v.pre, "eur0"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">rendimiento (kg/ha) = kilos cosechados / hectáreas &nbsp;&nbsp; 1 ha = 10 000 m² &nbsp;&nbsp; 1 t/ha = 1000 kg/ha = 0,1 kg/m²</code>
<h2>Ejemplo</h2>
<p>De una muestra de 1000 m² (0,1 ha) sacas 450 kg: el rendimiento es de <strong>4500 kg/ha</strong>, o 4,5 t/ha. En una finca de 2,5 ha, eso son unos 11 250 kg; a 0,40 €/kg, unos 4500 €.</p>
<h2>Cómo tomar una buena muestra</h2>
<p>Si estimas la cosecha con una muestra, elige varias zonas representativas (no solo la mejor ni la peor), mide bien su superficie y pesa lo cosechado con la humedad con la que se va a vender. En cereales, el precio suele ir referido a una humedad concreta, así que un grano más húmedo pesa más pero se paga menos. La producción real de la finca cambia con los bordes, las zonas peores y las pérdidas en la cosecha.</p>
""",
        "faq": [
            ("¿Cuál es un buen rendimiento de trigo?", "En España, el trigo de secano suele dar de 2 a 4 t/ha según la zona y el año, y el de regadío puede pasar de 6 t/ha. Compara con los datos de tu comarca y con tus años anteriores."),
            ("¿Cómo paso de kilos por fanega a kilos por hectárea?", "Pasa primero la superficie a hectáreas con la calculadora de fanegas, porque la fanega cambia mucho de una zona a otra."),
            ("¿Cuenta el precio los gastos?", "No: el valor es lo que cobrarías por la cosecha. Para saber lo que ganas, réstale semillas, abono, tratamientos, gasóleo, maquinaria y mano de obra."),
        ],
        "relacionadas": ["hectareas-metros", "fanegas-a-hectareas", "marco-plantacion", "precio-por-kilo"],
    },
    {
        "slug": "vallado-finca",
        "titulo": "Calculadora de vallado de una finca: metros de malla y postes",
        "titulo_seo": "Cuántos metros de malla, postes y alambre necesito para vallar un terreno",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los metros de valla, los postes, los rollos de malla y el alambre que necesitas para cercar un terreno o un huerto, quitando las puertas.",
        "palabras": ["vallado finca", "cuantos postes necesito", "metros de malla", "cercar terreno", "rollos malla simple torsion", "presupuesto vallado"],
        "intro": "Pon las medidas de la parcela (si es rectangular) o su perímetro, las puertas y cómo vas a montar la valla. Los rollos de malla suelen ser de 25 o 50 metros.",
        "campos": [
            {"id": "forma", "etiqueta": "Forma de la parcela", "tipo": "opciones", "valor": "rect",
             "opciones": [("rect", "Rectangular"), ("per", "Conozco el perímetro")]},
            {"id": "l", "etiqueta": "Largo", "valor": 50, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"forma": {"rect": "Largo", "per": "Perímetro"}}},
            {"id": "an", "etiqueta": "Ancho", "valor": 30, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"forma": {"rect": "Ancho", "per": None}}},
            {"id": "np", "etiqueta": "Número de puertas", "valor": 1, "paso": 1, "min": 0},
            {"id": "ap", "etiqueta": "Ancho de cada puerta", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "sep", "etiqueta": "Separación entre postes", "valor": 2.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "rollo", "etiqueta": "Metros de cada rollo de malla", "valor": 25, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "hil", "etiqueta": "Hilos de alambre tensor", "valor": 3, "paso": 1, "min": 0},
            {"id": "pm", "etiqueta": "Precio de cada rollo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pp", "etiqueta": "Precio de cada poste (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var per = v.forma === "rect" ? 2 * (v.l + v.an) : v.l;
if (!(per > 0) || (v.forma === "rect" && !(v.an > 0))) return "Pon las medidas de la parcela.";
if (!(v.sep > 0) || !(v.rollo > 0)) return "Pon la separación entre postes y los metros del rollo.";
var np = Math.max(0, Math.round(v.np || 0)), lv = per - np * (v.ap || 0);
if (!(lv > 0)) return "Las puertas ocupan todo el perímetro: revisa sus medidas.";
var postes = Math.ceil(lv / v.sep - 1e-9) + np;
var rollos = Math.ceil(lv / v.rollo - 1e-9);
var res = [["Metros de valla (sin las puertas)", lv, "num"],
           ["Postes (incluidos los de las puertas)", postes, "int"],
           ["Rollos de malla", rollos, "int"],
           ["Alambre tensor (m)", lv * (v.hil || 0), "num"],
           ["Perímetro total (m)", per, "num"]];
if (v.forma === "rect") res.push(["Superficie de la parcela (m²)", v.l * v.an, "num"]);
var cost = rollos * (v.pm || 0) + postes * (v.pp || 0);
if (cost > 0) res.push(["Coste de malla y postes", cost, "eur"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se mide el perímetro y se quitan las puertas. Los postes van a la distancia que elijas; en un cercado cerrado hay tantos postes como tramos, más uno por cada puerta, porque cada hueco necesita un poste a cada lado:</p>
<code class="formula">metros de valla = perímetro − puertas &nbsp;&nbsp; postes = metros / separación (redondeado arriba) + puertas &nbsp;&nbsp; rollos = metros / metros del rollo</code>
<h2>Ejemplo</h2>
<p>Una parcela de 50 x 30 m tiene 160 m de perímetro. Con una puerta de 3 m quedan 157 m de valla: a 2,5 m entre postes necesitas <strong>64 postes</strong>, 7 rollos de 25 m y 471 m de alambre para tres hilos.</p>
<h2>Consejos</h2>
<p>En las esquinas, en las puertas y cada 25-50 m en tramos largos, pon postes de tensión más gruesos, con tornapuntas que los refuercen, y compra algo de alambre de más para atar la malla. En terrenos con desnivel, el perímetro real es algo mayor que el medido en el plano. Antes de vallar, consulta en tu ayuntamiento si necesitas licencia o comunicación y qué alturas y materiales se permiten en suelo rústico o urbano.</p>
""",
        "faq": [
            ("¿Cada cuánto se ponen los postes?", "Con malla de simple torsión, lo habitual es entre 2,5 y 3 m. Con malla anudada ganadera, se pueden separar algo más; con terreno blando o mucho viento, mejor juntarlos."),
            ("¿Cuánto se entierra un poste?", "Como orientación, una cuarta parte de su longitud o al menos 40-50 cm, y más en los postes de esquina y de tensión, que conviene recibir con hormigón."),
            ("¿Necesito permiso para vallar mi finca?", "Depende del municipio y del tipo de suelo: muchos ayuntamientos piden licencia o comunicación previa y limitan la altura y los materiales. Pregunta antes de empezar."),
        ],
        "relacionadas": ["perimetro-figuras", "area-terreno-irregular", "metros-lineales-a-cuadrados", "hectareas-metros"],
    },
    {
        "slug": "dosis-fitosanitario",
        "titulo": "Calculadora de dosis de fitosanitario para el pulverizador",
        "titulo_seo": "Cuánto producto echar en la mochila o el depósito según la dosis de la etiqueta",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos mililitros o gramos de producto echar en la mochila o el depósito del pulverizador según la dosis de la etiqueta (%, ml/l, cc/hl o l/ha).",
        "palabras": ["dosis fitosanitario", "cuanto producto echar mochila", "dosis por litro", "cc por hectolitro", "litros por hectarea pulverizador", "calcular dosis herbicida"],
        "intro": "Elige cómo da la dosis la etiqueta del producto y pon la capacidad de tu mochila o depósito. Si la dosis es por hectárea, pon también los litros de caldo por hectárea que gastas.",
        "campos": [
            {"id": "tipo", "etiqueta": "Cómo viene la dosis en la etiqueta", "tipo": "opciones", "valor": "pct",
             "opciones": [("pct", "En % (de producto en el agua)"), ("mll", "En ml o g por litro"), ("hl", "En ml (cc) o g por hectolitro (100 l)"), ("ha", "En litros o kg por hectárea")]},
            {"id": "d", "etiqueta": "Dosis de la etiqueta", "valor": 0.2, "paso": "any", "min": 0,
             "segun": {"tipo": {"pct": "Dosis de la etiqueta (%)", "mll": "Dosis de la etiqueta (ml o g por litro)", "hl": "Dosis de la etiqueta (ml o g por 100 l)", "ha": "Dosis de la etiqueta (l o kg por ha)"}}},
            {"id": "cal", "etiqueta": "Caldo que gastas por hectárea", "valor": 400, "paso": "any", "min": 0, "unidad": "l/ha",
             "segun": {"tipo": {"pct": None, "mll": None, "hl": None, "ha": "Caldo que gastas por hectárea"}}},
            {"id": "dep", "etiqueta": "Capacidad de la mochila o el depósito", "valor": 16, "paso": "any", "min": 0, "unidad": "l"},
        ],
        "calculo": r"""
if (!(v.d > 0) || !(v.dep > 0)) return "Pon la dosis y la capacidad del depósito.";
var mlPorL;
if (v.tipo === "pct") mlPorL = v.d * 10;
else if (v.tipo === "mll") mlPorL = v.d;
else if (v.tipo === "hl") mlPorL = v.d / 100;
else { if (!(v.cal > 0)) return "Pon los litros de caldo que gastas por hectárea."; mlPorL = v.d * 1000 / v.cal; }
var res = [["Producto para el depósito (ml o g)", mlPorL * v.dep, "num"],
           ["Producto por litro de agua (ml o g)", mlPorL, "num"],
           ["Producto por cada 100 l (ml o g)", mlPorL * 100, "num"],
           ["Concentración del caldo", mlPorL / 10, "pct"]];
if (v.tipo === "ha") res.push(["Superficie que tratas con un depósito (m²)", v.dep / v.cal * 10000, "int"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Todas las formas de dar la dosis se pasan a mililitros (o gramos) por litro de agua y se multiplican por la capacidad del depósito:</p>
<code class="formula">0,1 % = 1 ml/l = 100 ml/hl &nbsp;&nbsp; por hectárea: ml por litro = dosis (l/ha) · 1000 / caldo (l/ha)</code>
<h2>Ejemplos</h2>
<p>Una dosis del 0,2 % en una mochila de 16 litros: 2 ml por litro, <strong>32 ml</strong> de producto. Una dosis de 150 cc/hl en un depósito de 600 l: 1,5 ml por litro, 900 ml. Una dosis de 2 l/ha con un gasto de 400 l de caldo por hectárea: 5 ml por litro, 80 ml en la mochila de 16 l, que trata unos 400 m².</p>
<h2>Seguridad y normativa</h2>
<p>La dosis, el cultivo, el plazo de seguridad y el equipo de protección los marca la etiqueta de cada producto, y en España es obligatorio seguirla. Para usar productos de uso profesional hace falta el carné de aplicador, según el Real Decreto 1311/2012. Mide el producto con un vaso dosificador, prepara solo el caldo que vayas a gastar y no apliques con viento ni con lluvia prevista. La calculadora solo hace la cuenta: no sustituye a la etiqueta.</p>
""",
        "faq": [
            ("¿Qué significa una dosis del 0,1 %?", "Un mililitro (o un gramo) de producto por cada litro de agua: 100 ml por cada 100 litros."),
            ("¿Qué es un cc por hectolitro?", "Un centímetro cúbico, es decir, un mililitro, de producto por cada 100 litros de agua. 200 cc/hl son 2 ml por litro."),
            ("¿Cómo sé cuántos litros de caldo gasto por hectárea?", "Llena el depósito, trata una superficie conocida (por ejemplo, 500 m²) y mide cuánto has gastado. Multiplica por 10 000 y divide entre los metros tratados."),
        ],
        "relacionadas": ["dilucion-concentracion", "abono-npk", "regla-de-tres", "goteo-tiempo-riego"],
    },
]

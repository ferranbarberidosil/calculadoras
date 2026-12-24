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
        "descripcion": "Calcula el rendimiento de tu cosecha en kilos y toneladas por hectárea y por metro cuadrado, y estima la producción y el valor de toda la finca.",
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
    {
        "slug": "riego-jardin-litros",
        "titulo": "Calculadora de litros de riego para el jardín",
        "titulo_seo": "Cuántos litros de agua necesita mi jardín o huerto a la semana",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos litros de riego a la semana necesita tu jardín, césped o huerto según la superficie, el clima, las plantas, el sistema de riego y la lluvia.",
        "palabras": ["litros riego jardin", "cuanta agua necesita el cesped", "litros por metro cuadrado riego", "riego semanal jardin", "agua para regar huerto", "evapotranspiracion riego"],
        "intro": "Pon los metros cuadrados que riegas, elige el clima de la época, el tipo de plantas y el sistema de riego. Si ha llovido, pon los litros de lluvia de la semana.",
        "campos": [
            {"id": "m2", "etiqueta": "Superficie que riegas", "valor": 100, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "eto", "etiqueta": "Clima de la época", "tipo": "opciones", "valor": "5",
             "opciones": [("1.5", "Invierno o fresco y nublado"), ("3", "Primavera u otoño suave"), ("4", "Verano templado (norte, costa)"), ("5", "Verano cálido"), ("6.5", "Verano muy caluroso y seco (interior, sur)")]},
            {"id": "kc", "etiqueta": "Tipo de plantas", "tipo": "opciones", "valor": "0.8",
             "opciones": [("0.8", "Césped"), ("1", "Huerto en plena producción"), ("0.6", "Macizos de flores y arbustos"), ("0.5", "Frutales y árboles"), ("0.3", "Plantas mediterráneas o xerojardín")]},
            {"id": "ef", "etiqueta": "Sistema de riego", "tipo": "opciones", "valor": "0.75",
             "opciones": [("0.75", "Aspersores o difusores"), ("0.9", "Goteo o exudante"), ("0.6", "Manguera a mano")]},
            {"id": "ll", "etiqueta": "Lluvia de la semana", "valor": 0, "paso": "any", "min": 0, "unidad": "l/m²"},
            {"id": "rs", "etiqueta": "Riegos por semana", "valor": 3, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.m2 > 0) || !(v.rs > 0)) return "Pon la superficie y los riegos por semana.";
var nec = Number(v.eto) * Number(v.kc) * 7;
var util = Math.max(0, nec - v.ll * 0.75);
var dosis = util / Number(v.ef), litros = dosis * v.m2;
return [["Litros de riego a la semana", Math.round(litros), "int"],
        ["Litros por metro cuadrado a la semana", dosis, "num"],
        ["Litros en cada riego", Math.round(litros / v.rs), "int"],
        ["Litros por m² en cada riego", dosis / v.rs, "num"],
        ["Agua que consumen las plantas (l/m² a la semana)", nec, "num"],
        ["Litros al mes (30 días)", Math.round(litros / 7 * 30), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las plantas pierden agua por las hojas y el suelo la pierde por evaporación. Los agrónomos lo llaman evapotranspiración: la de referencia (ETo) depende del clima y se mide en milímetros al día, que es lo mismo que litros por metro cuadrado. Cada tipo de planta consume una parte de esa cifra (su coeficiente, Kc).</p>
<code class="formula">necesidad (l/m² a la semana) = ETo · Kc · 7 − lluvia · 0,75<br>riego = necesidad / eficiencia del riego · superficie</code>
<p>Contamos solo un 75 % de la lluvia, porque parte se escurre o se evapora. La eficiencia corrige el agua que se pierde por el camino: un aspersor moja también donde no hace falta y parte se la lleva el viento; el goteo pierde muy poco.</p>
<h2>Valores que usamos</h2>
<ul>
<li>ETo: de 1,5 mm/día en invierno a 6,5 mm/día en un verano muy caluroso del interior.</li>
<li>Kc: césped 0,8; huerto en producción 1; flores y arbustos 0,6; frutales 0,5; plantas mediterráneas 0,3.</li>
<li>Eficiencia: goteo 90 %, aspersión 75 %, manguera 60 %.</li>
</ul>
<h2>Ejemplo</h2>
<p>100 m² de césped en un verano cálido, con aspersores y sin lluvia: 5 · 0,8 · 7 = 28 l/m² a la semana; con la eficiencia, unos 37 l/m², es decir, <strong>unos 3.700 litros a la semana</strong>, en 3 riegos de unos 1.250 litros.</p>
<p>Si quieres datos de tu zona, el Ministerio de Agricultura publica la ETo diaria de muchas estaciones en la red SiAR.</p>
""",
        "faq": [
            ("¿Cuántos litros por metro cuadrado necesita el césped en verano?", "Entre 25 y 45 litros por metro cuadrado a la semana, según el calor y el tipo de césped. En primavera y otoño, aproximadamente la mitad."),
            ("¿Es mejor regar poco cada día o mucho pocos días?", "Para el césped y los árboles es mejor regar a fondo 2 o 3 veces por semana: las raíces bajan más y aguantan mejor el calor. Las plantas recién sembradas sí necesitan riegos cortos y frecuentes."),
            ("¿Cuánto tiempo tengo que dejar el aspersor?", "Divide los litros por m² de cada riego entre la pluviometría del aspersor (litros por m² y hora, viene en su ficha). Por ejemplo, 12 l/m² con un aspersor de 15 l/m²·h son unos 48 minutos."),
        ],
        "relacionadas": ["goteo-tiempo-riego", "deposito-agua-lluvia", "consumo-agua-casa"],
    },
    {
        "slug": "compost-proporcion",
        "titulo": "Calculadora de proporción para el compost: verdes y marrones",
        "titulo_seo": "Cuánto material marrón añadir al compost según los restos verdes (relación C/N)",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas hojas secas, paja o cartón mezclar con los restos de cocina o el césped para que el compost tenga una relación C/N de 30.",
        "palabras": ["proporcion compost verde marron", "relacion carbono nitrogeno compost", "compost casero proporciones", "cuanta hoja seca para compost", "compostaje c/n 30", "compost huele mal"],
        "intro": "Elige el material verde (húmedo y rico en nitrógeno) y cuántos kilos tienes, y el material marrón (seco y rico en carbono) que vas a mezclar.",
        "campos": [
            {"id": "ver", "etiqueta": "Material verde", "tipo": "opciones", "valor": "cocina",
             "opciones": [("cocina", "Restos de fruta y verdura"), ("cesped", "Césped recién cortado"), ("cafe", "Posos de café"), ("estiercol", "Estiércol de vaca o caballo")]},
            {"id": "kg", "etiqueta": "Kilos de material verde", "valor": 10, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "mar", "etiqueta": "Material marrón", "tipo": "opciones", "valor": "hojas",
             "opciones": [("hojas", "Hojas secas"), ("paja", "Paja"), ("poda", "Restos de poda triturados"), ("carton", "Cartón o papel troceado")]},
            {"id": "cn", "etiqueta": "Relación C/N que buscas", "valor": 30, "paso": "any", "min": 20, "max": 40},
        ],
        "calculo": r"""
var V = {cocina: [0.8, 15, 0.45], cesped: [0.8, 20, 0.3], cafe: [0.6, 20, 0.5], estiercol: [0.75, 22, 0.7]};
var M = {hojas: [0.15, 50, 0.08], paja: [0.12, 80, 0.05], poda: [0.35, 100, 0.25], carton: [0.1, 350, 0.1]};
var a = V[v.ver], b = M[v.mar], o = v.cn;
if (!(v.kg > 0) || !(o > a[1]) || !(o < b[1])) return "Pon los kilos de verde y una relación C/N entre 20 y 40.";
var c1 = v.kg * (1 - a[0]) * 0.45, n1 = c1 / a[1];
var c2 = (1 - b[0]) * 0.45, n2 = c2 / b[1];
var x = (c1 - o * n1) / (o * n2 - c2);
var lv = v.kg / a[2], lm = x / b[2];
var agua = v.kg * a[0] + x * b[0], hum = agua / (v.kg + x) * 100;
return [["Material marrón (kg)", x, "num"],
        ["Material marrón (litros aprox.)", Math.round(lm), "int"],
        ["Material verde (litros aprox.)", Math.round(lv), "int"],
        ["Proporción en volumen (marrón por cada parte de verde)", lm / lv, "num"],
        ["Humedad de la mezcla", hum, "pct"],
        ["Relación C/N del verde y del marrón", a[1] + " y " + b[1], "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los microorganismos del compost necesitan unas 25-30 partes de carbono por cada parte de nitrógeno (relación C/N). Los materiales verdes tienen mucho nitrógeno y agua; los marrones, mucho carbono y poca agua. Calculamos el carbono y el nitrógeno de cada uno a partir de su humedad y su relación C/N típica (suponiendo un 45 % de carbono en la materia seca) y buscamos la cantidad de marrón que da la relación que quieres:</p>
<code class="formula">kg de marrón = (C<sub>verde</sub> − C/N · N<sub>verde</sub>) / (C/N · N<sub>marrón</sub> − C<sub>marrón</sub>)</code>
<h2>Valores orientativos</h2>
<ul>
<li>Restos de fruta y verdura: C/N 15, 80 % de agua. Césped: C/N 20. Posos de café: C/N 20. Estiércol: C/N 22.</li>
<li>Hojas secas: C/N 50. Paja: C/N 80. Restos de poda: C/N 100. Cartón: C/N 350.</li>
</ul>
<h2>Ejemplo</h2>
<p>10 kg de restos de cocina necesitan unos <strong>6 kg de hojas secas</strong>. Como las hojas abultan mucho, son unos 75 litros frente a unos 22 litros de restos: más o menos 3 cubos de hojas por cada cubo de verde, que es la regla que se suele dar.</p>
<h2>La humedad</h2>
<p>El compost va bien con un 50-60 % de humedad: como una esponja escurrida. Si la mezcla queda por encima del 65 %, se apelmaza y huele; añade más marrón. Si queda por debajo del 40 %, riégala.</p>
""",
        "faq": [
            ("¿Por qué huele mal mi compost?", "Casi siempre por exceso de verde o de agua: falta aire y empieza a pudrirse. Añade material marrón, mézclalo bien y voltéalo para airearlo."),
            ("¿Por qué no se calienta el compost?", "Suele faltar nitrógeno (demasiado marrón), humedad o volumen. Añade restos verdes, riégalo un poco y procura que el montón tenga al menos un metro cúbico."),
            ("¿Qué no debo echar al compost doméstico?", "Carne, pescado, lácteos, grasas, excrementos de perros y gatos y plantas enfermas o tratadas con herbicidas."),
        ],
        "relacionadas": ["abono-npk", "tierra-macetas-litros", "deposito-agua-lluvia"],
    },
    {
        "slug": "gallinas-huevos",
        "titulo": "Calculadora de huevos y pienso de gallinas",
        "titulo_seo": "Cuántos huevos ponen mis gallinas y cuánto me cuesta cada docena",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos huevos ponen tus gallinas a la semana y al año, cuánto pienso comen y cuánto te cuesta cada docena frente a comprarla.",
        "palabras": ["cuantos huevos pone una gallina", "cuanto come una gallina", "coste huevos caseros", "pienso gallinas kilos", "gallinas ponedoras huevos al año", "merece la pena tener gallinas"],
        "intro": "Pon cuántas gallinas tienes, el tipo, cuánto pienso comen y su precio. Si quieres comparar, pon lo que te cuesta la docena en la tienda.",
        "campos": [
            {"id": "n", "etiqueta": "Número de gallinas", "valor": 4, "paso": 1, "min": 1},
            {"id": "tipo", "etiqueta": "Tipo de gallina", "tipo": "opciones", "valor": "280",
             "opciones": [("280", "Ponedora híbrida, primer o segundo año (280 huevos al año)"), ("180", "Raza autóctona o rústica (180 huevos al año)"), ("120", "Ornamental o gallina de más de 3 años (120 huevos al año)"), ("otra", "Otra cantidad")]},
            {"id": "ha", "etiqueta": "Huevos al año por gallina", "valor": 200, "paso": 1, "min": 0,
             "segun": {"tipo": {"280": None, "180": None, "120": None, "otra": "Huevos al año por gallina"}}},
            {"id": "g", "etiqueta": "Pienso por gallina y día", "valor": 120, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "pp", "etiqueta": "Precio del pienso", "valor": 0.6, "paso": "any", "min": 0, "unidad": "€/kg"},
            {"id": "pt", "etiqueta": "Precio de la docena en la tienda", "valor": 3, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var ha = v.tipo === "otra" ? v.ha : Number(v.tipo);
if (!(v.n > 0) || !(ha > 0)) return "Pon las gallinas y los huevos al año.";
var hy = v.n * ha, kg = v.n * v.g * 365 / 1000, coste = kg * v.pp, doc = hy / 12;
var r = [["Huevos a la semana", hy / 52, "num"], ["Huevos al año", Math.round(hy), "int"], ["Docenas al año", doc, "num"],
         ["Pienso al mes (kg)", kg / 12, "num"], ["Pienso al año (kg)", kg, "num"], ["Coste del pienso al año", coste, "eur"],
         ["Coste de pienso por docena", coste / doc, "eur"]];
if (v.pt > 0) r.push(["Ahorro al año frente a la tienda (solo pienso)", doc * v.pt - coste, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">huevos al año = gallinas · huevos por gallina &nbsp;&nbsp; pienso al año = gallinas · gramos al día · 365 / 1000<br>coste por docena = coste del pienso / (huevos / 12)</code>
<h2>Cuántos huevos pone una gallina</h2>
<p>Una ponedora híbrida joven (las rubias o negras de granja) puede poner unos 280 huevos al año. Una raza autóctona o rústica pone menos, hacia 150-200, y vive más. Con la edad la puesta baja cada año, y casi todas paran en otoño, durante la muda, y en los días cortos de invierno.</p>
<h2>Cuánto comen</h2>
<p>Una gallina come entre 100 y 150 g de pienso al día, según su tamaño, el frío y lo que picotee en el campo. Si come hierba y restos de verdura, gasta algo menos de pienso.</p>
<h2>Ejemplo</h2>
<p>4 ponedoras híbridas que comen 120 g al día con pienso a 0,60 €/kg: 1.120 huevos al año (más de 21 a la semana) y 175 kg de pienso, que cuestan unos 105 €. Sale a <strong>1,13 € la docena</strong> de pienso.</p>
<p>El cálculo solo cuenta el pienso. Súmale el gallinero, la paja o viruta para la cama, el grano extra, las vacunas o desparasitaciones y las gallinas que tengas que reponer.</p>
""",
        "faq": [
            ("¿Cuántas gallinas necesito para una familia?", "Para una familia de cuatro que come unos 20 huevos a la semana, bastan 4 o 5 ponedoras jóvenes; con razas rústicas, 6 o 7."),
            ("¿Necesitan un gallo para poner huevos?", "No. Las gallinas ponen igual sin gallo; solo hace falta para que los huevos estén fecundados."),
            ("¿Por qué han dejado de poner?", "Lo más habitual es la muda de otoño o la falta de horas de luz en invierno. También influyen el estrés, el calor fuerte, la falta de calcio o de agua y la edad."),
        ],
        "relacionadas": ["precio-por-kilo", "rendimiento-cosecha-hectarea", "vallado-finca"],
    },
    {
        "slug": "calendario-siembra-cosecha",
        "titulo": "Calculadora de fecha de cosecha según la siembra",
        "titulo_seo": "Cuándo se cosecha: fecha de cosecha del huerto según la fecha de siembra o trasplante",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuándo podrás cosechar tomates, lechugas, calabacines, patatas y otras hortalizas según la fecha de siembra o de trasplante.",
        "palabras": ["cuando se cosecha", "dias desde siembra hasta cosecha", "fecha cosecha tomate", "cuanto tarda en crecer lechuga", "calendario huerto", "ciclo cultivo hortalizas"],
        "intro": "Elige el cultivo y pon la fecha en que lo sembraste o trasplantaste (según indica cada cultivo). Te damos la fecha aproximada en que empezarás a cosechar.",
        "campos": [
            {"id": "c", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "tomate",
             "opciones": [("tomate", "Tomate (desde el trasplante)"), ("pimiento", "Pimiento (desde el trasplante)"), ("berenjena", "Berenjena (desde el trasplante)"),
                          ("lechuga", "Lechuga (desde el trasplante)"), ("cebolla", "Cebolla (desde el trasplante)"), ("calabacin", "Calabacín (desde la siembra)"),
                          ("pepino", "Pepino (desde la siembra)"), ("judia", "Judía verde (desde la siembra)"), ("zanahoria", "Zanahoria (desde la siembra)"),
                          ("rabano", "Rábano (desde la siembra)"), ("espinaca", "Espinaca (desde la siembra)"), ("guisante", "Guisante (desde la siembra)"),
                          ("patata", "Patata (desde la plantación)"), ("ajo", "Ajo (desde la plantación de los dientes)"), ("melon", "Melón o sandía (desde la siembra)"),
                          ("maiz", "Maíz dulce (desde la siembra)")]},
            {"id": "f", "etiqueta": "Fecha de siembra o trasplante", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var C = {tomate: [70, 90, 60], pimiento: [75, 90, 60], berenjena: [75, 90, 60], lechuga: [45, 60, 0], cebolla: [100, 130, 0],
  calabacin: [50, 60, 60], pepino: [55, 65, 40], judia: [60, 70, 30], zanahoria: [80, 110, 0], rabano: [25, 35, 0],
  espinaca: [40, 50, 0], guisante: [75, 95, 30], patata: [90, 120, 0], ajo: [210, 240, 0], melon: [90, 110, 30], maiz: [80, 100, 15]};
var p = String(v.f).split("-");
if (p.length !== 3) return "Elige una fecha.";
var x = C[v.c], y = +p[0], mo = +p[1] - 1, d = +p[2];
function f(n) { return new Date(y, mo, d + n).toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" }); }
var r = [["Empiezas a cosechar hacia el", f(x[0]), "texto"],
         ["Cosecha principal hasta el", f(x[1]), "texto"],
         ["Días hasta la primera cosecha", x[0], "int"]];
if (x[2]) r.push(["Si sigue dando, puedes cosechar hasta el", f(x[1] + x[2]), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada hortaliza tiene un ciclo aproximado desde que se siembra (o se trasplanta el plantel) hasta que da la primera cosecha. Sumamos esos días a la fecha que pones. En los cultivos que siguen produciendo, como el tomate o el calabacín, añadimos el periodo en que suelen seguir dando.</p>
<h2>Días que usamos</h2>
<ul>
<li>Desde el trasplante: tomate 70-90 días, pimiento y berenjena 75-90, lechuga 45-60, cebolla 100-130.</li>
<li>Desde la siembra: calabacín 50-60, pepino 55-65, judía verde 60-70, zanahoria 80-110, rábano 25-35, espinaca 40-50, guisante 75-95, melón y sandía 90-110, maíz dulce 80-100.</li>
<li>Desde la plantación: patata 90-120, ajo 210-240.</li>
</ul>
<h2>Ejemplo</h2>
<p>Si trasplantas las tomateras el 1 de mayo, empezarás a coger tomates hacia el <strong>10 de julio</strong>, y la cosecha fuerte seguirá hasta finales de julio y, si el tiempo acompaña, hasta septiembre.</p>
<p>Son plazos orientativos para un clima templado. El frío los alarga mucho y el calor los acorta; la variedad también cuenta: mira los días que indica el sobre de semillas, que es lo más fiable.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre siembra y trasplante?", "La siembra es poner la semilla. El trasplante es pasar al huerto el plantel ya nacido en semillero, que suele tener de 4 a 8 semanas. Si siembras tomates en semillero, suma ese tiempo."),
            ("¿Cómo sé si una hortaliza está lista?", "Por el tamaño y el color propios de la variedad: los tomates, al tomar color; los calabacines, antes de que pasen de 20 cm; las patatas, cuando la planta se seca."),
            ("¿Puedo escalonar la cosecha?", "Sí: siembra lechugas, rábanos o judías en tandas cada 2-3 semanas para tener cosecha seguida en lugar de todo a la vez."),
        ],
        "relacionadas": ["sumar-dias-fecha", "marco-plantacion", "rendimiento-cosecha-hectarea"],
    },
    {
        "slug": "pendiente-terreno-riego",
        "titulo": "Calculadora de bomba de riego: altura y potencia",
        "titulo_seo": "Potencia de la bomba de riego según el caudal, la altura y la distancia",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula la altura manométrica y la potencia de la bomba que necesitas para regar según el caudal, el desnivel, los metros de tubería y la presión.",
        "palabras": ["calcular bomba de riego", "potencia bomba agua altura", "altura manometrica calculo", "perdida de carga tuberia", "que bomba necesito para regar", "bomba pozo riego cv"],
        "intro": "Pon el caudal que quieres sacar, el desnivel desde el agua hasta el punto más alto, los metros y el diámetro interior de la tubería, y la presión que necesitan los goteros o aspersores.",
        "campos": [
            {"id": "q", "etiqueta": "Caudal necesario", "valor": 2000, "paso": "any", "min": 0, "unidad": "l/h"},
            {"id": "h", "etiqueta": "Desnivel desde el nivel del agua hasta el punto más alto", "valor": 15, "paso": "any", "unidad": "m"},
            {"id": "l", "etiqueta": "Longitud de la tubería", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "d", "etiqueta": "Diámetro interior de la tubería", "valor": 26, "paso": "any", "min": 0, "unidad": "mm", "ayuda": "Un tubo de polietileno de 32 mm tiene unos 26 mm por dentro; uno de 25 mm, unos 20 mm."},
            {"id": "p", "etiqueta": "Presión necesaria a la salida", "valor": 1.5, "paso": "any", "min": 0, "unidad": "bar", "ayuda": "Goteo: 1-1,5 bar. Aspersores: 2-3 bar."},
            {"id": "ef", "etiqueta": "Rendimiento de la bomba", "valor": 50, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.q > 0) || !(v.d > 0) || !(v.l >= 0)) return "Pon el caudal, la longitud y el diámetro de la tubería.";
var Q = v.q / 3600000, D = v.d / 1000;
var hf = 10.67 * v.l * Math.pow(Q, 1.852) / (Math.pow(140, 1.852) * Math.pow(D, 4.87)) * 1.1;
var hp = v.p * 10.2, H = v.h + hf + hp;
var vel = Q / (Math.PI * D * D / 4);
var kw = 1000 * 9.81 * Q * H / (v.ef / 100) / 1000;
return [["Altura manométrica total (m)", H, "num"],
        ["Pérdidas en la tubería y accesorios (m)", hf, "num"],
        ["Altura equivalente a la presión de salida (m)", hp, "num"],
        ["Potencia de la bomba (kW)", kw, "num"],
        ["Potencia de la bomba (CV)", kw / 0.7355, "num"],
        ["Velocidad del agua en la tubería (m/s)", vel, "num"],
        ["¿Tubería adecuada?", vel > 2 ? "Demasiado estrecha: usa un diámetro mayor" : vel > 1.5 ? "Justa: pierdes bastante presión" : "Sí", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La bomba tiene que subir el agua el desnivel del terreno, vencer el rozamiento en la tubería y dejar a la salida la presión que piden los goteros o aspersores. La suma, en metros de columna de agua, es la <strong>altura manométrica</strong>:</p>
<code class="formula">altura manométrica = desnivel + pérdidas de carga + presión de salida · 10,2</code>
<p>Las pérdidas en la tubería se calculan con la fórmula de Hazen-Williams para polietileno (C = 140), con un 10 % más por codos, llaves y filtros:</p>
<code class="formula">pérdidas (m) = 10,67 · L · Q<sup>1,852</sup> / (C<sup>1,852</sup> · D<sup>4,87</sup>) · 1,1 &nbsp;&nbsp; (Q en m³/s, D y L en metros)</code>
<p>Y la potencia que consume la bomba:</p>
<code class="formula">potencia (kW) = 9,81 · Q (m³/s) · altura (m) / rendimiento</code>
<h2>Ejemplo</h2>
<p>2.000 l/h con 15 m de desnivel, 100 m de tubo de 26 mm por dentro y goteo a 1,5 bar: unos 6 m de pérdidas y 15,3 m por la presión, en total unos <strong>36 m de altura manométrica</strong>. Con un rendimiento del 50 %, la bomba consume unos 0,4 kW (algo más de media CV).</p>
<h2>Cómo elegir la bomba</h2>
<p>Busca en la curva del fabricante un modelo que dé tu caudal a esa altura manométrica, con algo de margen. Si la velocidad del agua pasa de 1,5 m/s, una tubería más ancha reduce mucho las pérdidas. Las bombas de superficie no aspiran bien a más de 7-8 m de profundidad: para pozos más hondos hace falta una sumergible.</p>
""",
        "faq": [
            ("¿Qué es la altura manométrica?", "La altura total, en metros de agua, que tiene que vencer la bomba: el desnivel más las pérdidas por rozamiento más la presión de salida. Es el dato que aparece en las curvas de las bombas."),
            ("¿Cuántos metros son un bar?", "Un bar equivale a unos 10,2 metros de columna de agua. Por eso una bomba que da 30 m de altura deja unos 3 bar si no tiene que subir el agua."),
            ("¿Qué rendimiento pongo?", "Las bombas pequeñas de jardín rinden entre el 30 y el 50 %; las grandes de riego agrícola, entre el 60 y el 75 %. Si no lo sabes, deja el 50 %."),
        ],
        "relacionadas": ["goteo-tiempo-riego", "litros-por-minuto-caudal", "potencia-electrica-energia"],
    },
    {
        "slug": "produccion-huerto",
        "titulo": "Calculadora de producción de un huerto",
        "titulo_seo": "Cuánto produce un huerto: kilos de tomates, pimientos o patatas por metro cuadrado",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos dará tu huerto según los metros cuadrados y el cultivo, cuántas plantas caben y cuánto recogerás cada semana.",
        "palabras": ["produccion huerto", "cuanto produce una tomatera", "kilos por metro cuadrado huerto", "rendimiento huerto urbano", "cuantos metros de huerto para una familia", "cosecha huerto kilos"],
        "intro": "Pon los metros cuadrados que dedicas a un cultivo. Si tienes varios, calcula cada uno por separado y suma.",
        "campos": [
            {"id": "cul", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "tomate",
             "opciones": [("tomate", "Tomate"), ("pimiento", "Pimiento"), ("berenjena", "Berenjena"), ("calabacin", "Calabacín"), ("pepino", "Pepino"),
                          ("lechuga", "Lechuga"), ("judia", "Judía verde"), ("patata", "Patata"), ("cebolla", "Cebolla"), ("zanahoria", "Zanahoria"),
                          ("ajo", "Ajo"), ("fresa", "Fresa")]},
            {"id": "m2", "etiqueta": "Superficie del cultivo", "valor": 10, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "man", "etiqueta": "Cuidados y clima", "tipo": "opciones", "valor": "normal",
             "opciones": [("bajo", "Pocos cuidados o mal año"), ("normal", "Normales"), ("alto", "Muy buenos (riego, abono y sol)")]},
            {"id": "per", "etiqueta": "Personas en casa", "valor": 3, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.m2 > 0)) return "Pon los metros cuadrados del cultivo.";
if (!(v.per >= 1)) return "Pon cuántas personas sois en casa.";
var C = {tomate: [5, 2.5, 10], pimiento: [3, 3, 10], berenjena: [3, 2.5, 10], calabacin: [5, 1, 10], pepino: [5, 2, 8],
         lechuga: [3, 10, 2], judia: [1.5, 10, 6], patata: [3, 4, 1], cebolla: [3, 25, 1], zanahoria: [3, 60, 2],
         ajo: [1, 25, 1], fresa: [1, 6, 8]}[v.cul];
var f = {bajo: 0.6, normal: 1, alto: 1.4}[v.man];
var kg = C[0] * v.m2 * f, pl = C[1] * v.m2;
var r = [["Cosecha de la temporada (kg)", kg, "num"], ["Plantas que caben (aprox.)", pl, "int"],
         ["Kilos por persona", kg / v.per, "num"], ["Kilos por planta", kg / pl, "num"]];
if (C[2] > 1) r.splice(2, 0, ["Kilos por semana durante la cosecha (" + C[2] + " semanas)", kg / C[2], "num"]);
else r.splice(2, 0, ["Cosecha", "Se recoge de una vez; se guarda bien en un sitio fresco y seco.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica la superficie por un rendimiento medio de huerto familiar en kilos por metro cuadrado y temporada, y se ajusta según los cuidados (×0,6 con pocos cuidados, ×1,4 con muy buenos):</p>
<code class="formula">cosecha = m² · kg por m² · ajuste &nbsp;&nbsp; plantas = m² · plantas por m²</code>
<p>Rendimientos orientativos: tomate y calabacín, 5 kg/m²; pepino, 5; pimiento, berenjena, lechuga, patata, cebolla y zanahoria, 3; judía verde, 1,5; ajo y fresa, 1.</p>
<h2>Ejemplo</h2>
<p>10 m² de tomateras con cuidados normales: 10 · 5 = <strong>50 kg</strong> en la temporada, de unas 25 plantas. Repartidos en unas 10 semanas de recogida, son 5 kg a la semana.</p>
<h2>Cómo leer el resultado</h2>
<p>Son medias de huertos familiares: un huerto profesional con riego por goteo e invernadero da bastante más, y uno en sombra o con plagas, menos. Las verduras de recogida continua (tomate, pimiento, calabacín, judía) producen durante semanas; las de raíz y bulbo (patata, cebolla, ajo) se cosechan de una vez.</p>
""",
        "faq": [
            ("¿Cuántos kilos da una tomatera?", "Una tomatera bien cuidada da entre 2 y 4 kg en la temporada; las variedades de cherry, algo menos en peso pero muchos más frutos."),
            ("¿Cuántos metros de huerto necesita una familia?", "Para tener verdura fresca casi todo el verano, una familia de 3 o 4 personas suele apañarse con 30-50 m² bien aprovechados. Para autoabastecerse todo el año hacen falta 100 m² o más."),
            ("¿Cuántas plantas de calabacín pongo?", "Pocas: cada planta ocupa casi un metro cuadrado y da varios kilos. Para una familia, 2 o 3 plantas suelen bastar."),
        ],
        "relacionadas": ["marco-plantacion", "calendario-siembra-cosecha", "riego-jardin-litros", "rendimiento-cosecha-hectarea"],
    },
    {
        "slug": "colmena-miel",
        "titulo": "Calculadora de producción de miel por colmena",
        "titulo_seo": "Cuánta miel da una colmena: kilos, tarros e ingresos según el número de colmenas",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de miel y cuántos tarros sacarás según el número de colmenas y lo que da cada una, y cuánto puedes ganar al venderla.",
        "palabras": ["cuanta miel da una colmena", "produccion de miel por colmena", "kilos de miel por colmena", "rentabilidad colmenas", "apicultura ingresos", "tarros de miel"],
        "intro": "La media en España ronda los 11 kg de miel por colmena y año, pero varía mucho según la floración, la lluvia y el manejo. Si sabes lo que te dieron otros años, usa esa cifra.",
        "campos": [
            {"id": "n", "etiqueta": "Número de colmenas", "valor": 10, "paso": 1, "min": 0},
            {"id": "kg", "etiqueta": "Miel por colmena y año", "valor": 11, "paso": "any", "min": 0, "unidad": "kg",
             "ayuda": "Unos 8-12 kg en colmenas fijas de aficionado; 20 kg o más en trashumancia."},
            {"id": "tarro", "etiqueta": "Tamaño del tarro", "tipo": "opciones", "valor": "500",
             "opciones": [("250", "250 g"), ("500", "500 g"), ("1000", "1 kg")]},
            {"id": "precio", "etiqueta": "Precio de venta", "valor": 10, "paso": "any", "min": 0, "unidad": "€/kg"},
            {"id": "coste", "etiqueta": "Gastos por colmena y año", "valor": 40, "paso": "any", "min": 0, "unidad": "€",
             "ayuda": "Tratamientos contra la varroa, alimentación, cera, tarros, desplazamientos…"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas colmenas tienes.";
if (v.kg < 0 || v.precio < 0 || v.coste < 0) return "Los valores no pueden ser negativos.";
var tot = v.n * v.kg, ing = tot * v.precio, gas = v.n * v.coste;
return [["Miel al año (kg)", tot, "num"], ["Tarros", Math.floor(tot * 1000 / Number(v.tarro)), "int"],
        ["Ingresos por la venta", ing, "eur"], ["Gastos", gas, "eur"], ["Beneficio", ing - gas, "eur"],
        ["Beneficio por colmena", (ing - gas) / v.n, "eur"],
        ["Cera de opérculo (kg, aprox.)", tot * 0.015, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">miel = colmenas · kg por colmena &nbsp;&nbsp; beneficio = miel · precio − colmenas · gastos por colmena</code>
<p>La cera de los opérculos que se cortan al extraer la miel ronda el 1-2 % del peso de la miel; se toma un 1,5 %.</p>
<h2>De dónde sale la media</h2>
<p>Según los indicadores del sector apícola del Ministerio de Agricultura, Pesca y Alimentación (MAPA), en 2021 se produjeron en España 34 065 toneladas de miel con unos 3,05 millones de colmenas registradas: alrededor de <strong>11 kg por colmena</strong>. En 2024 la producción fue de 33 134 toneladas, tras dos años muy bajos por la sequía. Los apicultores profesionales que trasladan las colmenas a distintas floraciones sacan bastante más.</p>
<h2>Ejemplo</h2>
<p>10 colmenas a 11 kg son <strong>110 kg</strong> de miel, 220 tarros de medio kilo. Vendidos a 10 €/kg son 1100 €; con 40 € de gastos por colmena, quedan 700 € de beneficio.</p>
<h2>Ten en cuenta</h2>
<p>Hay que dejar a las abejas miel suficiente para el invierno. En España todas las colmenas tienen que estar inscritas en el registro de explotaciones ganaderas (REGA) de tu comunidad autónoma, y para vender miel hay que cumplir las normas de etiquetado y de sanidad.</p>
""",
        "faq": [
            ("¿Cuánta miel da una colmena al año?", "En España, de media, unos 11 kg, con años mucho peores en sequía. Una colmena fuerte en una buena zona puede dar 20-30 kg."),
            ("¿Cuántas colmenas puede tener un aficionado?", "Depende de la comunidad autónoma: muchas consideran autoconsumo hasta unas 15 colmenas, pero todas deben registrarse. Consulta las normas de tu comunidad."),
            ("¿Cuándo se cosecha la miel?", "Normalmente al final de las floraciones principales, de finales de primavera a final del verano, cuando la mayoría de los panales están operculados."),
        ],
        "relacionadas": ["gallinas-huevos", "rendimiento-cosecha-hectarea", "margen-beneficio"],
    },
    {
        "slug": "cal-suelo-ph",
        "titulo": "Calculadora de cal para subir el pH del suelo",
        "titulo_seo": "Cuánta cal echar para subir el pH del suelo del huerto o el jardín",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de caliza, dolomita o cal hacen falta para subir el pH de un suelo ácido según su textura, su materia orgánica y la superficie.",
        "palabras": ["cal para subir ph suelo", "encalado", "cuanta cal echar al huerto", "subir ph tierra", "caliza agricola dosis", "dolomita jardin", "suelo acido"],
        "intro": "Pon el pH que tiene tu suelo (con un análisis o un medidor) y el que quieres. La textura y la materia orgánica cambian mucho la dosis: un suelo arcilloso necesita bastante más cal que uno arenoso.",
        "campos": [
            {"id": "ph", "etiqueta": "pH actual del suelo", "valor": 5.5, "paso": "any", "min": 4.5, "max": 6.5},
            {"id": "obj", "etiqueta": "pH que quieres", "valor": 6.5, "paso": "any", "min": 4.5, "max": 6.5,
             "ayuda": "La mayoría de las hortalizas y el césped van bien entre 6 y 6,5."},
            {"id": "tex", "etiqueta": "Textura del suelo", "tipo": "opciones", "valor": "franco",
             "opciones": [("arena", "Arenoso (suelto, no hace bola)"), ("franco", "Franco (intermedio)"), ("arcilla", "Arcilloso (pegajoso, hace bola)")]},
            {"id": "mo", "etiqueta": "Color y materia orgánica", "tipo": "opciones", "valor": "clara",
             "opciones": [("clara", "Tierra clara, poca materia orgánica"), ("oscura", "Tierra oscura, mucha materia orgánica")]},
            {"id": "mat", "etiqueta": "Producto", "tipo": "opciones", "valor": "caliza",
             "opciones": [("caliza", "Caliza agrícola (carbonato cálcico)"), ("dolomita", "Dolomita (con magnesio)"), ("apagada", "Cal apagada (hidróxido cálcico)"), ("viva", "Cal viva (óxido cálcico)")]},
            {"id": "m2", "etiqueta": "Superficie", "valor": 100, "paso": "any", "min": 0, "unidad": "m²"},
        ],
        "calculo": r"""
if (!(v.ph >= 4.5 && v.ph <= 6.5) || !(v.obj >= 4.5 && v.obj <= 6.5)) return "Los pH tienen que estar entre 4,5 y 6,5 para este cálculo.";
if (v.obj <= v.ph) return "El pH que quieres tiene que ser mayor que el actual. Para bajarlo se usa azufre, no cal.";
if (!(v.m2 > 0)) return "Pon la superficie en metros cuadrados.";
var T = {clara: {arena: [4000, 3000, 2000, 500, 0], franco: [6000, 5000, 3000, 1000, 0], arcilla: [8000, 7000, 5000, 2000, 0]},
         oscura: {arena: [6000, 5000, 3000, 1000, 0], franco: [8000, 6000, 4000, 2000, 0], arcilla: [10000, 8000, 6000, 3000, 0]}}[v.mo][v.tex];
var N = function (p) { var i = Math.min(3, Math.floor((p - 4.5) / 0.5)), x = (p - 4.5 - 0.5 * i) / 0.5; return T[i] + (T[i + 1] - T[i]) * x; };
var kgha = (N(v.ph) - N(v.obj)) * 0.4536 / 0.4047;
var f = {caliza: 1, dolomita: 0.92, apagada: 0.74, viva: 0.56}[v.mat];
var gm2 = kgha * f / 10, tot = gm2 * v.m2 / 1000;
var r = [["Producto necesario (kg)", tot, "num"], ["Dosis (g por m²)", gm2, "int"], ["Dosis (kg por hectárea)", kgha * f, "int"],
         ["Equivalente en caliza (g por m²)", kgha / 10, "int"]];
if (kgha * f > 2000) r.push(["Consejo", "Es una dosis alta: repártela en dos aplicaciones, una este año y otra el siguiente.", "texto"]);
return r;
""",
        "explicacion": """
<h2>De dónde salen las cifras</h2>
<p>Se usa la tabla orientativa de la Extensión de la Universidad Estatal de Colorado («Changing Soil pH»), que da la caliza necesaria para llevar el suelo a pH 6,5 según el pH de partida, la textura y la materia orgánica. Por ejemplo, para un suelo franco claro: 6000 libras por acre desde pH 4,5, 5000 desde 5,0, 3000 desde 5,5 y 1000 desde 6,0. Entre esos puntos se interpola y se pasa a kilos por hectárea (1 lb/acre = 1,12 kg/ha):</p>
<code class="formula">caliza = dosis(pH actual) − dosis(pH deseado) &nbsp;&nbsp; producto = caliza · factor</code>
<p>Los factores para otros productos, por su poder neutralizante frente al carbonato cálcico, son 0,92 para la dolomita, 0,74 para la cal apagada y 0,56 para la cal viva.</p>
<h2>Ejemplo</h2>
<p>100 m² de suelo franco claro a pH 5,5 que quieres subir a 6,5 con caliza: 3000 lb/acre = 3363 kg/ha = 336 g/m², es decir, unos <strong>33,6 kg</strong> de caliza.</p>
<h2>Cómo aplicarla</h2>
<p>Esparce la cal en otoño o invierno, mézclala con los primeros 15-20 cm de tierra y riega. Tarda meses en hacer efecto, así que vuelve a medir el pH al año. La cal viva y la apagada actúan más deprisa, pero queman las plantas y la piel: no las eches con cultivos y usa guantes y gafas. Para una dosis exacta, lo mejor es un análisis de suelo con la necesidad de cal.</p>
""",
        "faq": [
            ("¿Cada cuánto hay que echar cal?", "Normalmente cada 3 o 4 años, cuando un análisis vuelva a dar el pH bajo. Echar cal de más puede subir el pH demasiado y bloquear nutrientes como el hierro."),
            ("¿Caliza o dolomita?", "La dolomita aporta además magnesio, útil si el análisis muestra que falta. Si no, la caliza agrícola es la opción normal y más barata."),
            ("¿Se puede echar cal y abono a la vez?", "Mejor no con abonos nitrogenados amoniacales ni con estiércol fresco, porque se pierde nitrógeno. Separa las aplicaciones unas semanas."),
        ],
        "relacionadas": ["abono-npk", "ph-concentracion", "compost-proporcion", "semillas-cesped"],
    },
    {
        "slug": "arboles-sombra-tiempo",
        "titulo": "Cuántos años tarda un árbol en dar sombra",
        "titulo_seo": "Cuánto tarda en crecer un árbol de sombra: años según la especie",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos años tardará un árbol en llegar a la altura que quieres para dar sombra según su especie, su tamaño al plantarlo y los cuidados.",
        "palabras": ["cuanto tarda en crecer un arbol", "arboles de sombra rapido crecimiento", "cuanto crece un arbol al año", "arbol que de sombra rapido", "crecimiento paulownia", "cuanto crece un platano de sombra"],
        "intro": "Elige la especie y pon la altura que tiene el árbol al plantarlo. Para sentarse debajo a la sombra, suele hacer falta un árbol de al menos 4 o 5 metros.",
        "campos": [
            {"id": "esp", "etiqueta": "Especie", "tipo": "opciones", "valor": "platano",
             "opciones": [("paulownia", "Paulownia (muy rápido, 1,5 m/año)"), ("chopo", "Chopo o álamo (1 m/año)"), ("platano", "Plátano de sombra (60 cm/año)"),
                          ("morera", "Morera sin fruto (60 cm/año)"), ("acacia", "Falsa acacia o mimosa (60 cm/año)"), ("fresno", "Fresno (50 cm/año)"),
                          ("tilo", "Tilo o almez (40 cm/año)"), ("roble", "Roble (30 cm/año)"), ("olivo", "Olivo, encina o algarrobo (20 cm/año)"), ("otro", "Otra (pongo yo el crecimiento)")]},
            {"id": "crec", "etiqueta": "Crecimiento al año", "valor": 50, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"esp": {"paulownia": None, "chopo": None, "platano": None, "morera": None, "acacia": None, "fresno": None, "tilo": None, "roble": None, "olivo": None}}},
            {"id": "ini", "etiqueta": "Altura al plantarlo", "valor": 2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "obj", "etiqueta": "Altura que quieres", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "cond", "etiqueta": "Condiciones", "tipo": "opciones", "valor": "normal",
             "opciones": [("malas", "Secano, suelo pobre o mucho viento"), ("normal", "Normales"), ("buenas", "Riego, buen suelo y sol")]},
        ],
        "calculo": r"""
var c = {paulownia: 150, chopo: 100, platano: 60, morera: 60, acacia: 60, fresno: 50, tilo: 40, roble: 30, olivo: 20}[v.esp];
if (v.esp === "otro") c = v.crec;
if (!(c > 0)) return "Pon cuánto crece al año en centímetros.";
if (v.ini < 0 || !(v.obj > 0)) return "Pon las alturas en metros.";
c = c * {malas: 0.6, normal: 1, buenas: 1.3}[v.cond] / 100;
if (v.obj <= v.ini) return "El árbol ya tiene esa altura o más.";
var anios = (v.obj - v.ini) / c;
return [["Años para llegar a esa altura", anios, "anios"], ["Crecimiento al año (m)", c, "num"],
        ["Altura en 5 años (m)", v.ini + 5 * c, "num"], ["Altura en 10 años (m)", v.ini + 10 * c, "num"],
        ["Diámetro de copa a esa altura (m, aprox.)", v.obj * 0.6, "num"],
        ["Sombra a mediodía en verano (m², aprox.)", Math.PI * Math.pow(v.obj * 0.3, 2), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">años = (altura deseada − altura al plantar) / crecimiento al año</code>
<p>El crecimiento anual es una media orientativa de los primeros años, que son los de crecimiento más rápido, y se ajusta según las condiciones (×0,6 en secano o suelo pobre, ×1,3 con riego y buen suelo). La copa se estima en un 60 % de la altura, típico de un árbol joven de sombra, y la sombra de mediodía en verano, con el sol casi encima, como el círculo de la copa.</p>
<h2>Ejemplo</h2>
<p>Un plátano de sombra de 2 m que quieres que llegue a 5 m, con condiciones normales: (5 − 2) / 0,6 = <strong>5 años</strong>. Tendrá una copa de unos 3 m de diámetro y dará unos 7 m² de sombra a mediodía.</p>
<h2>Cómo leer el resultado</h2>
<p>Es una aproximación: cada ejemplar, el clima, el riego y la poda cambian mucho el crecimiento, y los árboles crecen más despacio a medida que se hacen mayores. Los de crecimiento muy rápido, como la paulownia o el chopo, suelen tener la madera más frágil y vivir menos; los lentos, como la encina, dan una sombra más duradera.</p>
""",
        "faq": [
            ("¿Qué árbol da sombra más rápido?", "La paulownia y el chopo son de los más rápidos, con más de un metro al año en buenas condiciones. El plátano de sombra, la morera sin fruto y la falsa acacia son opciones rápidas y más resistentes en ciudad."),
            ("¿A qué distancia de la casa se planta un árbol de sombra?", "Como norma general, a una distancia de al menos la mitad del diámetro de la copa adulta, y más lejos en especies con raíces agresivas como el chopo o el sauce, que pueden dañar cimientos y tuberías."),
            ("¿Conviene plantar un árbol grande para ganar tiempo?", "Ayuda, pero un árbol joven y pequeño arraiga mejor y a menudo alcanza al grande en pocos años. Si lo compras grande, riégalo bien los dos primeros veranos."),
        ],
        "relacionadas": ["marco-plantacion", "riego-jardin-litros", "goteo-tiempo-riego"],
    },
    {
        "slug": "potencia-motosierra-cortacesped",
        "titulo": "Consumo de gasolina de un cortacésped, desbrozadora o motosierra",
        "titulo_seo": "Cuánta gasolina gasta un cortacésped o una motosierra por hora",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos litros de gasolina por hora gasta un cortacésped, una desbrozadora o una motosierra según su potencia, cuánto cuesta y el aceite de la mezcla.",
        "palabras": ["consumo cortacesped", "cuanta gasolina gasta una motosierra", "consumo desbrozadora litros hora", "mezcla 2 tiempos 50 1", "coste cortar cesped gasolina", "litros por hora motosierra"],
        "intro": "Busca la potencia del motor en la ficha o la placa de la máquina (en kW o en CV). La carga es cuánto se esfuerza el motor: cortar hierba normal es una carga media.",
        "campos": [
            {"id": "maq", "etiqueta": "Máquina", "tipo": "opciones", "valor": "cesped",
             "opciones": [("cesped", "Cortacésped (motor de 4 tiempos)"), ("tractor", "Tractor cortacésped (4 tiempos)"), ("desbro", "Desbrozadora (2 tiempos)"),
                          ("moto", "Motosierra (2 tiempos)"), ("setos", "Cortasetos o sopladora (2 tiempos)")]},
            {"id": "pot", "etiqueta": "Potencia del motor", "valor": 2.6, "paso": "any", "min": 0},
            {"id": "uni", "etiqueta": "Unidad de la potencia", "tipo": "opciones", "valor": "kw",
             "opciones": [("kw", "kW"), ("cv", "CV")]},
            {"id": "carga", "etiqueta": "Carga del motor", "valor": 60, "paso": 5, "min": 10, "max": 100, "unidad": "%",
             "ayuda": "Hierba corta: 40-50 %. Hierba alta o madera gruesa: 70-90 %."},
            {"id": "h", "etiqueta": "Horas de trabajo", "valor": 2, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "precio", "etiqueta": "Precio de la gasolina", "valor": 1.55, "paso": "any", "min": 0, "unidad": "€/L"},
            {"id": "mez", "etiqueta": "Proporción de la mezcla", "valor": 50, "paso": 1, "min": 10, "unidad": ":1",
             "ayuda": "Lo indica el fabricante: 50:1 es lo más habitual.",
             "segun": {"maq": {"cesped": None, "tractor": None}}},
        ],
        "calculo": r"""
if (!(v.pot > 0)) return "Pon la potencia del motor.";
if (!(v.carga > 0 && v.carga <= 100)) return "La carga tiene que estar entre 10 y 100 %.";
if (v.h < 0 || v.precio < 0) return "Las horas y el precio no pueden ser negativos.";
var kw = v.uni === "cv" ? v.pot * 0.7355 : v.pot;
var dos = v.maq === "desbro" || v.maq === "moto" || v.maq === "setos";
var cons = kw * v.carga / 100 * (dos ? 0.55 : 0.40) / 0.745;
var lit = cons * v.h;
var r = [["Consumo (litros por hora)", cons, "num"], ["Gasolina para el trabajo (L)", lit, "num"],
         ["Coste de la gasolina", lit * v.precio, "eur"], ["Coste por hora", cons * v.precio, "eur"]];
if (dos) { if (!(v.mez > 0)) return "Pon la proporción de la mezcla."; r.push(["Aceite de 2 tiempos para esa gasolina (ml)", lit * 1000 / v.mez, "int"], ["Aceite por cada 5 L de gasolina (ml)", 5000 / v.mez, "int"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El consumo de un motor de gasolina se estima con su consumo específico: los gramos de gasolina que quema por cada kilovatio y hora de trabajo. En motores pequeños ronda los 400 g/kWh en los de 4 tiempos y los 550 g/kWh en los de 2 tiempos, que son menos eficientes. La gasolina pesa unos 0,745 kg por litro:</p>
<code class="formula">litros por hora = kW · carga · consumo específico (kg/kWh) / 0,745</code>
<p>Si la potencia está en CV, se pasa a kW multiplicando por 0,7355. En los motores de 2 tiempos, el aceite de la mezcla es la gasolina dividida por la proporción: a 50:1, 100 ml por cada 5 litros.</p>
<h2>Ejemplo</h2>
<p>Un cortacésped de 2,6 kW al 60 % de carga: 2,6 · 0,6 · 0,40 / 0,745 = <strong>0,84 L/h</strong>. En 2 horas gasta 1,7 L, unos 2,60 € a 1,55 €/L.</p>
<h2>Cómo leer el resultado</h2>
<p>Es una estimación: el consumo real depende del estado del motor, del filtro del aire y de cómo se trabaje. Si la máquina tiene ficha de consumo del fabricante, usa esa cifra. Usa gasolina fresca (en los 2 tiempos, mezclada hace menos de un mes) y nunca rellenes el depósito con el motor caliente.</p>
""",
        "faq": [
            ("¿Cuánta gasolina gasta un cortacésped por hora?", "Un cortacésped doméstico de 2-3 kW gasta entre 0,5 y 1 litro por hora. Un tractor cortacésped, de 1,5 a 3 litros."),
            ("¿Cómo se hace la mezcla 50:1?", "Añade 20 ml de aceite de 2 tiempos por cada litro de gasolina: 100 ml en 5 litros. Mézclalo en un bidón aparte, nunca directamente en el depósito."),
            ("¿Se puede usar gasolina de 95 o de 98?", "La mayoría de las máquinas de jardín funcionan con gasolina sin plomo de 95. Mira el manual: algunos fabricantes recomiendan gasolina de alquilato, que contamina menos y aguanta más tiempo sin estropearse."),
        ],
        "relacionadas": ["litros-gasolina-por-euros", "consumo-combustible", "semillas-cesped", "lena-estereo-kilos"],
    },
]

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
{
        "slug": "estiercol-dosis",
        "titulo": "Calculadora de estiércol y compost por metro cuadrado",
        "titulo_seo": "Cuánto estiércol o compost echar por m² en el huerto",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de estiércol, gallinaza, compost o humus de lombriz necesita tu huerto según los metros cuadrados y cuántos sacos son.",
        "palabras": ["cuanto estiercol por metro cuadrado", "dosis de compost huerto", "kilos de estiercol por m2", "gallinaza dosis", "humus de lombriz cantidad", "abonar huerto estiercol"],
        "intro": "Pon la superficie, el tipo de abono orgánico y lo exigente que es el cultivo. Usa siempre estiércol bien maduro o compostado, nunca fresco.",
        "campos": [
            {"id": "sup", "etiqueta": "Superficie a abonar", "valor": 20, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "tipo", "etiqueta": "Abono orgánico", "tipo": "opciones", "valor": "vaca",
             "opciones": [("vaca", "Estiércol de vaca maduro"), ("caballo", "Estiércol de caballo maduro"), ("oveja", "Estiércol de oveja o cabra"),
                          ("gallina", "Gallinaza (estiércol de gallina) seca"), ("compost", "Compost"), ("humus", "Humus de lombriz")]},
            {"id": "nivel", "etiqueta": "Necesidad del cultivo", "tipo": "opciones", "valor": "normal",
             "opciones": [("bajo", "Poca (lechuga, legumbres, aromáticas, mantenimiento)"), ("normal", "Normal (la mayoría de hortalizas)"),
                          ("alto", "Mucha (tomate, calabaza, patata, maíz o suelo muy pobre)")]},
            {"id": "saco", "etiqueta": "Peso de cada saco", "valor": 25, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.sup > 0)) return "Pon la superficie que quieres abonar.";
if (!(v.saco > 0)) return "Pon el peso de cada saco.";
var d = { vaca: [4, 0.70, 0.5], caballo: [4, 0.60, 0.6], oveja: [3, 0.65, 0.8], gallina: [0.8, 0.50, 3], compost: [3, 0.55, 1], humus: [1.5, 0.60, 1.5] }[v.tipo];
var f = { bajo: 0.6, normal: 1, alto: 1.5 }[v.nivel];
var dosis = d[0] * f, kg = dosis * v.sup, litros = kg / d[1], n = kg * d[2] / 100 * 1000;
return [["Abono necesario (kg)", kg, "num"], ["Dosis por metro cuadrado (kg/m²)", dosis, "num"],
        ["Sacos de " + v.saco.toLocaleString("es-ES") + " kg", Math.ceil(kg / v.saco), "int"],
        ["Volumen aproximado (litros)", litros, "int"], ["Carretillas de 80 litros", litros / 80, "num"],
        ["Nitrógeno aportado (g por m²)", n / v.sup, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada abono orgánico tiene una dosis habitual por metro cuadrado y año, según lo concentrado que esté. La calculadora parte de estas dosis para un cultivo de necesidad normal:</p>
<ul>
<li>Estiércol de vaca o de caballo maduro: unos <strong>4 kg/m²</strong> (0,5-0,6 % de nitrógeno).</li>
<li>Estiércol de oveja o cabra: unos <strong>3 kg/m²</strong> (alrededor del 0,8 % de nitrógeno).</li>
<li>Gallinaza seca: unos <strong>0,8 kg/m²</strong>; es mucho más fuerte (cerca del 3 % de nitrógeno) y quema las raíces si se pasa.</li>
<li>Compost: unos <strong>3 kg/m²</strong>. Humus de lombriz: unos <strong>1,5 kg/m²</strong>.</li>
</ul>
<p>Para cultivos poco exigentes se usa un 60 % de esa dosis y para los muy exigentes o un suelo pobre, un 50 % más.</p>
<code class="formula">kilos = dosis (kg/m²) · factor del cultivo · superficie</code>
<p>El volumen sale de la densidad aproximada de cada abono (entre 500 y 700 kg por metro cúbico) y el nitrógeno, de su riqueza media. Son valores orientativos: la composición real depende del animal, de la cama y de lo maduro que esté.</p>
<h2>Ejemplo</h2>
<p>Un huerto de 20 m² con estiércol de vaca y hortalizas normales: 4 · 20 = <strong>80 kg</strong>, es decir, 4 sacos de 25 kg o unos 114 litros, que aportan unos 20 g de nitrógeno por metro cuadrado.</p>
""",
        "faq": [
            ("¿Cuándo se echa el estiércol?", "Lo ideal es repartirlo y enterrarlo superficialmente uno o dos meses antes de plantar, normalmente a finales de invierno o en otoño. El compost maduro y el humus se pueden echar justo antes de plantar."),
            ("¿Se puede usar estiércol fresco?", "No conviene: puede quemar las raíces, trae semillas de malas hierbas y microbios, y huele. Déjalo madurar o compostar varios meses antes de usarlo en el huerto."),
            ("¿Por qué hay que echar tan poca gallinaza?", "Porque es varias veces más rica en nitrógeno que el estiércol de vaca. Una dosis alta quema las plantas y saliniza el suelo."),
        ],
        "relacionadas": ["abono-npk", "compost-proporcion", "produccion-huerto", "cal-suelo-ph"],
    },
    {
        "slug": "pluviometria-aspersion",
        "titulo": "Calculadora de pluviometría de un riego por aspersión",
        "titulo_seo": "Pluviometría de aspersores: litros por m² y hora y tiempo de riego",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos litros por metro cuadrado y hora (mm/h) echa un riego por aspersión y cuántos minutos regar para dar la dosis que necesita el césped.",
        "palabras": ["pluviometria aspersores", "litros por m2 hora aspersion", "mm por hora aspersor", "tiempo de riego aspersores", "caudal aspersor", "cuanto regar con aspersores"],
        "intro": "Pon el caudal de cada aspersor (viene en la ficha o en la tabla de boquillas), cuántos riegan a la vez y la superficie que cubren, o la distancia entre ellos.",
        "campos": [
            {"id": "q", "etiqueta": "Caudal de cada aspersor", "valor": 600, "paso": "any", "min": 0},
            {"id": "uq", "etiqueta": "Unidad del caudal", "tipo": "opciones", "valor": "lh",
             "opciones": [("lh", "Litros por hora (L/h)"), ("lm", "Litros por minuto (L/min)"), ("m3", "Metros cúbicos por hora (m³/h)")]},
            {"id": "como", "etiqueta": "¿Cómo indicas la zona?", "tipo": "opciones", "valor": "sup",
             "opciones": [("sup", "Superficie total regada"), ("marco", "Distancia entre aspersores")]},
            {"id": "n", "etiqueta": "Aspersores que riegan a la vez", "valor": 4, "paso": 1, "min": 1,
             "segun": {"como": {"marco": None}}},
            {"id": "area", "etiqueta": "Superficie regada", "valor": 100, "paso": "any", "min": 0, "unidad": "m²",
             "segun": {"como": {"marco": None}}},
            {"id": "ea", "etiqueta": "Distancia entre aspersores de una línea", "valor": 5, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"como": {"sup": None}}},
            {"id": "ef", "etiqueta": "Distancia entre líneas de aspersores", "valor": 5, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"como": {"sup": None}}},
            {"id": "dosis", "etiqueta": "Agua que quieres dar en cada riego", "valor": 5, "paso": "any", "min": 0, "unidad": "L/m²",
             "ayuda": "Un césped en verano necesita unos 4-6 L/m² al día."},
        ],
        "calculo": r"""
var q = v.q * { lh: 1, lm: 60, m3: 1000 }[v.uq];
if (!(q > 0)) return "Pon el caudal de cada aspersor.";
var total, area;
if (v.como === "sup") {
  if (!(v.n >= 1) || !(v.area > 0)) return "Pon el número de aspersores y la superficie regada.";
  total = q * v.n; area = v.area;
} else {
  if (!(v.ea > 0) || !(v.ef > 0)) return "Pon las dos distancias entre aspersores.";
  total = q; area = v.ea * v.ef;
}
var p = total / area;
if (!(v.dosis >= 0)) return "La dosis no puede ser negativa.";
var min = v.dosis / p * 60;
var r = [["Pluviometría (L/m² por hora = mm/h)", p, "num"], ["Minutos de riego para la dosis", min, "num"],
         ["Caudal total (L/h)", total, "int"]];
if (v.como === "sup") r.push(["Agua gastada en cada riego (L)", v.dosis * area, "int"]);
else r.push(["Superficie que cubre cada aspersor (m²)", area, "num"]);
r.push(["Valoración", p > 25 ? "Alta: en suelos arcillosos o en pendiente el agua puede encharcar o escurrir. Mejor riega en dos tandas." : p < 8 ? "Baja, típica de difusores rotativos o aspersores de largo alcance: riegos largos." : "Normal para un césped o un jardín.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Qué es la pluviometría</h2>
<p>Es la cantidad de agua que cae sobre el terreno por unidad de superficie y de tiempo. Se mide en <strong>litros por metro cuadrado y hora</strong>, que es lo mismo que milímetros por hora (1 L/m² = 1 mm de lámina de agua).</p>
<code class="formula">pluviometría (mm/h) = caudal total (L/h) / superficie regada (m²)</code>
<p>Si indicas la distancia entre aspersores, cada aspersor de círculo completo reparte su caudal en un rectángulo de «distancia en la línea × distancia entre líneas». Con aspersores sectoriales (medio círculo o un cuarto), usa la superficie total y suma los caudales reales de cada uno.</p>
<code class="formula">minutos de riego = dosis (L/m²) / pluviometría (mm/h) · 60</code>
<h2>Ejemplo</h2>
<p>Cuatro aspersores de 600 L/h que riegan 100 m² dan 2400 / 100 = <strong>24 mm/h</strong>. Para dar 5 L/m² hay que regar 5 / 24 · 60 = <strong>12,5 minutos</strong>, y se gastan 500 litros.</p>
<h2>Cómo leer el resultado</h2>
<p>Una pluviometría por encima de lo que el suelo puede absorber (unos 10-15 mm/h en suelos arcillosos, más de 25 en arenosos) hace que el agua escurra. En ese caso es mejor regar en dos tandas cortas separadas media hora.</p>
""",
        "faq": [
            ("¿Cómo mido la pluviometría real de mis aspersores?", "Reparte varios vasos de paredes rectas por la zona, riega 15 minutos y mide la altura de agua en milímetros. Multiplica la media por 4 y tendrás los mm/h reales."),
            ("¿Se pueden mezclar difusores y aspersores en el mismo sector?", "No es recomendable: los difusores echan 30-50 mm/h y los aspersores rotativos 10-15 mm/h. La zona de los difusores acabaría encharcada o la de los aspersores, seca."),
            ("¿Cuánta agua necesita un césped?", "En verano, de 4 a 6 litros por metro cuadrado al día en climas cálidos, y bastante menos en primavera y otoño. Es mejor regar menos días y más profundo que poco todos los días."),
        ],
        "relacionadas": ["riego-jardin-litros", "goteo-tiempo-riego", "semillas-cesped", "deposito-agua-lluvia"],
    },
    {
        "slug": "plantas-seto-metro",
        "titulo": "Calculadora de plantas para un seto",
        "titulo_seo": "Cuántas plantas de seto necesito por metro",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas plantas necesitas para un seto según los metros, la especie (aligustre, boj, ciprés, laurel, photinia, tuya) y si lo plantas en una o dos filas.",
        "palabras": ["cuantas plantas para un seto", "plantas de seto por metro", "distancia plantacion seto", "seto aligustre por metro", "cipres leylandii distancia", "seto doble fila tresbolillo"],
        "intro": "Pon los metros de seto y la especie. Si ya sabes a qué distancia vas a plantar, elige «Otra distancia».",
        "campos": [
            {"id": "l", "etiqueta": "Longitud del seto", "valor": 20, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "esp", "etiqueta": "Planta", "tipo": "opciones", "valor": "35",
             "opciones": [("25", "Boj (25 cm)"), ("35", "Aligustre (35 cm)"), ("40", "Tuya (40 cm)"), ("50", "Photinia o laurel (50 cm)"),
                          ("60", "Pittosporum o eleagnus (60 cm)"), ("70", "Ciprés leylandii (70 cm)"), ("otra", "Otra distancia")]},
            {"id": "d", "etiqueta": "Distancia entre plantas", "valor": 50, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"esp": {"25": None, "35": None, "40": None, "50": None, "60": None, "70": None}}},
            {"id": "filas", "etiqueta": "Filas", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Una fila"), ("2", "Dos filas al tresbolillo (seto más denso)")]},
            {"id": "precio", "etiqueta": "Precio de cada planta", "valor": 3, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var d = v.esp === "otra" ? v.d : Number(v.esp);
if (!(v.l > 0)) return "Pon la longitud del seto.";
if (!(d > 0)) return "Pon la distancia entre plantas.";
var filas = Number(v.filas);
var porFila = Math.ceil(v.l * 100 / d - 1e-9);
var total = porFila * filas;
return [["Plantas necesarias", total, "int"], ["Plantas por fila", porFila, "int"],
        ["Distancia entre plantas (cm)", d, "num"], ["Plantas por metro de seto", total / v.l, "num"],
        ["Coste de las plantas", total * v.precio, "eur"],
        ["Separación entre las dos filas", filas === 2 ? Math.round(d * 0.87) + " cm, con las plantas de una fila frente a los huecos de la otra" : "No aplica", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las plantas se reparten a lo largo del seto con la distancia recomendada para cada especie, dejando media distancia libre en cada extremo:</p>
<code class="formula">plantas por fila = longitud (cm) / distancia entre plantas (cm), redondeado hacia arriba</code>
<p>En un seto de dos filas al tresbolillo, cada fila lleva las mismas plantas, pero desplazadas media distancia, de modo que cada planta queda frente al hueco de la otra fila. La separación entre filas que da la calculadora (0,87 veces la distancia) forma triángulos equiláteros.</p>
<h2>Distancias habituales</h2>
<ul>
<li>Boj: 20-30 cm (unas 4 plantas por metro).</li>
<li>Aligustre: 30-40 cm (unas 3 por metro).</li>
<li>Tuya: 40-50 cm. Photinia y laurel: 50-60 cm.</li>
<li>Ciprés leylandii: 60-80 cm; crece muy deprisa y conviene no plantarlo más junto.</li>
</ul>
<p>Plantar más junto cierra antes el seto, pero cuesta más y las plantas compiten por el agua y la luz.</p>
<h2>Ejemplo</h2>
<p>Un seto de aligustre de 20 m a 35 cm: 2000 / 35 = 57,1, es decir, <strong>58 plantas</strong>. A 3 € cada una, 174 €.</p>
""",
        "faq": [
            ("¿Cuándo se planta un seto?", "En otoño o a finales de invierno, fuera de las heladas fuertes. Las plantas en maceta se pueden plantar casi todo el año si se riegan bien en verano."),
            ("¿Merece la pena hacer el seto en dos filas?", "Para un seto muy tupido o de más de 1,5 m de ancho, sí. Para un seto normal de jardín, una fila bien podada suele bastar."),
            ("¿Qué seto crece más rápido?", "El ciprés leylandii puede crecer más de 50 cm al año. El aligustre y la photinia crecen rápido; el boj y el tejo, despacio."),
        ],
        "relacionadas": ["marco-plantacion", "vallado-finca", "goteo-tiempo-riego", "arboles-sombra-tiempo"],
    },
    {
        "slug": "acolchado-mulching-volumen",
        "titulo": "Calculadora de acolchado (mulching): corteza, astilla o grava",
        "titulo_seo": "Cuánta corteza de pino o acolchado necesito: m³ y sacos",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos metros cúbicos, litros y sacos de corteza de pino, astilla, paja, grava o picón necesitas para acolchar una superficie con un grosor dado.",
        "palabras": ["cuanta corteza de pino necesito", "mulching calcular", "acolchado jardin sacos", "metros cubicos corteza", "grava decorativa cuanta necesito", "espesor acolchado"],
        "intro": "Pon la superficie, el grosor de la capa y el material. Para frenar las malas hierbas, la capa tiene que tener al menos 5 cm.",
        "campos": [
            {"id": "sup", "etiqueta": "Superficie a cubrir", "valor": 10, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "esp", "etiqueta": "Grosor de la capa", "valor": 7, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "mat", "etiqueta": "Material", "tipo": "opciones", "valor": "corteza",
             "opciones": [("corteza", "Corteza de pino"), ("astilla", "Astilla o restos de poda triturados"), ("paja", "Paja"),
                          ("compost", "Compost"), ("picon", "Picón o grava volcánica"), ("grava", "Grava o canto rodado")]},
            {"id": "saco", "etiqueta": "Tamaño del saco", "valor": 50, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "precio", "etiqueta": "Precio de cada saco", "valor": 6, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.sup > 0)) return "Pon la superficie a cubrir.";
if (!(v.esp > 0)) return "Pon el grosor de la capa.";
if (!(v.saco > 0)) return "Pon el tamaño del saco.";
var dens = { corteza: 300, astilla: 350, paja: 100, compost: 550, picon: 900, grava: 1600 }[v.mat];
var m3 = v.sup * v.esp / 100, l = m3 * 1000, sacos = Math.ceil(l / v.saco - 1e-9), sacosM = Math.ceil(l * 1.1 / v.saco - 1e-9);
return [["Volumen necesario (m³)", m3, "num"], ["Litros", l, "int"], ["Sacos de " + v.saco.toLocaleString("es-ES") + " L", sacos, "int"],
        ["Sacos con un 10 % de margen", sacosM, "int"], ["Coste (con margen)", sacosM * v.precio, "eur"],
        ["Peso aproximado (kg)", m3 * dens, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El volumen de acolchado es la superficie por el grosor de la capa (pasado a metros):</p>
<code class="formula">volumen (m³) = superficie (m²) · grosor (cm) / 100</code>
<p>Un metro cúbico son 1000 litros, así que el número de sacos es el volumen en litros dividido por el tamaño del saco. Los materiales orgánicos se asientan y se van descomponiendo, por eso la calculadora da también la cifra con un 10 % de margen.</p>
<p>El peso sale de una densidad aproximada: unos 300 kg/m³ la corteza de pino, 350 la astilla, 100 la paja, 550 el compost, 900 el picón y 1600 la grava.</p>
<h2>Grosores recomendados</h2>
<ul>
<li>Corteza, astilla y paja: <strong>5-10 cm</strong> para frenar las malas hierbas y guardar humedad.</li>
<li>Compost como acolchado: 3-5 cm.</li>
<li>Grava y picón decorativos: 4-6 cm, sobre una malla antihierbas.</li>
</ul>
<h2>Ejemplo</h2>
<p>10 m² con 7 cm de corteza: 10 · 7 / 100 = <strong>0,7 m³</strong>, es decir, 700 litros o 14 sacos de 50 L (16 con margen). Pesa unos 210 kg.</p>
""",
        "faq": [
            ("¿Cada cuánto hay que reponer la corteza de pino?", "Se descompone poco a poco y pierde color: normalmente hay que añadir una capa de 2-3 cm cada uno o dos años."),
            ("¿Hace falta poner malla antihierbas?", "Bajo la grava, sí, para que no se mezcle con la tierra. Bajo la corteza o la astilla es opcional: una capa gruesa ya frena casi todas las hierbas y deja que la materia orgánica llegue al suelo."),
            ("¿Cuántos sacos hay en un metro cúbico?", "1000 litros: 20 sacos de 50 L, 14 de 70 L o 25 de 40 L."),
        ],
        "relacionadas": ["tierra-macetas-litros", "compost-proporcion", "riego-jardin-litros"],
    },
    {
        "slug": "heno-pacas-animales",
        "titulo": "Calculadora de pacas de heno para el invierno",
        "titulo_seo": "Cuántas pacas de heno necesito para el invierno",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos y pacas de heno necesitan tus caballos, vacas, ovejas, cabras o burros para pasar el invierno, según su peso y los días.",
        "palabras": ["cuantas pacas de heno necesito", "heno caballo al dia", "consumo heno vaca", "pacas de heno invierno", "cuanto heno come una oveja", "kilos de heno por animal"],
        "intro": "Pon la especie, cuántos animales tienes, su peso medio y los días que comerán sobre todo heno (sin pasto).",
        "campos": [
            {"id": "esp", "etiqueta": "Animal", "tipo": "opciones", "valor": "caballo",
             "opciones": [("caballo", "Caballo o poni"), ("burro", "Burro"), ("vaca", "Vaca"), ("oveja", "Oveja"), ("cabra", "Cabra")]},
            {"id": "n", "etiqueta": "Número de animales", "valor": 2, "paso": 1, "min": 1},
            {"id": "peso", "etiqueta": "Peso medio de cada animal", "valor": 500, "paso": "any", "min": 0, "unidad": "kg",
             "ayuda": "Orientativo: caballo 450-550 kg, poni 250, burro 200, vaca 500-650, oveja 60-80, cabra 50-70."},
            {"id": "dias", "etiqueta": "Días que comerán heno", "valor": 120, "paso": 1, "min": 1},
            {"id": "paca", "etiqueta": "Tipo de paca", "tipo": "opciones", "valor": "22",
             "opciones": [("22", "Paca pequeña (unos 22 kg)"), ("300", "Rotopaca redonda (unos 300 kg)"), ("400", "Paca grande prismática (unos 400 kg)"), ("otra", "Otro peso")]},
            {"id": "kgp", "etiqueta": "Peso de cada paca", "valor": 25, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"paca": {"22": None, "300": None, "400": None}}},
            {"id": "perd", "etiqueta": "Desperdicio", "valor": 15, "paso": 1, "min": 0, "max": 50, "unidad": "%",
             "ayuda": "Heno pisado o rechazado: 10-15 % en comedero, más si se echa en el suelo."},
        ],
        "calculo": r"""
var pct = { caballo: 2, burro: 1.75, vaca: 2.5, oveja: 3, cabra: 3 }[v.esp];
var kgp = v.paca === "otra" ? v.kgp : Number(v.paca);
if (!(v.n >= 1) || !(v.peso > 0) || !(v.dias >= 1)) return "Pon el número de animales, su peso y los días.";
if (!(kgp > 0)) return "Pon el peso de cada paca.";
if (!(v.perd >= 0 && v.perd < 100)) return "El desperdicio tiene que estar entre 0 y 99 %.";
var dia = v.peso * pct / 100, total = dia * v.n * v.dias / (1 - v.perd / 100);
return [["Pacas necesarias", Math.ceil(total / kgp - 1e-9), "int"], ["Heno total con desperdicio (kg)", total, "int"],
        ["Heno por animal y día (kg)", dia, "num"], ["Heno al día para todos (kg)", dia * v.n, "num"],
        ["Toneladas", total / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los herbívoros comen cada día una cantidad de forraje proporcional a su peso. Cuando el heno es casi su única comida, se suele calcular así:</p>
<ul>
<li>Caballos y ponis: un <strong>2 %</strong> de su peso al día (10 kg para un caballo de 500 kg).</li>
<li>Burros: un 1,75 %, porque aprovechan mejor la fibra y engordan con facilidad.</li>
<li>Vacas: un 2,5 %.</li>
<li>Ovejas y cabras: un 3 %.</li>
</ul>
<code class="formula">heno total = peso · % diario · animales · días / (1 − desperdicio)</code>
<p>El desperdicio cubre el heno que se pisa, se moja o los animales rechazan. Después se divide por el peso de la paca y se redondea hacia arriba.</p>
<h2>Ejemplo</h2>
<p>Dos caballos de 500 kg durante 120 días: 10 kg · 2 · 120 = 2400 kg; con un 15 % de desperdicio, 2400 / 0,85 = <strong>2824 kg</strong>, que son <strong>129 pacas pequeñas</strong> de 22 kg.</p>
<h2>Cómo leer el resultado</h2>
<p>Es una estimación para animales adultos en mantenimiento. Las yeguas que crían, las vacas de leche, los animales de trabajo o un invierno muy frío piden más; si hay algo de pasto o se da pienso, menos. Compra con algo de margen: el heno de buena calidad escasea al final del invierno.</p>
""",
        "faq": [
            ("¿Cuánto heno come un caballo al día?", "Un caballo adulto de 500 kg come unos 10 kg de heno al día si no tiene pasto, aproximadamente media paca pequeña."),
            ("¿Y la paja para la cama?", "Depende mucho del manejo. Como referencia, un caballo en cuadra usa de media a una paca pequeña de paja a la semana para reponer la cama, y bastante más al hacerla nueva."),
            ("¿Cómo se guarda el heno?", "En un sitio seco, ventilado y con las pacas separadas del suelo con palés. El heno húmedo enmohece y puede llegar a calentarse y arder."),
        ],
        "relacionadas": ["gallinas-huevos", "rendimiento-cosecha-hectarea", "lena-estereo-kilos"],
    },
    {
        "slug": "incubacion-huevos-fecha",
        "titulo": "Calculadora de incubación de huevos: fecha de eclosión",
        "titulo_seo": "Cuándo nacen los pollitos: fecha de eclosión de huevos en incubadora",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el día en que eclosionan los huevos de gallina, pato, oca, codorniz o pavo, cuándo dejar de voltearlos y cuándo mirarlos al trasluz.",
        "palabras": ["incubacion huevos", "dias incubacion gallina", "fecha eclosion huevos", "cuanto tarda en nacer un pollito", "incubadora huevos dias", "incubacion pato dias"],
        "intro": "Elige la especie y el día en que pusiste los huevos en la incubadora (o bajo la clueca).",
        "campos": [
            {"id": "esp", "etiqueta": "Especie", "tipo": "opciones", "valor": "gallina",
             "opciones": [("gallina", "Gallina (21 días)"), ("codorniz", "Codorniz japonesa (17 días)"), ("paloma", "Paloma (18 días)"), ("perdiz", "Perdiz (24 días)"), ("faisan", "Faisán (24 días)"), ("pato", "Pato común (28 días)"), ("pavo", "Pavo (28 días)"), ("oca", "Oca (30 días)"), ("mudo", "Pato mudo o criollo (35 días)")]},
            {"id": "ini", "etiqueta": "Día en que empieza la incubación", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var d = { gallina: 21, codorniz: 17, paloma: 18, perdiz: 24, faisan: 24, pato: 28, pavo: 28, oca: 30, mudo: 35 }[v.esp];
var f0 = new Date(v.ini + "T12:00:00");
if (isNaN(f0)) return "Pon la fecha en que empieza la incubación.";
var mas = function (n) { var f = new Date(f0.getTime() + n * 86400000); return f.toLocaleDateString("es-ES", { weekday: "long", day: "numeric", month: "long", year: "numeric" }); };
var ovo = Math.round(d / 3);
return [["Fecha prevista de eclosión", mas(d), "texto"],
        ["Días de incubación", d, "int"],
        ["Primer miraje al trasluz (día " + Math.min(7, ovo) + ")", mas(Math.min(7, ovo)), "texto"],
        ["Deja de voltear los huevos (día " + (d - 3) + ")", mas(d - 3), "texto"],
        ["Si no han nacido, espera hasta", mas(d + 2), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada especie tiene un tiempo de incubación bastante fijo si la temperatura es correcta (unos 37,5–37,8 °C en incubadora de aire forzado). La calculadora suma esos días a la fecha de inicio:</p>
<ul>
<li>Gallina: 21 días. Codorniz japonesa: 17. Paloma: 18.</li>
<li>Perdiz y faisán: 24. Pato común y pavo: 28. Oca: 30. Pato mudo: 35.</li>
</ul>
<p>Los <strong>tres últimos días</strong> no se voltean los huevos y se sube la humedad para que el pollito pueda romper la cáscara. El primer <strong>miraje al trasluz</strong> se hace hacia el día 7 (antes en especies de incubación corta) para retirar los huevos sin desarrollo.</p>
<h2>Ejemplo</h2>
<p>Huevos de gallina puestos en la incubadora el 1 de marzo: se dejan de voltear el 19 de marzo y nacen hacia el <strong>22 de marzo</strong>.</p>
<p>Es normal que nazcan un día antes o uno o dos días después: una temperatura algo baja retrasa la eclosión y una alta la adelanta.</p>
""",
        "faq": [
            ("¿Cuántas veces hay que voltear los huevos?", "Al menos 3 veces al día (mejor un número impar, para que no pasen siempre la noche del mismo lado), hasta tres días antes de la eclosión. Muchas incubadoras lo hacen solas."),
            ("¿Qué humedad necesita la incubadora?", "Para gallina, en torno al 45–55 % durante la incubación y al 65–75 % los tres últimos días. Las aves acuáticas suelen necesitar algo más."),
            ("¿Puedo ayudar a un pollito a salir del huevo?", "Mejor no, salvo que lleve muchas horas atascado: al romper la cáscara se puede dañar la membrana y hacerle sangrar. Lo normal es que tarde entre 12 y 24 horas desde que pica el cascarón."),
        ],
        "relacionadas": ["gallinas-huevos", "calendario-siembra-cosecha", "heno-pacas-animales"],
    },
    {
        "slug": "gestacion-animales-granja",
        "titulo": "Calculadora de gestación de animales: fecha de parto",
        "titulo_seo": "Fecha de parto de vaca, oveja, cabra, cerda, yegua, perra o gata",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula la fecha probable de parto de una vaca, oveja, cabra, cerda, yegua, burra, coneja, perra o gata a partir del día de la cubrición.",
        "palabras": ["gestacion vaca dias", "fecha parto oveja", "calculadora gestacion animales", "cuanto dura la gestacion de una cabra", "gestacion cerda", "gestacion yegua", "cuanto dura el embarazo de una perra"],
        "intro": "Elige el animal y pon la fecha de la monta o la inseminación.",
        "campos": [
            {"id": "an", "etiqueta": "Animal", "tipo": "opciones", "valor": "vaca",
             "opciones": [("vaca", "Vaca"), ("oveja", "Oveja"), ("cabra", "Cabra"), ("cerda", "Cerda"), ("yegua", "Yegua"), ("burra", "Burra"), ("coneja", "Coneja"), ("perra", "Perra"), ("gata", "Gata")]},
            {"id": "f", "etiqueta": "Fecha de la cubrición", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var t = { vaca: [283, 279, 292], oveja: [147, 144, 152], cabra: [150, 145, 155], cerda: [114, 112, 116], yegua: [340, 320, 360], burra: [365, 350, 380], coneja: [31, 29, 33], perra: [63, 58, 68], gata: [65, 60, 70] }[v.an];
var f0 = new Date(v.f + "T12:00:00");
if (isNaN(f0)) return "Pon la fecha de la cubrición.";
var mas = function (n) { var f = new Date(f0.getTime() + n * 86400000); return f.toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" }); };
var hoy = new Date(); hoy.setHours(12, 0, 0, 0);
var dias = Math.round((hoy - f0) / 86400000);
var res = [["Fecha probable de parto", mas(t[0]), "texto"],
           ["Margen normal", "Del " + mas(t[1]) + " al " + mas(t[2]), "texto"],
           ["Duración media de la gestación", t[0], "dias"]];
if (dias >= 0 && dias <= t[2]) res.push(["Días de gestación hoy", dias, "dias"], ["Faltan aproximadamente", Math.max(0, t[0] - dias), "dias"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suma a la fecha de la cubrición la <strong>duración media de la gestación</strong> de cada especie. También se da un margen, porque la raza, la edad, el número de crías y la época del año la alargan o acortan unos días:</p>
<ul>
<li>Vaca: 283 días (279–292). Oveja: 147 (144–152). Cabra: 150 (145–155).</li>
<li>Cerda: 114 días, los famosos «tres meses, tres semanas y tres días».</li>
<li>Yegua: unos 340 días (320–360). Burra: unos 365 (350–380).</li>
<li>Coneja: 31 días. Perra: 63 (58–68). Gata: 65 (60–70).</li>
</ul>
<h2>Ejemplo</h2>
<p>Una vaca inseminada el 1 de enero parirá hacia el <strong>11 de octubre</strong>, normalmente entre el 7 y el 20 de octubre.</p>
<p>Las fechas son orientativas. Para confirmar la gestación y seguir el parto, consulta con tu veterinario.</p>
""",
        "faq": [
            ("¿Cuánto dura la gestación de una cerda?", "Unos 114 días de media: tres meses, tres semanas y tres días. Es raro que se adelante o retrase más de dos o tres días."),
            ("¿Por qué la yegua tiene tanto margen?", "La gestación de la yegua es muy variable: depende de la estación (las que paren en primavera suelen alargarla), del sexo del potro y de la propia yegua. Pasar de los 340 días es frecuente y no suele ser un problema."),
            ("¿Cómo sé si mi perra está preñada?", "El veterinario puede confirmarlo con una ecografía a partir del día 25 aproximadamente, o con una radiografía a partir del día 45, que además permite contar los cachorros."),
        ],
        "relacionadas": ["incubacion-huevos-fecha", "heno-pacas-animales", "gallinas-huevos"],
    },
    {
        "slug": "estanque-bomba-caudal",
        "titulo": "Calculadora de litros de un estanque y caudal de la bomba",
        "titulo_seo": "Litros de un estanque de jardín y qué bomba y filtro necesita",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los litros de agua de un estanque de jardín y el caudal de bomba y filtro que necesita según tenga peces, plantas o carpas koi.",
        "palabras": ["litros estanque", "bomba estanque caudal", "filtro estanque litros", "calcular volumen estanque", "estanque koi bomba", "que bomba necesito para mi estanque"],
        "intro": "Mide el largo, el ancho y la profundidad media del estanque, y elige qué va a tener.",
        "campos": [
            {"id": "forma", "etiqueta": "Forma", "tipo": "opciones", "valor": "rect",
             "opciones": [("rect", "Rectangular"), ("oval", "Ovalada o redonda"), ("irreg", "Irregular (forma libre)")]},
            {"id": "l", "etiqueta": "Largo", "valor": 3, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"forma": {"oval": "Largo (diámetro mayor)", "irreg": "Largo máximo"}}},
            {"id": "a", "etiqueta": "Ancho", "valor": 2, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"forma": {"oval": "Ancho (diámetro menor)", "irreg": "Ancho máximo"}}},
            {"id": "p", "etiqueta": "Profundidad media", "valor": 0.8, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "uso", "etiqueta": "Qué tiene el estanque", "tipo": "opciones", "valor": "peces",
             "opciones": [("plantas", "Solo plantas o pocos peces"), ("peces", "Peces de colores"), ("koi", "Carpas koi")]},
        ],
        "calculo": r"""
if (!(v.l > 0) || !(v.a > 0) || !(v.p > 0)) return "Pon el largo, el ancho y la profundidad media.";
var k = { rect: 1, oval: Math.PI / 4, irreg: 0.85 }[v.forma];
var litros = v.l * v.a * v.p * k * 1000;
var h = { plantas: 2, peces: 1.5, koi: 1 }[v.uso];
var caudal = litros / h;
var res = [["Volumen de agua (litros)", litros, "int"],
           ["Superficie del estanque (m²)", v.l * v.a * k, "num"],
           ["Caudal mínimo de la bomba (litros por hora)", caudal, "int"],
           ["Renovación", "Todo el volumen pasa por el filtro cada " + String(h).replace(".", ",") + " h", "texto"],
           ["Filtro", "Elige un filtro para al menos " + Math.ceil(litros * (v.uso === "koi" ? 2 : 1.5) / 1000) * 1000 + " litros de estanque", "texto"]];
if (v.uso === "koi" && v.p < 1.2) res.push(["Aviso", "Para carpas koi se recomienda al menos 1,2–1,5 m de profundidad en alguna zona, para que pasen el invierno y el verano sin cambios bruscos de temperatura.", "texto"]);
if (v.uso !== "plantas" && v.p < 0.6) res.push(["Aviso", "Con menos de 60 cm de profundidad el agua se calienta mucho en verano y puede helarse en invierno.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El volumen es largo × ancho × profundidad media, por 1000 para pasarlo a litros. En un estanque ovalado se multiplica por π/4 (0,785), y en uno de forma libre se toma un 85 % del rectángulo que lo contiene:</p>
<code class="formula">litros = largo · ancho · profundidad media · forma · 1000</code>
<p>La <strong>bomba</strong> debe mover todo el agua del estanque por el filtro cada cierto tiempo. La regla habitual de los fabricantes es:</p>
<ul>
<li>Cada 2 horas en un estanque de plantas o con pocos peces.</li>
<li>Cada hora y media con peces de colores.</li>
<li>Cada hora con carpas koi, que comen y ensucian mucho más.</li>
</ul>
<p>Los fabricantes de filtros indican los litros máximos de estanque que soportan, normalmente para un estanque sin peces: por eso se aconseja elegir uno para 1,5 o 2 veces tu volumen.</p>
<h2>Ejemplo</h2>
<p>Un estanque rectangular de 3 × 2 m y 0,8 m de profundidad media tiene <strong>4800 litros</strong>. Con peces de colores necesita una bomba de al menos 3200 litros por hora y un filtro para unos 8000 litros.</p>
<p>El caudal de una bomba baja cuanto más alto tiene que subir el agua (a una cascada, por ejemplo): mira la curva del fabricante a la altura que necesitas.</p>
""",
        "faq": [
            ("¿Cómo mido la profundidad media?", "Mide la profundidad en varios puntos (zona de plantas, zona honda) y haz la media. Si el estanque tiene escalones, cuenta cada zona por separado y suma los litros."),
            ("¿Cuántos peces caben en mi estanque?", "Como orientación, un pez de colores adulto por cada 50–100 litros, y una carpa koi por cada 1000 litros. Si hay más, el agua se ensucia y necesitarás más filtro."),
            ("¿Tengo que tener la bomba encendida todo el día?", "Con peces, sí: el filtro biológico necesita agua circulando siempre para que vivan las bacterias que limpian el agua. Sin peces, puedes programarla unas horas al día."),
        ],
        "relacionadas": ["deposito-agua-lluvia", "riego-jardin-litros", "litros-piscina"],
    },
    {
        "slug": "germinacion-semillas-siembra",
        "titulo": "Calculadora de semillas a sembrar según la germinación",
        "titulo_seo": "Cuántas semillas sembrar para tener las plantas que quieres",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas semillas sembrar para obtener las plantas que quieres según el porcentaje de germinación del sobre y las que se pierden al trasplantar.",
        "palabras": ["cuantas semillas sembrar", "porcentaje germinacion", "tasa de germinacion semillas", "semillas por planta", "semillero cuantas semillas", "prueba de germinacion"],
        "intro": "Pon las plantas que quieres, el porcentaje de germinación (viene en el sobre o haz una prueba) y las pérdidas que esperas.",
        "campos": [
            {"id": "plantas", "etiqueta": "Plantas que quieres", "valor": 30, "paso": 1, "min": 1},
            {"id": "germ", "etiqueta": "Germinación de las semillas", "valor": 80, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "ayuda": "Las semillas viejas germinan peor: si el sobre tiene más de dos o tres años, haz una prueba con 10 semillas en un papel húmedo."},
            {"id": "perd", "etiqueta": "Plántulas que se pierden (trasplante, plagas)", "valor": 15, "paso": "any", "min": 0, "max": 99, "unidad": "%"},
            {"id": "golpe", "etiqueta": "Semillas por alvéolo o golpe", "valor": 2, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.plantas >= 1)) return "Pon cuántas plantas quieres.";
if (!(v.germ > 0) || v.germ > 100) return "La germinación tiene que estar entre 1 y 100 %.";
if (v.perd < 0 || v.perd >= 100) return "Las pérdidas tienen que estar entre 0 y 99 %.";
var p = v.germ / 100, s = 1 - v.perd / 100;
var sem = Math.ceil(v.plantas / (p * s));
var g = Math.max(1, Math.round(v.golpe));
var alv = Math.ceil(v.plantas / s);
var prob = 1 - Math.pow(1 - p, g);
return [["Semillas que debes sembrar (sueltas)", sem, "int"],
        ["Alvéolos o golpes con " + g + " semilla" + (g > 1 ? "s" : ""), Math.ceil(alv / prob), "int"],
        ["Semillas en alvéolos", Math.ceil(alv / prob) * g, "int"],
        ["Alvéolos en los que nacerá al menos una", prob * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>No todas las semillas nacen ni todas las plántulas llegan a ser plantas. Si una semilla germina con probabilidad g y una plántula sobrevive con probabilidad s:</p>
<code class="formula">semillas = plantas / (g · s)</code>
<p>Si siembras <strong>varias semillas por alvéolo</strong> (y luego aclaras dejando la mejor), la probabilidad de que nazca al menos una en el alvéolo es 1 − (1 − g)<sup>n</sup>. Así se calcula cuántos alvéolos hacen falta.</p>
<h2>Ejemplo</h2>
<p>Para 30 plantas de tomate con semillas al 80 % de germinación y un 15 % de pérdidas: 30 / (0,8 · 0,85) = 44,1, es decir, <strong>45 semillas</strong> sueltas. Sembrando 2 por alvéolo, nace al menos una en el 96 % de los alvéolos y hacen falta 38 alvéolos (76 semillas): gastas más semillas, pero te aseguras plantas en casi todos.</p>
""",
        "faq": [
            ("¿Cómo hago una prueba de germinación?", "Pon 10 semillas en un papel de cocina húmedo, dóblalo, mételo en una bolsa y déjalo en un sitio templado. Pasados los días que indique el sobre, cuenta las que han germinado: si son 7, tu germinación es del 70 %."),
            ("¿Cuánto duran las semillas?", "Depende de la especie. Las de tomate, calabaza o lechuga aguantan bien 3–5 años si se guardan secas y frescas; las de cebolla, puerro o chirivía pierden mucha germinación al año o a los dos."),
            ("¿Por qué no germinan mis semillas?", "Las causas más comunes son el frío, el exceso de agua (se pudren), sembrarlas demasiado hondas o que sean viejas. Como regla, entierra la semilla a dos o tres veces su tamaño."),
        ],
        "relacionadas": ["calendario-siembra-cosecha", "marco-plantacion", "produccion-huerto"],
    },
    {
        "slug": "tepe-cesped-rollos",
        "titulo": "Calculadora de rollos de césped natural (tepe)",
        "titulo_seo": "Cuántos rollos de tepe necesito y cuánto cuesta el césped en rollo",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos rollos de tepe o césped natural en rollo necesitas para tu jardín, con un margen para los cortes, y cuánto te costará.",
        "palabras": ["rollos de tepe", "cesped en rollo", "cuantos rollos de cesped necesito", "tepe precio m2", "calcular cesped natural", "metros de cesped jardin"],
        "intro": "Pon la superficie (o el largo y el ancho), el tamaño de cada rollo y su precio.",
        "campos": [
            {"id": "largo", "etiqueta": "Largo de la zona", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ancho", "etiqueta": "Ancho de la zona", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "rollo", "etiqueta": "Superficie de cada rollo", "valor": 1, "paso": "any", "min": 0, "unidad": "m²",
             "ayuda": "Lo más habitual es 1 m² (2,5 m × 0,4 m)."},
            {"id": "forma", "etiqueta": "Forma del jardín", "tipo": "opciones", "valor": "recta",
             "opciones": [("recta", "Rectangular, pocos cortes (5 % de margen)"), ("curva", "Con curvas, parterres o árboles (10 %)")]},
            {"id": "precio", "etiqueta": "Precio por m² (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.largo > 0) || !(v.ancho > 0)) return "Pon el largo y el ancho de la zona.";
if (!(v.rollo > 0)) return "Pon la superficie de cada rollo.";
var sup = v.largo * v.ancho;
var marg = v.forma === "recta" ? 0.05 : 0.10;
var rollos = Math.ceil(sup * (1 + marg) / v.rollo);
var res = [["Rollos que necesitas", rollos, "int"],
           ["Superficie a cubrir (m²)", sup, "num"],
           ["Césped que compras (m²)", rollos * v.rollo, "num"]];
if (v.precio > 0) res.push(["Coste del césped", rollos * v.rollo * v.precio, "eur"]);
res.push(["Riego tras colocarlo", "Unos 10–15 litros por m² el primer día y riego diario las dos primeras semanas: unos " + Math.round(sup * 10) + "–" + Math.round(sup * 15) + " litros el primer día", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica el largo por el ancho para obtener los metros cuadrados, se añade un margen para los cortes y se divide entre la superficie de cada rollo, redondeando hacia arriba:</p>
<code class="formula">rollos = superficie · (1 + margen) / superficie de cada rollo</code>
<p>El margen es del 5 % en jardines rectos y del 10 % si hay curvas, parterres o árboles, porque se desperdicia más al recortar. Si tu jardín tiene una forma complicada, divídelo en rectángulos y suma.</p>
<h2>Ejemplo</h2>
<p>Un jardín de 10 × 6 m = 60 m². Con un 5 % de margen: 63 m², es decir, <strong>63 rollos de 1 m²</strong>. A 5 € el m², unos 315 €.</p>
<p>El tepe es un producto vivo: colócalo el mismo día que te llega, al tresbolillo (como los ladrillos) y con las juntas bien apretadas.</p>
""",
        "faq": [
            ("¿Cuándo es mejor poner tepe?", "En otoño y en primavera, con temperaturas suaves. En verano se puede, pero hay que regarlo mucho más; con heladas, mejor esperar."),
            ("¿Cuándo puedo pisar el césped nuevo?", "Evita pisarlo las dos o tres primeras semanas, hasta que enraíce: si al tirar de una esquina no se levanta, ya está agarrado. El primer corte se hace hacia la tercera semana, sin bajar mucho la altura."),
            ("¿Hay que preparar la tierra?", "Sí: quita las malas hierbas y las piedras, labra unos 15 cm, nivela, añade un poco de abono de fondo y rastrilla. Un buen suelo es lo que hace que el tepe agarre."),
        ],
        "relacionadas": ["semillas-cesped", "riego-jardin-litros", "abono-npk"],
    },
    {
        "slug": "grados-dia-cultivo",
        "titulo": "Calculadora de grados-día de un cultivo (integral térmica)",
        "titulo_seo": "Grados-día de cultivo: integral térmica para prever floración y cosecha",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los grados-día acumulados con la temperatura máxima y mínima, y cuántos días faltan para la floración, la cosecha o una plaga.",
        "palabras": ["grados dia cultivo", "integral termica", "calcular grados dia", "grados dia maiz", "grados dia plagas", "temperatura base cultivo", "gdd agricultura"],
        "intro": "Pon la temperatura máxima y mínima media del periodo, los días y la temperatura base de tu cultivo o plaga. Si sabes cuántos grados-día necesita, verás los días que faltan.",
        "campos": [
            {"id": "tx", "etiqueta": "Temperatura máxima media", "valor": 28, "paso": "any", "unidad": "°C"},
            {"id": "tn", "etiqueta": "Temperatura mínima media", "valor": 14, "paso": "any", "unidad": "°C"},
            {"id": "dias", "etiqueta": "Días del periodo", "valor": 30, "paso": 1, "min": 1},
            {"id": "tb", "etiqueta": "Temperatura base del cultivo o plaga", "valor": 10, "paso": "any", "unidad": "°C"},
            {"id": "ts", "etiqueta": "Temperatura de tope (0 si no tiene)", "valor": 30, "paso": "any", "unidad": "°C"},
            {"id": "obj", "etiqueta": "Grados-día que necesita (0 si no lo sabes)", "valor": 800, "paso": "any", "min": 0, "unidad": "°C·día"},
            {"id": "ac", "etiqueta": "Grados-día ya acumulados antes", "valor": 0, "paso": "any", "min": 0, "unidad": "°C·día"},
        ],
        "calculo": r"""
if (isNaN(v.tx) || isNaN(v.tn) || isNaN(v.tb)) return "Pon las temperaturas y la temperatura base.";
if (v.tx < v.tn) return "La temperatura máxima no puede ser menor que la mínima.";
if (!(v.dias >= 1)) return "Pon cuántos días dura el periodo.";
var mx = v.tx, mn = v.tn;
if (v.ts > 0) { if (v.ts <= v.tb) return "La temperatura de tope tiene que ser mayor que la base."; mx = Math.min(mx, v.ts); mn = Math.min(mn, v.ts); }
var gd = Math.max(0, (mx + mn) / 2 - v.tb), per = gd * Math.round(v.dias), tot = per + (v.ac > 0 ? v.ac : 0);
var res = [["Grados-día acumulados en el periodo", per, "num"], ["Grados-día por día", gd, "num"], ["Total acumulado", tot, "num"]];
if (v.obj > 0) {
  if (tot >= v.obj) res.push(["Situación", "Ya se ha alcanzado la integral térmica necesaria.", "texto"]);
  else { res.push(["Grados-día que faltan", v.obj - tot, "num"]);
    res.push(["Días que faltan con esas temperaturas", gd > 0 ? (v.obj - tot) / gd : "Con estas temperaturas no avanza (no se supera la base)", gd > 0 ? "dias" : "texto"]); }
}
return res;
""",
        "explicacion": """
<h2>Qué son los grados-día</h2>
<p>Las plantas y los insectos se desarrollan más deprisa con calor. Por debajo de una temperatura base no avanzan, y por encima de ella avanzan en proporción a los grados de más. Sumando ese exceso día a día se obtiene la integral térmica, que predice mejor que el calendario cuándo florecerá un cultivo, cuándo se podrá cosechar o cuándo aparecerá una plaga.</p>
<code class="formula">grados-día de un día = (T máx + T mín) / 2 − T base &nbsp;(si sale negativo, 0)</code>
<p>Muchos cultivos, como el maíz, se calculan además con un tope: las temperaturas por encima de unos 30 °C no aceleran más el desarrollo, así que se cuentan como 30 °C.</p>
<h2>Ejemplo</h2>
<p>Con máximas de 28 °C, mínimas de 14 °C y base 10 °C: (28 + 14) / 2 − 10 = 11 grados-día al día. En 30 días se acumulan <strong>330 °C·día</strong>. Si el cultivo necesita 800, faltan 470, unos 43 días más con temperaturas parecidas.</p>
<h2>Temperaturas base orientativas</h2>
<p>El maíz y el sorgo usan habitualmente 10 °C (con tope de 30 °C); el trigo, la cebada y el guisante, entre 0 y 5 °C; el tomate y el pimiento, alrededor de 10 °C. Para plagas, la base y los grados-día de cada fase los publican las estaciones de avisos fitosanitarios de cada comunidad, y el ciclo de cada variedad de maíz, su ficha técnica.</p>
""",
        "faq": [
            ("¿Es mejor hacerlo día a día?", "Sí: con los datos diarios de una estación meteorológica el cálculo es más exacto. Con medias de todo el periodo la estimación es buena si las temperaturas no cruzan mucho la base."),
            ("¿Qué pasa si la mínima está por debajo de la base?", "El método simple de la media ya lo tiene en cuenta en parte; si la media diaria no supera la base, ese día suma 0."),
            ("¿Dónde encuentro los grados-día que necesita mi cultivo?", "En la ficha técnica de la variedad (por ejemplo, el ciclo FAO del maíz) o en los boletines de avisos de sanidad vegetal de tu comunidad autónoma."),
        ],
        "relacionadas": ["calendario-siembra-cosecha", "rendimiento-cosecha-hectarea", "dosis-fitosanitario"],
    },
    {
        "slug": "invernadero-calefaccion",
        "titulo": "Calculadora de calefacción para un invernadero: potencia necesaria",
        "titulo_seo": "Potencia de calefacción de un invernadero según cubierta y tamaño",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los vatios de calefacción que necesita tu invernadero según sus medidas, el material de la cubierta y la temperatura exterior mínima.",
        "palabras": ["calefaccion invernadero", "potencia estufa invernadero", "calentar invernadero", "perdidas calor invernadero", "cuantos vatios invernadero", "invernadero helada"],
        "intro": "Pon las medidas de tu invernadero de tejado a dos aguas, el material de la cubierta, la temperatura que quieres dentro y la mínima que hace fuera.",
        "campos": [
            {"id": "l", "etiqueta": "Largo", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "hl", "etiqueta": "Altura de las paredes laterales", "valor": 1.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "hc", "etiqueta": "Altura en la cumbrera", "valor": 2.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "u", "etiqueta": "Cubierta", "tipo": "opciones", "valor": "6.8",
             "opciones": [("6.8", "Plástico de una capa"), ("4", "Plástico doble con cámara de aire"), ("6.2", "Vidrio simple"), ("3.5", "Policarbonato celular")]},
            {"id": "n", "etiqueta": "Estanqueidad", "tipo": "opciones", "valor": "1.5",
             "opciones": [("1", "Nuevo y bien cerrado"), ("1.5", "Normal"), ("3", "Viejo o con rendijas")]},
            {"id": "ti", "etiqueta": "Temperatura que quieres dentro", "valor": 10, "paso": "any", "unidad": "°C"},
            {"id": "te", "etiqueta": "Temperatura mínima exterior", "valor": -3, "paso": "any", "unidad": "°C"},
            {"id": "hrs", "etiqueta": "Horas de calefacción por noche", "valor": 10, "paso": "any", "min": 0, "unidad": "h"},
        ],
        "calculo": r"""
if (!(v.l > 0) || !(v.a > 0) || !(v.hl > 0)) return "Pon el largo, el ancho y la altura de las paredes.";
var hc = v.hc > v.hl ? v.hc : v.hl, dt = v.ti - v.te;
if (!(dt > 0)) return "La temperatura de dentro tiene que ser mayor que la de fuera para que haga falta calefacción.";
var f = hc - v.hl, sup = 2 * v.l * v.hl + 2 * (v.a * v.hl + v.a * f / 2) + 2 * v.l * Math.sqrt(v.a * v.a / 4 + f * f);
var vol = v.l * (v.a * v.hl + v.a * f / 2);
var qc = sup * Number(v.u) * dt, qi = 0.33 * Number(v.n) * vol * dt, q = qc + qi;
return [["Potencia de calefacción necesaria (W)", q, "int"], ["En kilovatios (kW)", q / 1000, "num"],
        ["Pérdidas por la cubierta (W)", qc, "int"], ["Pérdidas por las rendijas (W)", qi, "int"],
        ["Superficie de cubierta (m²)", sup, "num"], ["Volumen de aire (m³)", vol, "num"],
        ["Energía en una noche tan fría (kWh, máximo)", q / 1000 * (v.hrs > 0 ? v.hrs : 0), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El calor se escapa sobre todo a través de la cubierta, y un poco con el aire que entra por las rendijas:</p>
<code class="formula">potencia (W) = superficie · U · ΔT + 0,33 · renovaciones/hora · volumen · ΔT</code>
<p>ΔT es la diferencia entre la temperatura de dentro y la de fuera. U es la transmitancia de la cubierta (W/m²·K); se usan valores de referencia habituales: 6,8 para plástico de una capa, 6,2 para vidrio simple, 4 para plástico doble inflado y 3,5 para policarbonato celular. 0,33 Wh/m³·K es el calor necesario para calentar el aire.</p>
<h2>Ejemplo</h2>
<p>Un invernadero de 6 × 3 m, con paredes de 1,5 m y cumbrera a 2,5 m, tiene 51,6 m² de cubierta y 36 m³ de aire. Con plástico de una capa, 10 °C dentro y −3 °C fuera (ΔT = 13): 51,6 · 6,8 · 13 = 4.564 W por la cubierta y 0,33 · 1,5 · 36 · 13 = 232 W por las rendijas. En total, unos <strong>4.800 W</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Es la potencia para la noche más fría que indiques: elige una estufa algo mayor. La energía de la noche es un máximo, porque normalmente no hace esa mínima todas las horas. Con viento fuerte las pérdidas suben; una lámina de plástico de burbujas por dentro o una pantalla térmica pueden reducirlas casi a la mitad.</p>
""",
        "faq": [
            ("¿Qué temperatura mínima tengo que mantener?", "Para proteger plantas de las heladas basta con 3 a 5 °C. Para que crezcan hortalizas de verano en invierno, de 10 a 15 °C, lo que multiplica el gasto."),
            ("¿Sirve para invernaderos de túnel?", "Como aproximación sí: pon como altura de las paredes la mitad de la altura total y como cumbrera la altura máxima."),
            ("¿Cuánto cuesta calentarlo?", "Multiplica los kWh por el precio de tu energía. Con electricidad a 0,15 €/kWh, 48 kWh en una noche serían unos 7 €."),
        ],
        "relacionadas": ["lena-poder-calorifico", "deposito-agua-lluvia", "germinacion-semillas-siembra"],
    },
    {
        "slug": "lena-poder-calorifico",
        "titulo": "Calculadora del poder calorífico de la leña según la especie y la humedad",
        "titulo_seo": "Poder calorífico de la leña: kWh por kilo según humedad",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuánto calor da la leña en kWh por kilo según si es de frondosa o de conífera y su humedad, y a cuántos litros de gasóleo equivale.",
        "palabras": ["poder calorifico leña", "kwh por kilo leña", "humedad leña calor", "leña encina kwh", "leña pino poder calorifico", "leña seca o humeda", "leña equivalente gasoil"],
        "intro": "Elige el tipo de madera, pon su humedad y los kilos que vas a quemar. Si mides la humedad con un higrómetro de púas, indica que es sobre madera seca.",
        "campos": [
            {"id": "esp", "etiqueta": "Tipo de madera", "tipo": "opciones", "valor": "18.5",
             "opciones": [("18.5", "Frondosa: encina, roble, haya, olivo, fresno, almendro"), ("19.2", "Conífera: pino, abeto, ciprés")]},
            {"id": "h", "etiqueta": "Humedad", "valor": 20, "paso": "any", "min": 0, "max": 150, "unidad": "%"},
            {"id": "base", "etiqueta": "La humedad está medida", "tipo": "opciones", "valor": "humeda",
             "opciones": [("humeda", "Sobre el peso total (en húmedo)"), ("seca", "Sobre la madera seca (higrómetro de púas)")]},
            {"id": "kg", "etiqueta": "Leña", "valor": 100, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ef", "etiqueta": "Rendimiento de la estufa o chimenea", "valor": 70, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.h >= 0)) return "Pon la humedad de la leña.";
var w = v.base === "seca" ? v.h / (100 + v.h) : v.h / 100;
if (w >= 0.9) return "Esa humedad es demasiado alta. Revisa el dato.";
var pci = Number(v.esp) * (1 - w) - 2.443 * w;
if (!(pci > 0)) return "Con esa humedad la leña casi no da calor.";
var kwh = pci / 3.6, kg = v.kg > 0 ? v.kg : 0, ef = (v.ef > 0 ? v.ef : 100) / 100;
return [["Poder calorífico (kWh por kg)", kwh, "num"], ["Poder calorífico (MJ por kg)", pci, "num"],
        ["Calor total de la leña (kWh)", kwh * kg, "num"], ["Calor útil en la casa (kWh)", kwh * kg * ef, "num"],
        ["Equivale a litros de gasóleo (calor total)", kwh * kg / 10, "num"],
        ["Humedad sobre peso total", w * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La madera seca da casi lo mismo por kilo sea cual sea la especie: unos 18,5 MJ/kg las frondosas y algo más las coníferas por su resina. Lo que cambia mucho es el agua: pesa sin dar calor y además hay que evaporarla. El poder calorífico inferior se calcula así:</p>
<code class="formula">PCI (MJ/kg) = PCI seco · (1 − w) − 2,443 · w &nbsp;&nbsp; kWh = MJ / 3,6</code>
<p>w es la humedad sobre el peso total, en tanto por uno, y 2,443 MJ/kg el calor que se gasta en evaporar el agua. Si la humedad se mide sobre madera seca (u), se pasa con w = u / (1 + u).</p>
<h2>Ejemplo</h2>
<p>Encina con un 20 % de humedad: 18,5 · 0,8 − 2,443 · 0,2 = 14,31 MJ/kg, es decir, <strong>3,98 kWh por kilo</strong>. 100 kg dan 398 kWh, y en una estufa con un 70 % de rendimiento llegan a la casa 278 kWh, como unos 40 litros de gasóleo (un litro da unos 10 kWh).</p>
<h2>Por qué importa la humedad</h2>
<p>La leña recién cortada tiene un 40-50 % de agua y da menos de la mitad de calor útil que la seca, ensucia el cristal y la chimenea y produce más humo. Lo recomendable es quemarla por debajo del 20 %, tras uno o dos años apilada a cubierto y ventilada.</p>
""",
        "faq": [
            ("¿Por qué la encina calienta más que el pino si da lo mismo por kilo?", "Porque es mucho más densa: en el mismo volumen hay casi el doble de kilos, así que una carga de la estufa dura más y da más calor."),
            ("¿Qué humedad mide un higrómetro de leña?", "La mayoría mide sobre madera seca: un 25 % en el aparato equivale a un 20 % sobre el peso total. Elige esa opción en el campo de cómo está medida."),
            ("¿Qué rendimiento tiene mi estufa?", "Una chimenea abierta, entre el 10 y el 30 %; una de cassette o insert, del 60 al 75 %; una estufa moderna de leña, del 70 al 85 %."),
        ],
        "relacionadas": ["lena-estereo-kilos", "potencia-motosierra-cortacesped", "invernadero-calefaccion"],
    },
    {
        "slug": "pienso-ganado-consumo",
        "titulo": "Calculadora de pienso y forraje al mes para ovejas, cabras, vacas o caballos",
        "titulo_seo": "Cuánto come una oveja, cabra, vaca o caballo al mes: forraje y pienso",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de heno, hierba, ensilado o pienso que comen al día y al mes tus ovejas, cabras, vacas o caballos según su peso y número.",
        "palabras": ["cuanto come una oveja", "consumo pienso cabras", "cuanto heno come un caballo", "forraje vacas al mes", "kilos alimento ganado", "materia seca ganado"],
        "intro": "Elige el animal, su peso medio y cuántos tienes, y el alimento que les das. El cálculo parte de la materia seca que come cada especie al día.",
        "campos": [
            {"id": "esp", "etiqueta": "Animal", "tipo": "opciones", "valor": "oveja",
             "opciones": [("oveja", "Ovejas"), ("cabra", "Cabras"), ("vaca", "Vacas de carne o terneros"), ("caballo", "Caballos, burros o ponis")]},
            {"id": "p", "etiqueta": "Peso medio de cada animal", "valor": 60, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "n", "etiqueta": "Número de animales", "valor": 20, "paso": 1, "min": 1},
            {"id": "al", "etiqueta": "Alimento", "tipo": "opciones", "valor": "88",
             "opciones": [("88", "Heno o paja (88 % materia seca)"), ("35", "Ensilado (35 % materia seca)"), ("20", "Hierba fresca (20 % materia seca)"), ("88p", "Pienso compuesto (88 % materia seca)")]},
            {"id": "frac", "etiqueta": "Parte de la ración con este alimento", "valor": 100, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "dias", "etiqueta": "Días", "valor": 30, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.p > 0) || !(v.n >= 1)) return "Pon el peso de los animales y cuántos son.";
var pct = {oveja: 2.5, cabra: 3, vaca: 2.5, caballo: 2}[v.esp]; if (!pct) return "Elige el animal.";
var ms = pct / 100 * v.p, frac = (v.frac > 0 ? Math.min(v.frac, 100) : 100) / 100, pms = parseFloat(v.al) / 100;
var dia = ms * frac / pms, n = Math.round(v.n), d = Math.round(v.dias > 0 ? v.dias : 30);
return [["Alimento para todo el rebaño en el periodo (kg)", dia * n * d, "num"],
        ["Por animal y día (kg)", dia, "num"], ["Para todo el rebaño al día (kg)", dia * n, "num"],
        ["Materia seca por animal y día (kg)", ms, "num"],
        ["En toneladas para el periodo", dia * n * d / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo que come un rumiante o un caballo se mide en materia seca, el alimento sin su agua. Cada especie ingiere al día un porcentaje bastante estable de su peso vivo, y los kilos reales de alimento dependen de cuánta agua lleva:</p>
<code class="formula">kg de alimento al día = peso · % de ingesta / % de materia seca del alimento</code>
<p>Se usan valores de mantenimiento habituales: ovejas y vacas de carne, un 2,5 % del peso en materia seca; cabras, un 3 %; caballos, un 2 %.</p>
<h2>Ejemplo</h2>
<p>20 ovejas de 60 kg comen 60 · 2,5 % = 1,5 kg de materia seca al día cada una. Con heno al 88 % son 1,5 / 0,88 = 1,70 kg de heno por oveja y día. Para el rebaño, en 30 días: 1,70 · 20 · 30 = <strong>1.023 kg</strong>, algo más de una tonelada.</p>
<h2>Cómo ajustarlo</h2>
<p>Es una ración de mantenimiento. Las hembras al final de la gestación o dando leche, los animales en crecimiento y los caballos que trabajan comen más (hasta un 3-4 % del peso); y siempre se desperdicia algo en el comedero. Si combinas alimentos, calcula cada uno con su parte de la ración. Para cerdos y aves se usan las tablas del fabricante del pienso, porque su ración es casi todo pienso compuesto.</p>
""",
        "faq": [
            ("¿Cuánto heno come un caballo al día?", "Un caballo de 500 kg come unos 10 kg de materia seca, unos 11-12 kg de heno al día si no tiene pasto."),
            ("¿Y si el ganado pasta parte del día?", "Pon en «Parte de la ración» el porcentaje que les das en el establo; el resto lo comen en el campo."),
            ("¿Cuánta agua beben?", "Mucho más que lo que comen: una oveja, de 4 a 8 litros al día; una vaca, de 40 a 60; un caballo, de 25 a 45, más con calor."),
        ],
        "relacionadas": ["heno-pacas-animales", "gallinas-huevos", "gestacion-animales-granja"],
    },
    {
        "slug": "densidad-siembra-cultivos",
        "titulo": "Calculadora de plantas por metro cuadrado y semillas para el huerto",
        "titulo_seo": "Plantas por m² y semillas necesarias para cada cultivo del huerto",
        "categoria": "jardin-y-campo",
        "descripcion": "Elige el cultivo y la superficie: te dice el marco de plantación, cuántas plantas caben, cuántas semillas necesitas y su peso aproximado.",
        "palabras": ["plantas por metro cuadrado", "cuantas semillas necesito", "densidad siembra huerto", "marco plantacion tomate", "cuantas plantas de lechuga por metro", "gramos semilla zanahoria"],
        "intro": "Elige el cultivo, pon los metros cuadrados que le vas a dedicar y el porcentaje de germinación que indica el sobre de semillas.",
        "campos": [
            {"id": "c", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "tomate",
             "opciones": [("tomate", "Tomate"), ("pimiento", "Pimiento"), ("berenjena", "Berenjena"), ("calabacin", "Calabacín"), ("pepino", "Pepino"),
                          ("lechuga", "Lechuga"), ("cebolla", "Cebolla"), ("zanahoria", "Zanahoria"), ("rabano", "Rábano"), ("espinaca", "Espinaca"),
                          ("judia", "Judía verde de mata baja"), ("guisante", "Guisante"), ("haba", "Haba"), ("maiz", "Maíz dulce")]},
            {"id": "m2", "etiqueta": "Superficie", "valor": 10, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "g", "etiqueta": "Germinación de las semillas", "valor": 80, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var T = {tomate: [100, 50, 300, "semillero"], pimiento: [70, 40, 150, "semillero"], berenjena: [80, 50, 200, "semillero"],
 calabacin: [100, 100, 7, "directa"], pepino: [100, 50, 35, "directa"], lechuga: [30, 30, 800, "semillero"],
 cebolla: [30, 10, 250, "semillero"], zanahoria: [25, 5, 800, "directa"], rabano: [20, 5, 100, "directa"],
 espinaca: [30, 8, 90, "directa"], judia: [50, 10, 4, "directa"], guisante: [50, 5, 4, "directa"],
 haba: [60, 20, 1, "directa"], maiz: [75, 25, 6, "directa"]};
var t = T[v.c]; if (!t) return "Elige un cultivo.";
if (!(v.m2 > 0)) return "Pon la superficie en metros cuadrados.";
var g = (v.g > 0 ? Math.min(v.g, 100) : 100) / 100, pm2 = 10000 / (t[0] * t[1]), pl = Math.floor(pm2 * v.m2), sem = Math.ceil(pl / g);
return [["Plantas que caben", pl, "int"], ["Plantas por metro cuadrado", pm2, "num"],
        ["Marco de plantación", t[0] + " cm entre filas × " + t[1] + " cm entre plantas", "texto"],
        ["Semillas necesarias (con la germinación)", sem, "int"], ["Peso aproximado de semilla (g)", sem / t[2], "num"],
        ["Forma de siembra habitual", t[3] === "semillero" ? "En semillero y trasplante" : "Directa en el suelo", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada cultivo necesita un espacio entre filas y entre plantas (el marco de plantación). Las plantas por metro cuadrado salen de dividir un metro cuadrado (10.000 cm²) por el espacio de cada planta. Para las semillas se tiene en cuenta que no todas nacen:</p>
<code class="formula">plantas/m² = 10.000 / (cm entre filas · cm entre plantas)<br>semillas = plantas / germinación</code>
<h2>Ejemplo</h2>
<p>Los tomates a 100 × 50 cm son 10.000 / 5.000 = 2 plantas por m². En 10 m² caben <strong>20 plantas</strong>; con un 80 % de germinación necesitas 25 semillas, menos de una décima de gramo (hay unas 300 semillas por gramo).</p>
<h2>Valores orientativos</h2>
<p>Los marcos y las semillas por gramo son valores medios de huerto familiar; cambian con la variedad (un tomate de mata baja necesita menos espacio que uno de enrame) y con el sistema de riego. Siembra siempre algo más de lo calculado para poder elegir las mejores plantas, y en los cultivos de siembra directa aclara después las sobrantes.</p>
""",
        "faq": [
            ("¿Por qué el tomate y el pimiento van en semillero?", "Porque necesitan calor para germinar y tardan en crecer: se siembran a cubierto a finales de invierno y se trasplantan cuando pasan las heladas."),
            ("¿Puedo poner las plantas más juntas?", "En bancales elevados con buen abono se puede reducir un 20-30 % la distancia, pero las plantas compiten más por la luz y aparecen más hongos."),
            ("¿Cuántas semillas pongo por golpe?", "En siembra directa de semillas grandes (judías, habas, maíz) se suelen poner 2 o 3 por golpe y dejar la mejor; esta calculadora cuenta una semilla por planta."),
        ],
        "relacionadas": ["marco-plantacion", "produccion-huerto", "calendario-siembra-cosecha", "germinacion-semillas-siembra"],
    },
    {
        "slug": "necesidades-riego-eto",
        "titulo": "Calculadora de necesidades de riego con la ETo y el Kc del cultivo",
        "titulo_seo": "Litros de riego según la evapotranspiración (ETo × Kc) de cada cultivo",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los litros de riego que necesita un cultivo o un jardín con la evapotranspiración de referencia (ETo), el coeficiente de cultivo (Kc) y la lluvia.",
        "palabras": ["necesidades de riego", "eto kc", "evapotranspiracion cultivo", "calcular riego eto", "litros de riego por metro cuadrado", "coeficiente de cultivo kc", "riego deficitario"],
        "intro": "Busca la ETo de tu zona en la red agroclimática de tu comunidad (en verano suele estar entre 5 y 7 mm al día en gran parte de España). Elige el cultivo, la superficie, los días que quieres calcular, la lluvia útil de esos días y tu sistema de riego.",
        "campos": [
            {"id": "eto", "etiqueta": "Evapotranspiración de referencia (ETo)", "valor": 5, "paso": "any", "min": 0, "unidad": "mm/día"},
            {"id": "cu", "etiqueta": "Cultivo (Kc en pleno desarrollo)", "tipo": "opciones", "valor": "tom",
             "opciones": [("tom", "Tomate, pimiento, berenjena (1,15)"), ("hoja", "Lechuga, espinaca, hortalizas de hoja (1,00)"), ("maiz", "Maíz (1,20)"),
                          ("cucu", "Calabacín, pepino, melón, sandía (1,00-1,05)"), ("cesp1", "Césped de clima templado (0,95)"), ("cesp2", "Césped de clima cálido, gramas (0,85)"),
                          ("olivo", "Olivo (0,70)"), ("citri", "Cítricos (0,65)"), ("frut", "Frutales de hueso y pepita (0,95)"), ("vina", "Viña de vino (0,70)"), ("otro", "Otro: pongo el Kc")]},
            {"id": "kc", "etiqueta": "Coeficiente de cultivo (Kc)", "valor": 1, "paso": "any", "min": 0,
             "segun": {"cu": {"tom": None, "hoja": None, "maiz": None, "cucu": None, "cesp1": None, "cesp2": None, "olivo": None, "citri": None, "frut": None, "vina": None}}},
            {"id": "s", "etiqueta": "Superficie", "valor": 20, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "dias", "etiqueta": "Días a calcular", "valor": 7, "paso": 1, "min": 1},
            {"id": "ll", "etiqueta": "Lluvia útil en esos días", "valor": 0, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "ef", "etiqueta": "Sistema de riego", "tipo": "opciones", "valor": "0.9",
             "opciones": [("0.9", "Goteo (90 % de eficiencia)"), ("0.75", "Aspersión o difusores (75 %)"), ("0.6", "A manta o por surcos (60 %)")]},
        ],
        "calculo": r"""
if (isNaN(v.eto) || v.eto < 0) return "Pon la ETo en mm al día.";
var K = { tom: 1.15, hoja: 1.0, maiz: 1.2, cucu: 1.05, cesp1: 0.95, cesp2: 0.85, olivo: 0.7, citri: 0.65, frut: 0.95, vina: 0.7 };
var kc = v.cu === "otro" ? v.kc : K[v.cu];
if (!(kc > 0)) return "Pon el coeficiente de cultivo (Kc).";
if (!(v.s > 0) || !(v.dias >= 1)) return "Pon la superficie y los días a calcular.";
var etc = v.eto * kc, nec = etc * v.dias, ll = v.ll > 0 ? v.ll : 0, neta = Math.max(0, nec - ll), bruta = neta / Number(v.ef);
return [["Riego necesario en el periodo (litros)", bruta * v.s, "num"], ["Riego al día (litros)", bruta * v.s / v.dias, "num"],
        ["Evapotranspiración del cultivo ETc (mm/día)", etc, "num"], ["Riego por m² en el periodo (litros/m²)", bruta, "num"],
        ["Necesidad neta, sin pérdidas (litros)", neta * v.s, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Es el método de la FAO (manual n.º 56 de riego y drenaje). La ETo es el agua que pierde un césped de referencia por evaporación y transpiración; cada cultivo pierde más o menos según su coeficiente Kc. A eso se le resta la lluvia útil y se divide por la eficiencia del riego, porque parte del agua se pierde:</p>
<code class="formula">ETc = ETo · Kc &nbsp;&nbsp; riego = (ETc · días − lluvia útil) / eficiencia</code>
<p>Un milímetro equivale a un litro por metro cuadrado, así que basta multiplicar por la superficie.</p>
<h2>Ejemplo</h2>
<p>Unas tomateras en 20 m² con una ETo de 5 mm/día: ETc = 5 · 1,15 = 5,75 mm/día. En 7 días sin lluvia son 40,25 l/m²; con goteo (90 %), 44,7 l/m², es decir, <strong>894 litros a la semana</strong>, unos 128 litros al día.</p>
<h2>Cómo interpretarlo</h2>
<p>Los Kc son los de pleno desarrollo de la FAO: al principio del cultivo son menores (0,4-0,7) y al final, en muchos cultivos, bajan. La lluvia útil es la que queda en el suelo: los chubascos fuertes se escurren y una lluvia de menos de 5 mm apenas cuenta. Para árboles con poca cobertura o con riego deficitario, se suele regar menos.</p>
""",
        "faq": [
            ("¿Dónde encuentro la ETo de mi zona?", "En las redes agroclimáticas de las comunidades autónomas y en el SIAR del Ministerio de Agricultura, que publican la ETo diaria de cada estación."),
            ("¿Cuántos días riego?", "Depende del suelo: en arenosos, poco y a menudo; en arcillosos, más cantidad y más espaciado. Reparte los litros del periodo según lo que tu suelo pueda retener."),
            ("¿Qué Kc tiene un huerto mezclado?", "Para un huerto de verano variado, un Kc de 1,0 a 1,1 es una buena media."),
        ],
        "relacionadas": ["riego-jardin-litros", "goteo-tiempo-riego", "pluviometria-aspersion", "deposito-agua-lluvia"],
    },
    {
        "slug": "corral-gallinas-espacio",
        "titulo": "Calculadora de espacio para gallinas: gallinero, corral, perchas y nidales",
        "titulo_seo": "¿Cuántos m² necesitan las gallinas? Gallinero, corral, perchas y nidales",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los metros cuadrados de gallinero y de corral, los metros de percha, los nidales y los comederos que necesitan tus gallinas según cuántas tengas.",
        "palabras": ["espacio gallinas m2", "cuantos metros necesita una gallina", "tamaño gallinero", "cuantas gallinas por metro cuadrado", "nidales por gallina", "perchas gallinero", "corral gallinas camperas"],
        "intro": "Pon cuántas gallinas tienes o quieres tener. Si ya tienes el corral, pon sus metros cuadrados y verás cuántas caben como en una granja campera.",
        "campos": [
            {"id": "n", "etiqueta": "Número de gallinas", "valor": 6, "paso": 1, "min": 0},
            {"id": "sc", "etiqueta": "Superficie de corral que tienes (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "m²"},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon cuántas gallinas tienes.";
var n = Math.ceil(v.n);
var res = [["Gallinero cubierto, mínimo (9 gallinas/m²)", n / 9, "num"], ["Gallinero cubierto, recomendado en casa (m²)", n / 3, "num"],
           ["Corral al aire libre, como en las granjas camperas (m²)", n * 4, "num"], ["Perchas (metros)", n * 0.15, "num"],
           ["Nidales", Math.ceil(n / 7), "int"], ["Comedero lineal (cm)", n * 10, "num"], ["Bebederos de tetina o cazoleta", Math.ceil(n / 10), "int"]];
if (v.sc > 0) res.push(["Gallinas que caben en tu corral (4 m² cada una)", Math.floor(v.sc / 4), "int"]);
return res;
""",
        "explicacion": """
<h2>De dónde salen las cifras</h2>
<p>Como referencia se usan las normas europeas de bienestar de las gallinas ponedoras, pensadas para granjas, que son un mínimo razonable también en casa:</p>
<ul>
<li><strong>Directiva 1999/74/CE</strong> (artículo 4, sistemas alternativos a la jaula): como máximo 9 gallinas por m² de superficie utilizable, 15 cm de percha por gallina, un nidal por cada 7 gallinas, 10 cm de comedero lineal por gallina y un bebedero de tetina o cazoleta por cada 10.</li>
<li><strong>Reglamento Delegado (UE) 2023/2465</strong> (anexo II): para vender huevos de gallinas camperas, cada gallina debe tener al menos 4 m² de espacio al aire libre.</li>
</ul>
<p>Para unas pocas gallinas en casa, conviene ser más generoso dentro: unos 0,3 m² por gallina (3 por m²), porque pasan allí las noches y los días de lluvia.</p>
<h2>Ejemplo</h2>
<p>Con 6 gallinas: un gallinero de al menos 0,67 m², mejor 2 m²; 24 m² de corral; 90 cm de percha; un nidal (mejor dos, para que no se peleen); 60 cm de comedero y un bebedero.</p>
<h2>Cómo interpretarlo</h2>
<p>Las razas pesadas (Brahma, Orpington) necesitan algo más de espacio y perchas más bajas y anchas. Si el corral es pequeño, se convierte en un barrizal: mejor rotar zonas o dar más metros.</p>
""",
        "faq": [
            ("¿Estas normas obligan a las gallinas de casa?", "La Directiva 1999/74/CE no se aplica a explotaciones de menos de 350 gallinas ponedoras, y los 4 m² son para poder vender huevos como camperos. Aun así, son una buena guía de bienestar. Consulta a tu ayuntamiento y a tu comunidad si tener gallinas en casa requiere registro."),
            ("¿Cuántos nidales pongo?", "Uno por cada 7 gallinas es el mínimo; en casa, uno por cada 4 o 5 evita colas y huevos fuera del nidal."),
            ("¿A qué altura van las perchas?", "Entre 50 y 80 cm del suelo, más altas que los nidales, para que duerman en la percha y no en el nidal."),
        ],
        "relacionadas": ["gallinas-huevos", "incubacion-huevos-fecha", "pienso-ganado-consumo"],
    },
    {
        "slug": "altura-arbol-sombra",
        "titulo": "Calcular la altura de un árbol con su sombra o con un ángulo",
        "titulo_seo": "¿Cuánto mide un árbol? Calcula su altura con la sombra o con el ángulo de visión",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula la altura de un árbol, un poste o un edificio midiendo su sombra y la de un palo, o la distancia y el ángulo con el que ves la copa.",
        "palabras": ["altura de un arbol", "medir altura arbol sombra", "calcular altura con angulo", "clinometro arbol", "cuanto mide un arbol", "altura arbol trigonometria"],
        "intro": "Con sol, clava un palo vertical, mide su altura y su sombra y mide también la sombra del árbol. Sin sol, aléjate del árbol, mide la distancia hasta el tronco y el ángulo con el que ves la copa (con una app de clinómetro del móvil).",
        "campos": [
            {"id": "met", "etiqueta": "Método", "tipo": "opciones", "valor": "sombra",
             "opciones": [("sombra", "Con la sombra y un palo"), ("ang", "Con la distancia y el ángulo")]},
            {"id": "hp", "etiqueta": "Altura del palo", "valor": 1, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"met": {"sombra": "Altura del palo", "ang": None}}},
            {"id": "sp", "etiqueta": "Sombra del palo", "valor": 1.5, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"met": {"sombra": "Sombra del palo", "ang": None}}},
            {"id": "sa", "etiqueta": "Sombra del árbol", "valor": 15, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"met": {"sombra": "Sombra del árbol (desde el tronco)", "ang": None}}},
            {"id": "d", "etiqueta": "Distancia al tronco", "valor": 20, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"met": {"sombra": None, "ang": "Distancia al tronco"}}},
            {"id": "a", "etiqueta": "Ángulo hasta la copa", "valor": 30, "paso": "any", "min": 0, "max": 89, "unidad": "°",
             "segun": {"met": {"sombra": None, "ang": "Ángulo hasta la copa"}}},
            {"id": "ojo", "etiqueta": "Altura de tus ojos", "valor": 1.6, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"met": {"sombra": None, "ang": "Altura de tus ojos (o del móvil)"}}},
        ],
        "calculo": r"""
var h;
if (v.met === "ang") {
  if (!(v.d > 0)) return "Pon la distancia hasta el tronco en metros.";
  if (!(v.a > 0) || v.a >= 90) return "Pon el ángulo hasta la copa, entre 0 y 90 grados.";
  if (isNaN(v.ojo) || v.ojo < 0) return "Pon la altura de tus ojos.";
  h = v.d * Math.tan(v.a * Math.PI / 180) + v.ojo;
  return [["Altura del árbol (m)", h, "num"], ["Altura sobre tus ojos (m)", h - v.ojo, "num"]];
}
if (!(v.hp > 0) || !(v.sp > 0) || !(v.sa > 0)) return "Pon la altura y la sombra del palo y la sombra del árbol.";
h = v.hp * v.sa / v.sp;
return [["Altura del árbol (m)", h, "num"], ["Altura del sol sobre el horizonte (°)", Math.atan(v.hp / v.sp) * 180 / Math.PI, "num"]];
""",
        "explicacion": """
<h2>Con la sombra</h2>
<p>A la misma hora, el sol forma el mismo ángulo con el palo y con el árbol, así que sus alturas y sus sombras son proporcionales (es el método de Tales):</p>
<code class="formula">altura del árbol = altura del palo · sombra del árbol / sombra del palo</code>
<p>Ejemplo: un palo de 1 m da 1,5 m de sombra y el árbol, 15 m. El árbol mide 1 · 15 / 1,5 = <strong>10 m</strong>.</p>
<h2>Con el ángulo</h2>
<p>Desde donde estás, la copa se ve con un ángulo sobre la horizontal. La tangente de ese ángulo por la distancia al tronco da la altura por encima de tus ojos; luego se suma la altura de tus ojos:</p>
<code class="formula">altura = distancia · tan(ángulo) + altura de los ojos</code>
<p>Ejemplo: a 20 m del tronco, con un ángulo de 30° y los ojos a 1,6 m: 20 · 0,577 + 1,6 = 13,15 m.</p>
<h2>Consejos para medir bien</h2>
<ul>
<li>Mide la sombra del árbol desde el centro del tronco hasta la punta de la sombra de la copa, en terreno llano.</li>
<li>Con el método del ángulo, el error es menor si te colocas a una distancia parecida a la altura del árbol (ángulo cercano a 45°).</li>
<li>Si el terreno tiene pendiente, mide desde el mismo nivel que la base del tronco.</li>
</ul>
""",
        "faq": [
            ("¿Cómo mido el ángulo sin aparatos?", "Con el truco del lápiz o de la escuadra de 45°: si te alejas hasta ver la copa justo por la hipotenusa de una escuadra con un cateto horizontal, la altura del árbol es tu distancia al tronco más la altura de tus ojos."),
            ("¿A qué hora mido la sombra?", "A cualquiera con sol, siempre que midas la del palo y la del árbol a la vez. Evita el amanecer y el atardecer: las sombras son tan largas que cuesta ver dónde acaban."),
        ],
        "relacionadas": ["arboles-sombra-tiempo", "edad-arbol-perimetro", "pendiente-terreno-riego"],
    },
    {
        "slug": "edad-arbol-perimetro",
        "titulo": "Calcular la edad de un árbol por el perímetro del tronco",
        "titulo_seo": "¿Cuántos años tiene un árbol? Calcula su edad aproximada por el perímetro del tronco",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima la edad de un árbol sin cortarlo midiendo el perímetro del tronco a 1,30 m del suelo, según crezca aislado, en bosque o sea de crecimiento rápido.",
        "palabras": ["edad de un arbol", "cuantos años tiene un arbol", "calcular edad arbol perimetro", "regla de mitchell", "edad arbol sin cortarlo", "perimetro tronco edad"],
        "intro": "Mide con una cinta el contorno del tronco a 1,30 m del suelo (la altura del pecho). Elige cómo crece el árbol: el resultado es una estimación, no la edad exacta.",
        "campos": [
            {"id": "p", "etiqueta": "Perímetro del tronco a 1,30 m", "valor": 250, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "cre", "etiqueta": "Cómo crece", "tipo": "opciones", "valor": "2.5",
             "opciones": [("2.5", "Aislado, con la copa libre (parque, campo, jardín)"), ("1.25", "En bosque, alineado en una calle o de crecimiento lento (tejo, encina, olivo)"), ("5", "Muy rápido (chopo, sauce, eucalipto, secuoya joven)")]},
        ],
        "calculo": r"""
if (!(v.p > 0)) return "Pon el perímetro del tronco en centímetros.";
var c = Number(v.cre);
if (!(c > 0)) return "Elige cómo crece el árbol.";
var e = v.p / c;
return [["Edad aproximada (años)", e, "int"], ["Horquilla probable (años)", Math.round(e * 0.75) + " a " + Math.round(e * 1.25), "texto"],
        ["Diámetro del tronco (cm)", v.p / Math.PI, "num"], ["Crecimiento del perímetro (cm/año)", c, "num"]];
""",
        "explicacion": """
<h2>La regla de Mitchell</h2>
<p>El dendrólogo británico Alan Mitchell observó que la mayoría de los árboles con la copa bien desarrollada engordan el perímetro del tronco unos 2,5 cm al año. En un bosque, donde compiten por la luz, o en especies lentas, el ritmo baja a la mitad, unos 1,25 cm al año. Algunas especies muy rápidas pueden llegar a 5 cm al año en su juventud.</p>
<code class="formula">edad ≈ perímetro a 1,30 m (cm) / crecimiento anual del perímetro (cm)</code>
<h2>Ejemplo</h2>
<p>Un árbol aislado con 250 cm de perímetro: 250 / 2,5 = <strong>unos 100 años</strong>. El mismo perímetro en un árbol de bosque indicaría unos 200 años.</p>
<h2>Límites de la estimación</h2>
<p>Es una regla práctica: el clima, el suelo, el agua y las podas cambian mucho el crecimiento, y los árboles muy viejos engordan más despacio. Por eso se da una horquilla del ±25 %. La edad exacta solo se conoce contando los anillos con una barrena de Pressler o en un tocón, o con documentos de cuándo se plantó.</p>
""",
        "faq": [
            ("¿Por qué se mide a 1,30 m?", "Es la altura normalizada en selvicultura (diámetro a la altura del pecho). Más abajo, el ensanchamiento de las raíces daría un perímetro mayor del real."),
            ("¿Y si el tronco se divide antes de 1,30 m?", "Mide justo por debajo de donde se separa, o mide cada tronco y usa como perímetro la raíz cuadrada de la suma de sus cuadrados."),
            ("¿Sirve para palmeras?", "No. Las palmeras no engordan el tronco con los años como los árboles: su edad se estima por la altura del estípite o por las cicatrices de las hojas."),
        ],
        "relacionadas": ["arboles-sombra-tiempo", "altura-arbol-sombra", "marco-plantacion"],
    },
    {
        "slug": "mezcla-gasolina-aceite-2t",
        "titulo": "Mezcla de gasolina y aceite para motores de dos tiempos",
        "titulo_seo": "Mezcla 2 tiempos: cuánto aceite por litro de gasolina (50:1, 40:1, 25:1)",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los mililitros de aceite que lleva la gasolina para una motosierra, desbrozadora, moto o barca de dos tiempos según la proporción 50:1, 40:1 o 25:1.",
        "palabras": ["mezcla 2 tiempos", "mezcla 50 1", "cuanto aceite por litro de gasolina", "mezcla motosierra", "mezcla desbrozadora", "proporcion 40 1"],
        "intro": "Mira en el manual o en el depósito de la máquina la proporción de mezcla (por ejemplo 50:1, que significa 50 partes de gasolina por 1 de aceite) y pon cuántos litros de gasolina vas a mezclar.",
        "campos": [
            {"id": "l", "etiqueta": "Gasolina", "valor": 5, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "r", "etiqueta": "Proporción gasolina : aceite", "valor": 50, "paso": "any", "min": 1, "unidad": ": 1"},
        ],
        "calculo": r"""
if (!(v.l > 0)) return "Pon los litros de gasolina.";
if (!(v.r >= 10) || v.r > 150) return "Pon la proporción de la mezcla (el primer número de 50:1, entre 10 y 150).";
var ml = v.l * 1000 / v.r;
return [["Aceite (ml)", ml, "int"], ["Aceite por litro de gasolina (ml)", 1000 / v.r, "num"],
        ["Porcentaje de aceite sobre la gasolina", 100 / v.r, "pct"], ["Mezcla total (litros)", v.l + ml / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La proporción indica cuántas partes de gasolina van por cada parte de aceite. Para saber el aceite, se dividen los mililitros de gasolina entre el primer número:</p>
<code class="formula">aceite (ml) = litros de gasolina · 1.000 / proporción</code>
<h2>Ejemplo</h2>
<p>5 litros de gasolina a 50:1: 5.000 / 50 = <strong>100 ml de aceite</strong>, es decir, 20 ml por litro (un 2 %). A 40:1 serían 125 ml y a 25:1, 200 ml.</p>
<h2>Tabla rápida por litro de gasolina</h2>
<ul>
<li>100:1 → 10 ml</li>
<li>50:1 → 20 ml</li>
<li>40:1 → 25 ml</li>
<li>33:1 → 30 ml</li>
<li>25:1 → 40 ml</li>
<li>20:1 → 50 ml</li>
</ul>
<h2>Consejos</h2>
<ul>
<li>Usa siempre la proporción del fabricante y aceite específico para motores de 2 tiempos (los sintéticos suelen ir a 50:1).</li>
<li>En un bidón homologado, echa la mitad de la gasolina, luego el aceite y después el resto de la gasolina. Agita antes de cada uso.</li>
<li>Prepara solo lo que vayas a gastar en un mes o dos: la gasolina mezclada pierde propiedades.</li>
</ul>
""",
        "faq": [
            ("¿Qué pasa si echo poco aceite?", "El motor se lubrica mal, se calienta y el pistón puede griparse. Es peor quedarse corto que pasarse."),
            ("¿Y si echo demasiado?", "Hace más humo, ensucia la bujía y el escape y pierde algo de potencia, pero no suele romper el motor. Corrige la mezcla añadiendo gasolina."),
            ("¿Qué gasolina uso?", "Gasolina sin plomo de 95 octanos, salvo que el fabricante indique otra. Hay también mezclas ya preparadas que duran más tiempo sin estropearse."),
        ],
        "relacionadas": ["potencia-motosierra-cortacesped", "dosis-fitosanitario", "lena-estereo-kilos"],
    },
    {
        "slug": "litros-deposito-cilindrico-horizontal",
        "titulo": "Calculadora de litros de un depósito cilíndrico horizontal",
        "titulo_seo": "Litros que quedan en un depósito cilíndrico horizontal según la altura del líquido",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los litros de un depósito cilíndrico tumbado (gasóleo, agua) midiendo la altura del líquido con una varilla, y cuánto falta para llenarlo.",
        "palabras": ["litros deposito cilindrico horizontal", "calcular litros deposito gasoil", "deposito tumbado litros varilla", "volumen cilindro horizontal parcialmente lleno", "cuantos litros quedan en el deposito", "tabla litros deposito"],
        "intro": "Mide el diámetro interior y el largo del depósito, y la altura del líquido metiendo una varilla por la boca de arriba hasta el fondo. Sirve para depósitos con los extremos planos.",
        "campos": [
            {"id": "d", "etiqueta": "Diámetro interior", "valor": 100, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "l", "etiqueta": "Largo del depósito", "valor": 200, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h", "etiqueta": "Altura del líquido (lo que moja la varilla)", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "pr", "etiqueta": "Precio por litro (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/l", "ayuda": "Por ejemplo, el del gasóleo, para saber cuánto cuesta llenarlo."},
        ],
        "calculo": r"""
if (!(v.d > 0) || !(v.l > 0)) return "Pon el diámetro y el largo del depósito.";
if (isNaN(v.h) || v.h < 0) return "Pon la altura del líquido.";
if (v.h > v.d) return "La altura del líquido no puede ser mayor que el diámetro.";
var r = v.d / 2, h = v.h;
function vol(h) { return v.l * (r * r * Math.acos((r - h) / r) - (r - h) * Math.sqrt(Math.max(0, 2 * r * h - h * h))) / 1000; }
var tot = Math.PI * r * r * v.l / 1000, hay = vol(h), falta = tot - hay;
var out = [["Litros que hay", hay, "num"], ["Capacidad total (litros)", tot, "num"], ["Litros que faltan para llenarlo", falta, "num"], ["Porcentaje lleno", hay / tot * 100, "pct"]];
if (v.pr > 0) out.push(["Coste de llenarlo", falta * v.pr, "eur"]);
for (var k = 1; k <= 3; k++) out.push(["A " + (v.d * k / 4).toFixed(1).replace(".0", "").replace(".", ",") + " cm de altura (" + (k * 25) + " % del diámetro), litros", vol(v.d * k / 4), "num"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un depósito tumbado los litros no son proporcionales a la altura: los primeros y los últimos centímetros tienen poco volumen, y los del centro, mucho. Se calcula el área del segmento de círculo mojado y se multiplica por el largo:</p>
<code class="formula">área = r² · arccos((r − h) / r) − (r − h) · √(2·r·h − h²)<br>litros = área (cm²) · largo (cm) / 1.000</code>
<p>donde r es el radio interior y h la altura del líquido.</p>
<h2>Ejemplo</h2>
<p>Un depósito de 1 m de diámetro y 2 m de largo tiene 1.570,8 litros de capacidad. Si la varilla sale mojada 30 cm, hay <strong>396,3 litros</strong> (el 25,2 %), aunque la altura sea el 30 % del diámetro. Faltan 1.174,5 litros para llenarlo.</p>
<h2>Cómo medir bien</h2>
<p>Mide el diámetro por dentro o resta dos veces el grosor de la chapa. Mete la varilla en vertical por el centro del depósito y comprueba que está nivelado: si está inclinado, mide en el centro del largo. Si los extremos son abombados, el depósito tiene algo más de capacidad de la que sale aquí.</p>
""",
        "faq": [
            ("¿Por qué a media altura no tengo la mitad de los litros… o sí?", "A media altura sí: justo la mitad. Pero a un cuarto de la altura solo hay un 19,6 % y a tres cuartos un 80,4 %, por la forma redonda."),
            ("¿Sirve para un depósito vertical?", "No: en uno vertical los litros son proporcionales a la altura. Basta con π · r² · altura."),
            ("¿Y si el depósito es de 1.000 litros y me sale otra cosa?", "Los depósitos comerciales suelen tener los fondos abombados y una capacidad nominal redondeada. Ajusta el largo hasta que la capacidad total coincida con la de la placa y después mide."),
        ],
        "relacionadas": ["deposito-agua-lluvia", "estanque-bomba-caudal", "pozo-agua-litros"],
    },
    {
        "slug": "pozo-agua-litros",
        "titulo": "Calculadora de los litros de agua de un pozo",
        "titulo_seo": "Cuántos litros de agua tiene un pozo y cuánto tarda la bomba en vaciarlo",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos litros de agua hay en un pozo según su diámetro y la altura del agua, y cuánto tarda la bomba en vaciarlo teniendo en cuenta lo que se recupera.",
        "palabras": ["litros de agua de un pozo", "cuanta agua tiene mi pozo", "volumen pozo agua", "tiempo vaciar pozo bomba", "recuperacion pozo litros hora", "calcular agua pozo"],
        "intro": "Mide el diámetro interior del pozo y la altura de la columna de agua: la profundidad hasta el fondo menos la profundidad hasta la superficie del agua. Pon el caudal de la bomba y, si lo sabes, cuánto se recupera el pozo por hora.",
        "campos": [
            {"id": "d", "etiqueta": "Diámetro interior del pozo", "valor": 1.2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "h", "etiqueta": "Altura de la columna de agua", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "q", "etiqueta": "Caudal de la bomba", "valor": 50, "paso": "any", "min": 0, "unidad": "l/min"},
            {"id": "rec", "etiqueta": "Recuperación del pozo (opcional)", "valor": 600, "paso": "any", "min": 0, "unidad": "l/h"},
        ],
        "calculo": r"""
if (!(v.d > 0) || !(v.h > 0)) return "Pon el diámetro del pozo y la altura del agua.";
var L = Math.PI * Math.pow(v.d / 2, 2) * v.h * 1000, pm = Math.PI * Math.pow(v.d / 2, 2) * 1000;
var out = [["Litros de agua en el pozo", L, "num"], ["Metros cúbicos", L / 1000, "num"], ["Litros por cada metro de altura", pm, "num"]];
if (v.q > 0) {
  var rec = v.rec > 0 ? v.rec / 60 : 0, neto = v.q - rec;
  out.push(["Sin recuperación, se vacía en (minutos)", L / v.q, "num"]);
  if (rec > 0) {
    if (neto <= 0) out.push(["Con la recuperación", "El pozo se recupera tan rápido como bombeas: no llega a vaciarse.", "texto"]);
    else out.push(["Con la recuperación, se vacía en (minutos)", L / neto, "num"], ["Agua que sacas hasta vaciarlo (litros)", L / neto * v.q, "num"]);
  }
}
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un pozo es un cilindro: el agua que contiene es el área del círculo por la altura del agua. Mientras bombeas, el pozo se va llenando por las paredes y el fondo a su ritmo de recuperación.</p>
<code class="formula">litros = π · (diámetro / 2)² · altura del agua · 1.000<br>tiempo para vaciarlo = litros / (caudal de la bomba − recuperación)</code>
<h2>Ejemplo</h2>
<p>Un pozo de 1,2 m de diámetro con 3 m de agua tiene π · 0,6² · 3 = 3,39 m³: <strong>3.393 litros</strong>, unos 1.131 litros por cada metro. Una bomba de 50 l/min lo vacía en 68 minutos; si el pozo se recupera 600 l/h (10 l/min), tarda unos 85 minutos y sacas 4.241 litros.</p>
<h2>Cómo saber la recuperación</h2>
<p>Bombea un rato, para la bomba y mide cuánto sube el agua en una hora. Multiplica esos metros por los litros por metro de altura: esa es la recuperación en litros por hora. Cambia mucho entre verano e invierno.</p>
""",
        "faq": [
            ("¿Cómo mido la altura del agua?", "Baja una cuerda con un peso hasta que toque el agua y apunta la profundidad; después, hasta el fondo. La diferencia es la columna de agua."),
            ("¿Conviene vaciar el pozo del todo?", "No: la bomba no debe trabajar en seco y al vaciarlo puede arrastrar arena. Deja siempre un margen de agua por encima de la aspiración."),
            ("¿Y si el pozo es cuadrado?", "Multiplica el lado por el lado por la altura del agua (en metros) y por 1.000 para tener los litros."),
        ],
        "relacionadas": ["litros-deposito-cilindrico-horizontal", "pendiente-terreno-riego", "goteo-tiempo-riego", "deposito-agua-lluvia"],
    },
    {
        "slug": "riego-macetas-frecuencia",
        "titulo": "Calculadora de riego de macetas: cuánta agua y cada cuántos días",
        "titulo_seo": "Cuánto y cada cuánto regar una maceta según su tamaño y la época",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos litros echar a una maceta en cada riego y cada cuántos días regarla según su tamaño, la planta, la época del año y dónde está.",
        "palabras": ["cuanto regar una maceta", "cada cuanto regar plantas", "riego macetas verano", "litros agua maceta", "frecuencia de riego", "regar plantas en maceta", "riego terraza"],
        "intro": "Pon el diámetro y la altura de la maceta, y elige el tipo de planta, la época y dónde está. Es una guía para empezar: antes de regar, mete un dedo en la tierra; si los primeros centímetros están secos, toca regar.",
        "campos": [
            {"id": "d", "etiqueta": "Diámetro de la maceta (arriba)", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h", "etiqueta": "Altura de la maceta", "valor": 28, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "forma", "etiqueta": "Forma", "tipo": "opciones", "valor": "cono",
             "opciones": [("cono", "Más estrecha abajo (la habitual)"), ("cil", "Recta (cilíndrica)"), ("cuad", "Cuadrada o jardinera (el diámetro es el lado)")]},
            {"id": "pl", "etiqueta": "Tipo de planta", "tipo": "opciones", "valor": "normal",
             "opciones": [("cactus", "Cactus y suculentas"), ("medit", "Aromáticas y mediterráneas (romero, lavanda)"), ("normal", "Plantas de flor y ornamentales"), ("huerto", "Hortalizas (tomate, pimiento, lechuga)")]},
            {"id": "ep", "etiqueta": "Época", "tipo": "opciones", "valor": "verano",
             "opciones": [("verano", "Verano"), ("prim", "Primavera u otoño"), ("inv", "Invierno")]},
            {"id": "luz", "etiqueta": "Dónde está", "tipo": "opciones", "valor": "sol",
             "opciones": [("sol", "Exterior a pleno sol"), ("semi", "Exterior en semisombra"), ("int", "Interior")]},
            {"id": "n", "etiqueta": "Número de macetas iguales", "valor": 1, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.d > 0) || !(v.h > 0)) return "Pon el diámetro y la altura.";
var V = v.forma === "cuad" ? v.d * v.d * v.h / 1000 : Math.PI * v.d * v.d / 4 * v.h / 1000 * (v.forma === "cono" ? 0.771 : 1);
var dosis = V * 0.25;
var dias = {verano: 2, prim: 4, inv: 8}[v.ep] * {cactus: 3, medit: 1.5, normal: 1, huerto: 0.7}[v.pl] * {sol: 0.8, semi: 1, int: 1.3}[v.luz] * Math.min(1.6, Math.max(0.6, Math.pow(V / 10, 0.3)));
var cada = Math.max(1, Math.round(dias)), n = Math.max(1, Math.round(v.n || 1));
return [["Agua en cada riego (litros)", dosis, "num"], ["Regar cada", cada === 1 ? "día" : cada + " días", "texto"], ["Volumen de tierra de la maceta (litros)", V, "num"],
        ["Agua a la semana (litros)", dosis * 7 / cada * n, "num"], ["Agua al mes (litros)", dosis * 30 / cada * n, "num"]];
""",
        "explicacion": """
<h2>Cuánta agua en cada riego</h2>
<p>Una maceta se riega bien cuando el agua moja toda la tierra y empieza a salir un poco por el agujero de abajo. En un sustrato normal eso es aproximadamente la cuarta parte de su volumen:</p>
<code class="formula">volumen = π · D² / 4 · altura (· 0,77 si es más estrecha abajo)<br>agua por riego ≈ 25 % del volumen</code>
<h2>Cada cuántos días</h2>
<p>Se parte de una frecuencia orientativa para una maceta de 10 litros con plantas de flor en semisombra: cada 2 días en verano, cada 4 en primavera y otoño y cada 8 en invierno. Se multiplica por 3 en cactus y suculentas, por 1,5 en mediterráneas y por 0,7 en hortalizas; por 0,8 a pleno sol y por 1,3 en interior. Las macetas pequeñas se secan antes: la frecuencia se ajusta con (volumen / 10)<sup>0,3</sup>.</p>
<h2>Ejemplo</h2>
<p>Una maceta de 30 cm de diámetro y 28 cm de alto, más estrecha abajo, tiene unos 15,3 litros de tierra. Necesita unos <strong>3,8 litros por riego</strong>. Con una planta de flor a pleno sol en verano, toca regar cada 2 días: unos 13 litros a la semana.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una guía para empezar, no un calendario fijo: el viento, el tipo de maceta (el barro seca más que el plástico) y el sustrato cambian mucho el resultado. Más plantas mueren por exceso de riego que por falta: si la tierra sigue húmeda a 2-3 cm de profundidad, espera un día más. En verano, riega a primera hora o al atardecer.</p>
""",
        "faq": [
            ("¿Es mejor regar poco cada día o mucho de vez en cuando?", "Mucho de vez en cuando: un riego que empapa toda la tierra hace que las raíces crezcan hacia abajo. Los riegos cortos solo mojan la superficie."),
            ("¿Hay que dejar el agua en el plato?", "No. Vacía el plato unos 15-30 minutos después de regar, salvo en pleno verano con plantas que beben mucho. El agua estancada pudre las raíces."),
            ("¿Cuánto se riegan los cactus en invierno?", "Muy poco o nada si están en exterior y hace frío: una vez al mes o menos. Con la calculadora saldrá un riego cada 3-4 semanas, y aun así comprueba que la tierra esté totalmente seca."),
        ],
        "relacionadas": ["tierra-macetas-litros", "riego-jardin-litros", "goteo-tiempo-riego", "necesidades-riego-eto"],
    },
    {
        "slug": "sombreo-malla-invernadero",
        "titulo": "Calculadora de malla de sombreo para invernadero o pérgola",
        "titulo_seo": "Malla de sombreo: porcentaje recomendado y metros para invernadero o pérgola",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los metros cuadrados de malla de sombreo para un invernadero, túnel o pérgola y el porcentaje de sombra que conviene según el cultivo o el uso.",
        "palabras": ["malla de sombreo", "porcentaje malla sombreo", "malla sombreo invernadero", "cuantos metros de malla", "malla ocultacion pergola", "sombreo huerto verano", "malla 50 sombra"],
        "intro": "Elige qué vas a cubrir y para qué, y pon sus medidas. Verás el porcentaje de sombreo recomendado y cuánta malla comprar, con un margen en cada lado para atarla.",
        "campos": [
            {"id": "uso", "etiqueta": "Para qué es", "tipo": "opciones", "valor": "hort",
             "opciones": [("hort", "Hortalizas de verano (tomate, pimiento, pepino)"), ("hoja", "Lechugas, espinacas y hojas"), ("plant", "Semilleros, plantones y esquejes"), ("sombra", "Plantas de sombra (helechos, orquídeas, hostas)"), ("pers", "Zona de estar, pérgola o aparcamiento")]},
            {"id": "est", "etiqueta": "Qué vas a cubrir", "tipo": "opciones", "valor": "plano",
             "opciones": [("plano", "Techo plano (pérgola, umbráculo)"), ("tunel", "Invernadero de túnel (arco)")]},
            {"id": "l", "etiqueta": "Largo", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "alt", "etiqueta": "Altura de los laterales a cubrir (0 si no)", "valor": 0, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"est": {"tunel": None}}},
            {"id": "ext", "etiqueta": "¿Cubrir también los dos extremos del túnel?", "tipo": "opciones", "valor": "no",
             "opciones": [("no", "No"), ("si", "Sí")],
             "segun": {"est": {"plano": None}}},
            {"id": "mg", "etiqueta": "Margen por cada lado para atarla", "valor": 20, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
var U = {hort: [30, 40], hoja: [40, 50], plant: [50, 50], sombra: [60, 70], pers: [70, 90]}[v.uso];
if (!(v.l > 0) || !(v.a > 0)) return "Pon el largo y el ancho.";
var m = (v.mg || 0) / 100, ancho, largo = v.l + 2 * m, extra = 0;
if (v.est === "tunel") { ancho = Math.PI * v.a / 2 + 2 * m; if (v.ext === "si") extra = 2 * Math.PI * v.a * v.a / 8; }
else { ancho = v.a + 2 * m; if (v.alt > 0) extra = 2 * (v.l + v.a) * v.alt; }
var techo = ancho * largo;
var rec = U[0] === U[1] ? U[0] + " %" : U[0] + " – " + U[1] + " %";
return [["Malla necesaria (m²)", techo + extra, "num"], ["Sombreo recomendado", rec, "texto"], ["Pieza para el techo", largo.toFixed(2).replace(".", ",") + " m × " + ancho.toFixed(2).replace(".", ",") + " m", "texto"],
        [v.est === "tunel" ? "Malla para los extremos (m²)" : "Malla para los laterales (m²)", extra, "num"], ["Luz que deja pasar", (100 - U[1]) + " – " + (100 - U[0]) + " %", "texto"]];
""",
        "explicacion": """
<h2>Qué porcentaje de sombreo elegir</h2>
<p>El porcentaje indica cuánta luz para la malla: una del 40 % deja pasar el 60 % del sol. Como guía orientativa:</p>
<ul><li>Hortalizas de fruto en verano (tomate, pimiento, pepino): 30-40 %. Necesitan mucha luz; la malla solo evita quemaduras y golpes de calor.</li>
<li>Lechugas, espinacas y hojas: 40-50 %, para que no se suban a flor con el calor.</li>
<li>Semilleros, plantones y esquejes: en torno al 50 %.</li>
<li>Plantas de sombra (helechos, orquídeas, hostas): 60-70 %.</li>
<li>Personas, coches y zonas de estar: 70-90 %.</li></ul>
<h2>Cuánta malla hace falta</h2>
<code class="formula">techo plano = (largo + 2·margen) · (ancho + 2·margen)<br>túnel: ancho del arco = π · ancho / 2 + 2·margen · extremos = 2 · π · ancho² / 8<br>laterales = 2 · (largo + ancho) · altura</code>
<p>En un túnel se supone un arco semicircular, el más habitual. Si tu túnel es más bajo, el arco real será algo más corto: mídelo con una cinta de un lado al otro por encima para afinar.</p>
<h2>Ejemplo</h2>
<p>Una pérgola de 5 × 4 m con 20 cm de margen en cada lado necesita una pieza de 5,40 × 4,40 m: <strong>23,76 m²</strong>. Para un huerto de tomates bajo esa pérgola, conviene una malla del 30-40 %.</p>
<h2>Cómo interpretarlo</h2>
<p>En climas muy soleados (el sur de España en julio y agosto) se puede subir un escalón de sombreo; en zonas nubladas, bajarlo. La malla de color claro refleja más calor que la negra, que se calienta. Retírala en otoño para no quitar luz cuando las plantas la necesitan.</p>
""",
        "faq": [
            ("¿Malla negra, verde o blanca?", "La negra es la más común y barata. La verde se integra mejor en jardines. La blanca o aluminizada refleja el sol y deja la zona algo más fresca, por eso se usa mucho en invernaderos."),
            ("¿Las mallas de sombreo se estiran?", "Muy poco, pero se tensan con el viento. Pon ojales o refuerzos cada 50 cm y deja un margen para atarla, sin tensarla del todo, para que no se rasgue en un temporal."),
            ("¿Cuánto bajan la temperatura?", "Bajo una malla del 50 % la temperatura del aire puede bajar unos grados, y la de las hojas y el suelo bastante más, porque reciben menos sol directo."),
        ],
        "relacionadas": ["invernadero-calefaccion", "vallado-finca", "produccion-huerto"],
    },
    {
        "slug": "abono-cesped-dosis",
        "titulo": "Calculadora de abono para el césped: kilos según los metros",
        "titulo_seo": "¿Cuánto abono echar al césped? Kilos según los m² y el nitrógeno",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de abono echar al césped según los metros cuadrados, el porcentaje de nitrógeno del saco y la dosis por aplicación, y cuánto al año.",
        "palabras": ["abono cesped cantidad", "cuanto abono echar al cesped", "gramos abono cesped m2", "abonar cesped kilos", "dosis nitrogeno cesped", "abono npk cesped", "sacos de abono cesped"],
        "intro": "Pon los metros de césped y los tres números del saco de abono (N-P-K, por ejemplo 20-5-10). La dosis se calcula por el nitrógeno, que es lo que más necesita el césped. Elige una dosis normal si no sabes cuál.",
        "campos": [
            {"id": "m2", "etiqueta": "Superficie de césped", "valor": 100, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "n", "etiqueta": "Nitrógeno del abono (primer número, N)", "valor": 20, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "p", "etiqueta": "Fósforo del abono (segundo número, P₂O₅)", "valor": 5, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "k", "etiqueta": "Potasio del abono (tercer número, K₂O)", "valor": 10, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "dosis", "etiqueta": "Dosis de nitrógeno por aplicación", "tipo": "opciones", "valor": "4",
             "opciones": [("2.5", "Baja: 2,5 g de N por m² (abono de liberación rápida, césped poco exigente)"), ("4", "Normal: 4 g de N por m²"), ("5", "Alta: 5 g de N por m² (liberación lenta, césped muy pisado)")]},
            {"id": "ap", "etiqueta": "Aplicaciones al año", "valor": 4, "paso": 1, "min": 1, "max": 12},
            {"id": "saco", "etiqueta": "Peso del saco", "valor": 25, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.m2 > 0)) return "Pon los metros cuadrados de césped.";
if (!(v.n > 0)) return "El abono tiene que llevar nitrógeno: pon el primer número del saco.";
var d = parseFloat(v.dosis), gm2 = d / (v.n / 100), kg = gm2 * v.m2 / 1000, anual = kg * (v.ap > 0 ? v.ap : 1);
var out = [["Abono por aplicación (kg)", kg, "num"], ["Gramos de abono por m²", gm2, "num"], ["Abono al año (kg)", anual, "num"],
           ["Nitrógeno al año (g por m²)", d * (v.ap > 0 ? v.ap : 1), "num"],
           ["Fósforo P₂O₅ por aplicación (g por m²)", gm2 * v.p / 100, "num"], ["Potasio K₂O por aplicación (g por m²)", gm2 * v.k / 100, "num"]];
if (v.saco > 0) out.push(["Sacos al año", Math.round(anual / v.saco * 10) / 10, "num"]);
if (d * v.ap > 25) out.push(["Aviso", "Más de 25 g de nitrógeno por m² al año es demasiado para casi cualquier césped: reduce la dosis o las aplicaciones.", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los servicios de extensión agraria recomiendan abonar el césped por el nitrógeno: entre 2,5 y 5 gramos de nitrógeno por metro cuadrado en cada aplicación, y entre 10 y 25 g al año según el tipo de césped y el uso. Como el saco indica el porcentaje de nitrógeno:</p>
<code class="formula">g de abono por m² = g de N por m² / (N % / 100) &nbsp;·&nbsp; kg totales = g/m² × m² / 1.000</code>
<p>El fósforo y el potasio que aportas salen de multiplicar los gramos de abono por el segundo y el tercer número del saco.</p>
<h2>Ejemplo</h2>
<p>100 m² de césped con un abono 20-5-10 y una dosis normal de 4 g de N por m²: 4 / 0,20 = 20 g de abono por m², es decir, <strong>2 kg por aplicación</strong>. Con 4 aplicaciones al año son 8 kg: un tercio de un saco de 25 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el saco trae instrucciones, síguelas: la dosis cambia con el tipo de abono (los de liberación lenta admiten más de una vez). Reparte el abono con una abonadora o a voleo en dos pasadas cruzadas y riega después para que no queme la hierba. Abona en primavera y otoño, que es cuando más crece el césped de clima templado, y evita los meses de más calor.</p>
""",
        "faq": [
            ("¿Cuántos gramos de abono por metro cuadrado echo al césped?", "Con un abono del 20 % de nitrógeno, unos 20 g por m² en cada aplicación (un puñado generoso). Con un abono más concentrado, menos; con uno orgánico, de pocas unidades de nitrógeno, bastante más."),
            ("¿Cuántas veces al año hay que abonar el césped?", "Entre 3 y 5 veces en un césped normal: a principios de primavera, a finales de primavera, a finales de verano y en otoño. Un césped poco pisado puede bastar con 2."),
            ("¿Qué pasa si echo demasiado abono?", "El césped amarillea o se quema por exceso de sales, crece demasiado y el nitrógeno sobrante acaba en el agua subterránea. Más no es mejor."),
        ],
        "relacionadas": ["abono-npk", "semillas-cesped", "riego-jardin-litros", "tepe-cesped-rollos"],
    },
    {
        "slug": "secado-lena-tiempo",
        "titulo": "Calculadora de cuánto tarda en secarse la leña",
        "titulo_seo": "¿Cuánto tarda en secarse la leña? Meses según la especie y cómo se apila",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos meses tarda en secarse la leña de encina, roble, pino, olivo y otras especies según cómo la cortes y la apiles, y desde cuándo podrás quemarla.",
        "palabras": ["cuanto tarda en secarse la leña", "secado leña", "leña seca meses", "secar leña encina", "secar leña roble", "como secar leña", "humedad leña"],
        "intro": "Elige la especie, si la leña está partida, su largo y dónde la apilas, y pon la fecha en que se cortó. El resultado es una estimación para un clima templado o mediterráneo: lo seguro es medir la humedad con un higrómetro antes de quemarla.",
        "campos": [
            {"id": "esp", "etiqueta": "Especie", "tipo": "opciones", "valor": "18",
             "opciones": [("6", "Chopo o álamo"), ("8", "Pino"), ("8b", "Abedul"), ("9", "Fresno"), ("12", "Eucalipto"), ("12b", "Haya"), ("12c", "Castaño"), ("15", "Roble"), ("18", "Encina"), ("18b", "Olivo"), ("18c", "Almendro o frutales")]},
            {"id": "part", "etiqueta": "Cómo está la leña", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Partida en trozos"), ("1.6", "Troncos enteros sin partir")]},
            {"id": "largo", "etiqueta": "Largo de los trozos", "tipo": "opciones", "valor": "0.9",
             "opciones": [("0.9", "25 a 35 cm (para estufa)"), ("1", "40 a 50 cm (para chimenea)"), ("1.25", "1 metro")]},
            {"id": "lugar", "etiqueta": "Dónde se apila", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Al aire, separada del suelo y con techo"), ("1.2", "Al aire, sin cubrir"), ("1.35", "A la sombra o con poca ventilación"), ("1.6", "En un cuarto o garaje cerrado")]},
            {"id": "f", "etiqueta": "Fecha en que se cortó", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var base = parseFloat(v.esp), m = base * parseFloat(v.part) * parseFloat(v.largo) * parseFloat(v.lugar);
var out = [["Tiempo de secado estimado (meses)", m, "num"], ["Rango orientativo (meses)", (Math.round(m * 0.8 * 10) / 10 + " a " + Math.round(m * 1.25 * 10) / 10).replace(/\./g, ","), "texto"]];
var p = String(v.f).split("-");
if (p.length === 3) {
  var d = new Date(Date.UTC(+p[0], +p[1] - 1, +p[2]));
  if (!isNaN(d.getTime())) {
    var dias = Math.round(m * 30.44);
    var fin = new Date(d.getTime() + dias * 86400000);
    var meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
    out.push(["Lista para quemar, aproximadamente", meses[fin.getUTCMonth()] + " de " + fin.getUTCFullYear(), "texto"]);
  }
}
out.push(["Humedad objetivo", "Por debajo del 20 % (la leña recién cortada tiene entre el 40 % y el 55 %)", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La leña recién cortada tiene entre un 40 % y un 55 % de agua. Para que arda bien, caliente y no ensucie la chimenea, debe bajar del 20 %, el límite de la clase de leña seca M20 de la norma de biocombustibles sólidos (UNE-EN ISO 17225-5). Se parte de unos meses típicos para cada especie, partida, en trozos de 40-50 cm y apilada al aire con techo, y se ajusta:</p>
<code class="formula">meses = meses de la especie × factor de partido × factor de largo × factor del lugar</code>
<p>Meses de base: chopo 6; pino y abedul 8; fresno 9; eucalipto, haya y castaño 12; roble 15; encina, olivo y frutales 18. Los troncos sin partir tardan un 60 % más, los trozos cortos un 10 % menos y los de un metro un 25 % más. A la sombra o sin ventilación se seca un 35 % más despacio y en un cuarto cerrado un 60 % más.</p>
<h2>Ejemplo</h2>
<p>Encina partida en trozos de 33 cm, apilada al aire con techo: 18 × 1 × 0,9 × 1 = <strong>16,2 meses</strong>. Si se cortó en enero, estará lista hacia la primavera del año siguiente, a tiempo para el otro invierno.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: el clima manda. En zonas secas y con viento la leña seca antes; en zonas húmedas, bastante después. Un higrómetro de leña cuesta poco: clávalo en una cara recién partida de un trozo del centro de la pila. Por encima del 25 % todavía no está lista.</p>
""",
        "faq": [
            ("¿Cómo sé si la leña está seca?", "Lo más fiable es un higrómetro (menos del 20 %). Sin él: la leña seca pesa menos, tiene grietas en los extremos, la corteza se suelta y al golpear dos trozos suena hueco, no sordo."),
            ("¿Cuál es la mejor forma de apilar la leña?", "Partida, separada del suelo con palés o listones, en filas con hueco entre ellas, en un sitio soleado y con viento, y con un techo que tape solo la parte de arriba para que no se moje pero ventile por los lados."),
            ("¿Qué pasa si quemo leña verde?", "Da mucho menos calor, porque gran parte de la energía se gasta en evaporar el agua, hace humo y deja alquitrán (creosota) en el tubo de la chimenea, que puede provocar un incendio."),
        ],
        "relacionadas": ["lena-poder-calorifico", "lena-estereo-kilos", "potencia-motosierra-cortacesped"],
    },
    {
        "slug": "caudal-bomba-riego-altura",
        "titulo": "Calculadora de bomba de riego: potencia según el caudal y la altura",
        "titulo_seo": "Potencia de la bomba de riego según caudal, altura y metros de tubería",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula la altura manométrica y la potencia en kW y CV que necesita la bomba de riego según el caudal, el desnivel, la tubería y la presión de los emisores.",
        "palabras": ["potencia bomba riego", "que bomba necesito para regar", "altura manometrica bomba", "calcular bomba de agua", "caudal y altura bomba", "cv bomba riego", "bomba para goteo"],
        "intro": "Pon el caudal que necesitas, el desnivel desde el agua hasta el punto más alto de riego, la tubería y la presión que piden los goteros o aspersores. La calculadora suma las pérdidas por rozamiento en la tubería.",
        "campos": [
            {"id": "q", "etiqueta": "Caudal de riego", "valor": 3, "paso": "any", "min": 0, "unidad": "m³/h"},
            {"id": "h", "etiqueta": "Desnivel desde el nivel del agua hasta el punto más alto", "valor": 10, "paso": "any", "unidad": "m"},
            {"id": "L", "etiqueta": "Longitud de la tubería principal", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "d", "etiqueta": "Diámetro interior de la tubería", "valor": 27, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "pres", "etiqueta": "Presión que necesitan los emisores", "tipo": "opciones", "valor": "2",
             "opciones": [("1", "Goteo: 1 bar"), ("1.5", "Goteo o microaspersión: 1,5 bar"), ("2", "Difusores: 2 bar"), ("3", "Aspersores: 3 bar"), ("4", "Aspersores grandes o cañón: 4 bar")]},
            {"id": "ef", "etiqueta": "Rendimiento de la bomba", "valor": 50, "paso": "any", "min": 10, "max": 90, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.q > 0)) return "Pon el caudal en metros cúbicos por hora.";
if (!(v.d > 0) || !(v.L >= 0)) return "Pon el diámetro interior y la longitud de la tubería.";
if (!(v.ef > 0)) return "Pon el rendimiento de la bomba (si no lo sabes, un 50 %).";
var Q = v.q / 3600, D = v.d / 1000;
var hf = 10.67 * v.L * Math.pow(Q, 1.852) / (Math.pow(140, 1.852) * Math.pow(D, 4.87));
var hl = hf * 1.1;
var hp = parseFloat(v.pres) * 10.2;
var H = v.h + hl + hp;
var vel = Q / (Math.PI * D * D / 4);
var Ph = 1000 * 9.81 * Q * H / 1000, Pe = Ph / (v.ef / 100);
var out = [["Altura manométrica total (m)", H, "num"], ["Potencia de la bomba (kW)", Pe, "num"], ["Potencia de la bomba (CV)", Pe / 0.7355, "num"],
           ["Con un 20 % de margen (kW)", Pe * 1.2, "num"], ["Pérdidas en la tubería (m)", hl, "num"], ["Altura por la presión de los emisores (m)", hp, "num"],
           ["Velocidad del agua en la tubería (m/s)", vel, "num"], ["Caudal (litros por minuto)", v.q * 1000 / 60, "num"]];
if (vel > 2) out.push(["Aviso", "El agua va a más de 2 m/s: la tubería es estrecha para este caudal y las pérdidas son grandes. Usa un diámetro mayor.", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La bomba tiene que subir el agua, vencer el rozamiento de la tubería y llegar con presión a los emisores. Todo se suma en metros de columna de agua (altura manométrica):</p>
<code class="formula">H = desnivel + pérdidas + presión (bar) × 10,2 &nbsp;·&nbsp; P (kW) = 9,81 × Q (m³/s) × H / rendimiento</code>
<p>Las pérdidas de la tubería se calculan con la fórmula de Hazen-Williams para tubo de polietileno o PVC (C = 140), y se añade un 10 % por codos, válvulas y filtros. 1 CV son 0,7355 kW.</p>
<h2>Ejemplo</h2>
<p>3 m³/h de riego por difusores (2 bar) en un punto 10 m por encima del agua, con 100 m de tubería de 27 mm de diámetro interior: las pérdidas son de unos 10,8 m y la altura total de unos 41,2 m. Con una bomba del 50 % de rendimiento hacen falta unos <strong>0,67 kW</strong> (0,91 CV); con un 20 % de margen, unos 0,81 kW, así que conviene una bomba de 1,1 kW (1,5 CV).</p>
<h2>Cómo interpretarlo</h2>
<p>Con la altura y el caudal, busca en la curva de la bomba que el punto de trabajo (3 m³/h a 41 m, en el ejemplo) quede dentro de su zona buena: no basta con mirar los CV. Si la bomba aspira desde un pozo, el desnivel se cuenta desde el nivel del agua, no desde la bomba, y las bombas de superficie no aspiran más de unos 7 metros. Para tuberías de polietileno, el diámetro interior es menor que el nominal: un tubo de 32 mm tiene entre 26 y 28 mm por dentro.</p>
""",
        "faq": [
            ("¿Qué es la altura manométrica?", "La altura total que la bomba es capaz de dar al agua, contando el desnivel, el rozamiento en la tubería y la presión con la que tiene que salir. Es el dato que aparece en las curvas de las bombas."),
            ("¿Qué presión necesitan los goteros y los aspersores?", "Los goteros suelen trabajar a 1-1,5 bar (los autocompensantes, entre 0,5 y 4), los difusores de jardín a unos 2 bar y los aspersores de turbina entre 2,5 y 4 bar. Lo indica el fabricante."),
            ("¿Cómo sé el caudal que necesito?", "Suma el caudal de los emisores que riegan a la vez: por ejemplo, 300 goteros de 4 L/h son 1.200 L/h, es decir, 1,2 m³/h. Si no da, divide el riego en sectores."),
        ],
        "relacionadas": ["goteo-tiempo-riego", "pluviometria-aspersion", "pendiente-terreno-riego", "pozo-agua-litros"],
    },
    {
        "slug": "consumo-agua-animales-granja",
        "titulo": "Calculadora de agua que beben los animales de granja",
        "titulo_seo": "Litros de agua al día de vacas, ovejas, cabras, cerdos, caballos y gallinas",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos litros de agua beben al día y al mes tus vacas, ovejas, cabras, cerdos, caballos, conejos o gallinas, y qué depósito necesitas.",
        "palabras": ["cuanta agua bebe una vaca", "litros agua oveja dia", "consumo agua animales", "agua gallinas al dia", "cuanta agua bebe un caballo", "deposito agua ganado", "bebedero ganado litros"],
        "intro": "Elige el animal, cuántos tienes, el tiempo que hace y los días de reserva que quieres tener en el depósito. Los consumos son medios para animales adultos; ten siempre agua limpia a su disposición y vigila que no falte en verano.",
        "campos": [
            {"id": "an", "etiqueta": "Animal", "tipo": "opciones", "valor": "oveja",
             "opciones": [("vacaleche", "Vaca de leche"), ("vacacarne", "Vaca de carne o novillo"), ("caballo", "Caballo"), ("burro", "Burro"), ("oveja", "Oveja"), ("ovejalac", "Oveja o cabra dando leche"), ("cabra", "Cabra"),
                          ("cerdo", "Cerdo de engorde"), ("cerda", "Cerda con lechones"), ("conejo", "Conejo"), ("gallina", "Gallina")]},
            {"id": "n", "etiqueta": "Número de animales", "valor": 20, "paso": 1, "min": 0},
            {"id": "clima", "etiqueta": "Tiempo", "tipo": "opciones", "valor": "1",
             "opciones": [("0.8", "Fresco o invierno"), ("1", "Templado"), ("1.5", "Calor (más de 30 °C)")]},
            {"id": "dias", "etiqueta": "Días de reserva en el depósito", "valor": 3, "paso": "any", "min": 0, "unidad": "días"},
        ],
        "calculo": r"""
var t = {vacaleche: [100, "80 a 150"], vacacarne: [40, "30 a 55"], caballo: [35, "25 a 45"], burro: [18, "15 a 25"], oveja: [6, "4 a 8"], ovejalac: [9, "7 a 12"], cabra: [6, "4 a 8"],
         cerdo: [8, "6 a 10"], cerda: [25, "20 a 30"], conejo: [0.35, "0,25 a 0,5"], gallina: [0.25, "0,2 a 0,3"]};
var a = t[v.an];
if (!(v.n > 0)) return "Pon cuántos animales tienes.";
var f = parseFloat(v.clima), uno = a[0] * f, dia = uno * v.n;
var out = [["Agua al día (litros)", dia, "int"], ["Por animal y día (litros)", uno, "num"], ["Agua al mes (m³)", dia * 30 / 1000, "num"],
           ["Rango habitual por animal, tiempo templado (litros/día)", a[1], "texto"]];
if (v.dias > 0) out.push(["Depósito para " + String(v.dias).replace(".", ",") + " días (litros)", dia * v.dias, "int"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica un consumo medio por animal adulto, el número de animales y un factor por el tiempo que hace:</p>
<code class="formula">litros al día = consumo medio × animales × factor de clima (0,8 fresco · 1 templado · 1,5 calor)</code>
<p>Consumos medios usados (litros al día, tiempo templado): vaca de leche 100; vaca de carne 40; caballo 35; burro 18; oveja y cabra 6, y 9 si dan leche; cerdo de engorde 8; cerda con lechones 25; conejo 0,35; gallina 0,25. Son valores orientativos de las guías de manejo ganadero; la producción de leche, el tamaño, la comida (el pasto verde lleva mucha agua, el pienso seco nada) y la temperatura los cambian mucho.</p>
<h2>Ejemplo</h2>
<p>20 ovejas en tiempo templado: 6 × 20 = <strong>120 litros al día</strong>, 3,6 m³ al mes. Para tener 3 días de reserva hace falta un depósito de al menos 360 litros. Con calor, 180 litros al día.</p>
<h2>Cómo interpretarlo</h2>
<p>Calcula el depósito y los bebederos para el día más caluroso, no para la media. Una vaca de leche de alta producción puede pasar de 150 litros al día en verano. Los bebederos tienen que dar el agua deprisa: las vacas beben mucho de golpe después del ordeño. Si los animales comen pasto fresco, beben menos.</p>
""",
        "faq": [
            ("¿Cuánta agua bebe una vaca al día?", "Una vaca de leche, entre 80 y 150 litros, unos 4 o 5 litros por cada litro de leche que da. Una vaca de carne o un novillo, entre 30 y 55 litros, y bastante más con calor."),
            ("¿Cuánta agua beben las gallinas?", "Unos 250 ml al día cada una, aproximadamente el doble de lo que comen en pienso. Con calor pueden beber el doble."),
            ("¿Cuánta agua necesita un caballo?", "Entre 25 y 45 litros al día en reposo; con trabajo o calor, hasta 60 o más."),
        ],
        "relacionadas": ["pienso-ganado-consumo", "gallinas-huevos", "deposito-agua-lluvia", "heno-pacas-animales"],
    },
    {
        "slug": "purin-dosis-hectarea",
        "titulo": "Calculadora de purín por hectárea según el nitrógeno",
        "titulo_seo": "Dosis de purín por hectárea: m³ según el nitrógeno y límite de 170 kg N",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los metros cúbicos de purín o estiércol líquido por hectárea para aportar el nitrógeno que necesita el cultivo, y cuántas cisternas son.",
        "palabras": ["purin por hectarea", "dosis purin nitrogeno", "cuantos m3 de purin por hectarea", "purin cerdo nitrogeno", "170 kg nitrogeno zona vulnerable", "estiercol liquido dosis", "cisternas purin"],
        "intro": "Pon el nitrógeno que quieres aportar, lo que lleva tu purín por metro cúbico y qué parte aprovecha el cultivo. Verás los m³ por hectárea, el total y las cisternas.",
        "campos": [
            {"id": "n", "etiqueta": "Nitrógeno útil que necesita el cultivo", "valor": 100, "paso": "any", "min": 0, "unidad": "kg N/ha"},
            {"id": "riq", "etiqueta": "Nitrógeno total del purín", "valor": 5, "paso": "any", "min": 0, "unidad": "kg N/m³"},
            {"id": "ef", "etiqueta": "Nitrógeno que aprovecha el cultivo el primer año", "valor": 70, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "ha", "etiqueta": "Superficie", "valor": 10, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "cis", "etiqueta": "Capacidad de la cisterna", "valor": 15, "paso": "any", "min": 0, "unidad": "m³"},
        ],
        "calculo": r"""
if (!(v.n > 0) || !(v.riq > 0)) return "Pon el nitrógeno que necesitas y el que lleva el purín por m³.";
if (!(v.ef > 0) || v.ef > 100) return "El nitrógeno aprovechable tiene que estar entre 1 % y 100 %.";
var dosis = v.n / (v.riq * v.ef / 100), ntot = dosis * v.riq;
var out = [["Dosis de purín (m³/ha)", dosis, "num"], ["Nitrógeno total aplicado (kg N/ha)", ntot, "num"]];
if (v.ha > 0) { out.push(["Purín total (m³)", dosis * v.ha, "num"]); if (v.cis > 0) out.push(["Cisternas necesarias", Math.ceil(dosis * v.ha / v.cis - 1e-9), "int"]); }
out.push(["Dosis máxima con 170 kg N/ha (m³/ha)", 170 / v.riq, "num"]);
out.push(["Zona vulnerable a nitratos", ntot > 170 ? "Supera el límite general de 170 kg de N de estiércoles por hectárea y año: reduce la dosis o completa con abono mineral." : "Dentro del límite general de 170 kg de N de estiércoles por hectárea y año.", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>No todo el nitrógeno del purín está disponible el primer año: una parte se pierde como amoniaco al aplicarlo y otra está en forma orgánica y se libera despacio. Por eso la dosis se calcula con el nitrógeno aprovechable:</p>
<code class="formula">m³/ha = N útil necesario / (N total del purín × % aprovechable)</code>
<p>El nitrógeno total aplicado es la dosis por la riqueza del purín, y es el que cuenta para el límite legal.</p>
<h2>Ejemplo</h2>
<p>Para aportar 100 kg de N útil con un purín de 5 kg N/m³ del que se aprovecha el 70 %: 100 / (5 × 0,70) = <strong>28,6 m³/ha</strong>, que suponen 143 kg de N total. En 10 ha son 286 m³, 20 cisternas de 15 m³.</p>
<h2>El límite en zonas vulnerables</h2>
<p>El Real Decreto 47/2022 (anexo 3) fija para las zonas vulnerables a la contaminación por nitratos un máximo de estiércol que contenga 170 kg de nitrógeno por hectárea y año. Las comunidades autónomas pueden concretarlo en sus programas de actuación, así que consulta el de tu zona.</p>
<h2>Cómo saber la riqueza de tu purín</h2>
<p>Varía mucho con la especie, la alimentación y el agua de limpieza: el purín de cerdo suele estar entre 3 y 7 kg N/m³ y el de vacuno entre 2 y 5. Lo mejor es un análisis o un medidor rápido de conductividad o densidad calibrado para tu tipo de purín.</p>
""",
        "faq": [
            ("¿Qué porcentaje de nitrógeno aprovecha el cultivo?", "Depende del momento y la forma de aplicación. Con purín enterrado o aplicado con tubos colgantes justo antes de sembrar puede rondar el 60-80 %; con abanico en superficie y sin enterrar se pierde mucho más."),
            ("¿El límite de 170 kg es para todo el abonado?", "No. Es el nitrógeno que procede de estiércoles y purines. El resto del abonado se ajusta al plan de abonado y a las necesidades del cultivo que fije tu comunidad autónoma."),
            ("¿Cuándo no se puede echar purín?", "Los programas de actuación de cada comunidad marcan periodos prohibidos, distancias a cauces y pozos y límites en terrenos helados, encharcados o con mucha pendiente."),
        ],
        "relacionadas": ["estiercol-dosis", "abono-npk", "rendimiento-cosecha-hectarea", "dosis-fitosanitario"],
    },
    {
        "slug": "tierra-bancal-elevado",
        "titulo": "Calculadora de tierra para un bancal elevado: litros de tierra, compost y relleno",
        "titulo_seo": "Cuánta tierra necesita un bancal elevado: litros de tierra, compost y sacos",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los litros de tierra, compost, aireante y relleno de ramas para llenar un bancal elevado o una mesa de cultivo, y cuántos sacos son.",
        "palabras": ["tierra bancal elevado", "cuanta tierra para un bancal", "litros bancal elevado", "llenar bancal elevado", "relleno bancal ramas", "mesa de cultivo sustrato", "sacos de tierra bancal"],
        "intro": "Pon las medidas interiores del bancal y qué parte del fondo rellenarás con ramas o troncos. Verás cuánta tierra, compost y aireante comprar.",
        "campos": [
            {"id": "l", "etiqueta": "Largo interior", "valor": 200, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "a", "etiqueta": "Ancho interior", "valor": 100, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h", "etiqueta": "Altura a llenar", "valor": 60, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "rel", "etiqueta": "Parte del fondo con ramas, troncos o restos de poda", "valor": 30, "paso": "any", "min": 0, "max": 80, "unidad": "%"},
            {"id": "mez", "etiqueta": "Mezcla de sustrato", "tipo": "opciones", "valor": "60-30-10",
             "opciones": [("60-30-10", "60 % tierra, 30 % compost, 10 % aireante"), ("50-50-0", "50 % tierra, 50 % compost"), ("40-40-20", "40 % tierra, 40 % compost, 20 % aireante")]},
            {"id": "saco", "etiqueta": "Tamaño del saco", "valor": 50, "paso": "any", "min": 0, "unidad": "L"},
        ],
        "calculo": r"""
if (!(v.l > 0) || !(v.a > 0) || !(v.h > 0)) return "Pon el largo, el ancho y la altura del bancal.";
if (!(v.rel >= 0) || v.rel > 80) return "La parte de relleno tiene que estar entre 0 % y 80 %.";
var tot = v.l * v.a * v.h / 1000, relleno = tot * v.rel / 100, sus = (tot - relleno) * 1.1;
var p = v.mez.split("-").map(parseFloat);
var out = [["Volumen del bancal (L)", tot, "int"], ["Relleno de ramas y troncos (L)", relleno, "int"],
           ["Sustrato a comprar, con un 10 % por asentamiento (L)", sus, "int"],
           ["Tierra vegetal (L)", sus * p[0] / 100, "int"], ["Compost o estiércol maduro (L)", sus * p[1] / 100, "int"]];
if (p[2] > 0) out.push(["Aireante: perlita, arena gruesa o fibra de coco (L)", sus * p[2] / 100, "int"]);
if (v.saco > 0) out.push(["Sacos de sustrato en total", Math.ceil(sus / v.saco - 1e-9), "int"]);
out.push(["Volumen en m³", tot / 1000, "num"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El volumen del bancal es largo × ancho × altura. Con las medidas en centímetros, dividir entre 1.000 da litros. En bancales altos se suele llenar el fondo con ramas, troncos y restos de poda (al estilo del cultivo hügel): ahorra tierra, drena y se va convirtiendo en humus.</p>
<code class="formula">Sustrato (L) = volumen × (1 − % de relleno) × 1,10</code>
<p>El 10 % extra compensa lo que se asienta la tierra el primer mes. El sustrato se reparte según la mezcla elegida.</p>
<h2>Ejemplo</h2>
<p>Un bancal de 200 × 100 cm lleno hasta 60 cm tiene 1.200 litros. Con un 30 % de ramas (360 L), quedan 840 L, que con el 10 % de asentamiento son <strong>924 L</strong> de sustrato: unos 554 L de tierra, 277 L de compost y 92 L de aireante. Son 19 sacos de 50 L.</p>
<h2>Consejos</h2>
<p>Deja al menos 30-40 cm de tierra buena encima del relleno para que las raíces tengan sitio. En mesas de cultivo poco profundas (20-30 cm) no pongas relleno. Cada año repón con 3-5 cm de compost lo que se ha asentado.</p>
""",
        "faq": [
            ("¿Qué pongo en el fondo de un bancal elevado?", "Ramas gruesas y troncos abajo, luego ramas finas y restos de poda, y encima hojas o césped cortado. Evita maderas tratadas y plantas enfermas."),
            ("¿Cuánto pesa la tierra de un bancal?", "La tierra húmeda pesa entre 1,2 y 1,6 kg por litro. Un bancal de 1.000 litros puede superar la tonelada, así que en terrazas consulta antes cuánto peso aguanta."),
            ("¿Sirve tierra del jardín?", "Sí, si es suelta y sin malas hierbas. Mezclarla con compost mejora la estructura y los nutrientes."),
        ],
        "relacionadas": ["tierra-macetas-litros", "compost-proporcion", "acolchado-mulching-volumen", "produccion-huerto"],
    },
    {
        "slug": "riego-arboles-frutales",
        "titulo": "Calculadora de riego de árboles frutales: litros por árbol según la copa y el mes",
        "titulo_seo": "Cuánta agua necesita un árbol frutal: litros al día y a la semana según el mes",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los litros de agua al día y a la semana que necesita un árbol frutal según el diámetro de la copa, el tipo de árbol y el mes.",
        "palabras": ["riego arboles frutales", "cuanta agua necesita un arbol frutal", "litros por arbol", "riego frutales verano", "riego goteo frutales", "regar limonero litros", "riego olivo litros"],
        "intro": "Pon el diámetro de la copa, el tipo de árbol, el mes y cómo riegas. Si conoces la evapotranspiración (ETo) de tu zona, ponla para afinar.",
        "campos": [
            {"id": "d", "etiqueta": "Diámetro de la copa", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "kc", "etiqueta": "Tipo de árbol", "tipo": "opciones", "valor": "0.8",
             "opciones": [("0.8", "Frutal de hueso o pepita (melocotonero, manzano, peral, ciruelo…)"), ("0.65", "Cítrico (naranjo, limonero, mandarino)"), ("0.7", "Almendro, nogal o higuera"), ("0.55", "Olivo")]},
            {"id": "mes", "etiqueta": "Mes", "tipo": "opciones", "valor": "6.5",
             "opciones": [("1", "Enero"), ("1.5", "Febrero"), ("2.5", "Marzo"), ("3.5", "Abril"), ("4.5", "Mayo"), ("5.5", "Junio"), ("6.5", "Julio"), ("5.6", "Agosto"), ("4", "Septiembre"), ("2.4", "Octubre"), ("1.4", "Noviembre"), ("0.9", "Diciembre")]},
            {"id": "eto", "etiqueta": "ETo de tu zona (0 = usar la orientativa del mes)", "valor": 0, "paso": "any", "min": 0, "unidad": "mm/día"},
            {"id": "ef", "etiqueta": "Sistema de riego", "tipo": "opciones", "valor": "0.9",
             "opciones": [("0.9", "Goteo"), ("0.75", "Microaspersión"), ("0.6", "Manguera o alcorque a mano")]},
        ],
        "calculo": r"""
if (!(v.d > 0)) return "Pon el diámetro de la copa del árbol.";
if (!(v.eto >= 0)) return "La ETo no puede ser negativa (pon 0 para usar la del mes).";
var eto = v.eto > 0 ? v.eto : parseFloat(v.mes), kc = parseFloat(v.kc), ef = parseFloat(v.ef);
var area = Math.PI * Math.pow(v.d / 2, 2), neto = eto * kc * area, bruto = neto / ef;
return [["Litros al día por árbol", bruto, "num"], ["Litros a la semana por árbol", bruto * 7, "int"], ["Litros al mes por árbol", bruto * 30, "int"],
        ["Agua que consume el árbol (L/día, sin pérdidas)", neto, "num"], ["Superficie de la copa (m²)", area, "num"], ["ETo usada (mm/día)", eto, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un árbol consume agua según el clima (la evapotranspiración de referencia, ETo), su tipo (coeficiente de cultivo, Kc) y la superficie que sombrea su copa. Un milímetro de agua sobre un metro cuadrado es un litro:</p>
<code class="formula">Litros/día = ETo × Kc × π × (diámetro / 2)² / eficiencia del riego</code>
<p>La ETo orientativa de cada mes corresponde a un clima mediterráneo de interior (de unos 1 mm/día en invierno a 6,5 en julio). Para afinar, usa la ETo de tu estación agroclimática más cercana (en España, la red SiAR del Ministerio de Agricultura o el servicio de tu comunidad).</p>
<h2>Ejemplo</h2>
<p>Un frutal de hueso con una copa de 3 m (7,07 m²) en julio: 6,5 × 0,8 × 7,07 = 36,8 L/día que consume. Con goteo (eficiencia del 90 %) hay que aportar <strong>40,8 litros al día</strong>, unos 286 a la semana.</p>
<h2>Cómo interpretarlo</h2>
<p>Resta la lluvia útil de los días que llueva. Los árboles jóvenes, con poca copa, necesitan poca agua pero más a menudo. Los coeficientes son medios de la temporada: el olivo y el almendro aguantan bien un riego deficitario, mientras que los frutales de hueso necesitan más agua en el engorde del fruto.</p>
""",
        "faq": [
            ("¿Cada cuánto riego un frutal?", "Con goteo, en verano, a diario o cada dos días. A mano, mejor riegos profundos una o dos veces por semana repartiendo los litros semanales."),
            ("¿Dónde pongo los goteros?", "Bajo la proyección de la copa, no pegados al tronco: ahí están las raíces que absorben. Para árboles adultos se usan 4 a 8 goteros en anillo."),
            ("¿Hay que regar en invierno?", "Los árboles de hoja caduca casi no consumen en invierno. Los cítricos y el olivo sí necesitan algo si no llueve en semanas."),
        ],
        "relacionadas": ["necesidades-riego-eto", "goteo-tiempo-riego", "riego-jardin-litros", "marco-plantacion"],
    },
{
        "slug": "rendimiento-aceite-aceituna",
        "titulo": "Calculadora de aceite que sale de la aceituna (rendimiento)",
        "titulo_seo": "Cuántos litros de aceite salen de 100 kg de aceitunas según el rendimiento",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos y los litros de aceite de oliva que salen de tus aceitunas según el rendimiento de la almazara, y cuántos kilos hacen falta para un litro.",
        "palabras": ["rendimiento aceituna aceite", "cuantos litros de aceite salen de 100 kilos de aceitunas", "rendimiento graso aceituna", "kilos de aceituna por litro de aceite", "calcular aceite almazara", "rendimiento olivar"],
        "intro": "Pon los kilos de aceituna que llevas a la almazara y el rendimiento (el porcentaje de aceite que te da). Si lo sabes, añade el precio del aceite para ver lo que vale.",
        "campos": [
            {"id": "kg", "etiqueta": "Aceituna", "valor": 1000, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "r", "etiqueta": "Rendimiento en aceite", "valor": 20, "paso": "any", "min": 0, "max": 40, "unidad": "%",
             "ayuda": "El que te da la almazara: suele estar entre el 15 % y el 25 %, más alto a final de campaña."},
            {"id": "pr", "etiqueta": "Precio del aceite (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/L"},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Pon los kilos de aceituna.";
if (!(v.r > 0) || v.r > 40) return "El rendimiento tiene que estar entre 0 % y 40 %.";
var kgA = v.kg * v.r / 100, L = kgA / 0.916;
var out = [["Aceite (kg)", kgA, "num"], ["Aceite (litros)", L, "num"],
           ["Aceituna por cada litro de aceite (kg)", v.kg / L, "num"], ["Litros de aceite por cada 100 kg de aceituna", L / v.kg * 100, "num"]];
if (v.pr > 0) out.push(["Valor del aceite (€)", L * v.pr, "eur"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>rendimiento</strong> es el porcentaje del peso de la aceituna que sale como aceite en la almazara. Como el aceite pesa menos que el agua (su densidad es de unos 0,916 kg por litro), un kilo de aceite son algo más de un litro:</p>
<code class="formula">Aceite (kg) = kilos de aceituna × rendimiento / 100<br>Aceite (litros) = aceite (kg) / 0,916</code>
<h2>Ejemplo</h2>
<p>1.000 kg de aceituna con un rendimiento del 20 % dan 200 kg de aceite, que son 200 / 0,916 = <strong>218 litros</strong>. Hacen falta unos 4,6 kg de aceituna para cada litro.</p>
<h2>De qué depende el rendimiento</h2>
<p>La variedad, el riego, la madurez y la humedad de la aceituna. Al principio de la campaña la aceituna tiene más agua y rinde menos (15–18 %), aunque da un aceite más verde y afrutado; al final, ya madura y más seca, puede pasar del 22–25 %. Hay que distinguir el <em>rendimiento graso</em> (todo el aceite que contiene la aceituna, medido en laboratorio) del <em>rendimiento industrial</em> (el que realmente sale en la almazara), que es algo menor.</p>
""",
        "faq": [
            ("¿Cuántos litros de aceite salen de 100 kg de aceitunas?", "Entre 16 y 27 litros, según el rendimiento: con un 20 %, unos 22 litros."),
            ("¿Cuántos kilos de aceitunas hacen falta para un litro de aceite?", "Entre 4 y 6 kg. Con un rendimiento del 20 % son unos 4,6 kg."),
            ("¿Por qué la almazara me da menos de lo calculado?", "Puede descontar la maquila (lo que cobra por molturar, a veces en aceite) o aplicar el rendimiento industrial en lugar del graso. Pregunta cómo hace la liquidación."),
        ],
        "relacionadas": ["rendimiento-cosecha-hectarea", "marco-plantacion", "produccion-huerto", "dosis-fitosanitario"],
    },
    {
        "slug": "tierra-nivelar-terreno",
        "titulo": "Calculadora de tierra para nivelar o rellenar un terreno",
        "titulo_seo": "Cuántos m³ de tierra necesito para rellenar o nivelar un terreno",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los m³ y las toneladas de tierra para rellenar o nivelar una parcela según su tamaño, la profundidad y la compactación, y los camiones necesarios.",
        "palabras": ["tierra para rellenar terreno", "metros cubicos de tierra", "nivelar terreno tierra", "cuanta tierra necesito", "rellenar parcela tierra", "camiones de tierra", "calcular m3 tierra"],
        "intro": "Pon el largo y el ancho de la zona y cuánto hay que rellenar en el punto más bajo y en el más alto. Si el relleno es igual en todas partes, pon la misma cifra en los dos.",
        "campos": [
            {"id": "l", "etiqueta": "Largo", "valor": 20, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "h1", "etiqueta": "Relleno en la parte que menos necesita", "valor": 10, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h2", "etiqueta": "Relleno en la parte que más necesita", "valor": 50, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "comp", "etiqueta": "Extra por compactación", "valor": 20, "paso": "any", "min": 0, "max": 50, "unidad": "%",
             "ayuda": "La tierra suelta baja al asentarse: suele calcularse un 15–25 % más."},
            {"id": "cam", "etiqueta": "Capacidad del camión", "valor": 8, "paso": "any", "min": 0, "unidad": "m³"},
        ],
        "calculo": r"""
if (!(v.l > 0) || !(v.a > 0)) return "Pon el largo y el ancho de la zona.";
if (!(v.h1 >= 0) || !(v.h2 >= 0) || v.h1 + v.h2 <= 0) return "Pon cuánto hay que rellenar.";
if (!(v.comp >= 0)) return "El extra por compactación no puede ser negativo.";
var area = v.l * v.a, hm = (v.h1 + v.h2) / 2 / 100, vc = area * hm, vs = vc * (1 + v.comp / 100);
var out = [["Superficie (m²)", area, "num"], ["Relleno medio (cm)", hm * 100, "num"],
           ["Volumen del hueco a rellenar (m³)", vc, "num"], ["Tierra suelta a pedir (m³)", vs, "num"],
           ["Peso aproximado (toneladas)", vs * 1.4, "num"]];
if (v.cam > 0) out.push(["Viajes de camión", Math.ceil(vs / v.cam), "int"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Si el terreno baja de forma uniforme de un lado a otro, el relleno medio es la media entre el punto que menos necesita y el que más. El volumen es la superficie por ese relleno medio, y a eso se le suma un extra porque la tierra suelta se asienta y pierde volumen al compactarse:</p>
<code class="formula">Volumen = largo × ancho × (relleno mínimo + relleno máximo) / 2<br>Tierra a pedir = volumen × (1 + compactación / 100)</code>
<p>El peso se estima con una densidad de 1,4 toneladas por metro cúbico de tierra suelta; la tierra húmeda o arcillosa pesa más (hasta 1,8 t/m³).</p>
<h2>Ejemplo</h2>
<p>Una parcela de 20 × 10 m que necesita 10 cm de relleno en un extremo y 50 cm en el otro: el relleno medio es de 30 cm y el hueco, 200 × 0,30 = 60 m³. Con un 20 % de extra por compactación hay que pedir <strong>72 m³</strong> de tierra, unas 100 toneladas: 9 viajes de un camión de 8 m³.</p>
<h2>Consejos</h2>
<p>Si el terreno es irregular, divídelo en zonas, calcula cada una por separado y súmalas. Extiende y compacta la tierra en capas de 20–30 cm (con rodillo o pisón, y regando un poco) para que no se hunda después. Si vas a sembrar césped o plantar, deja los últimos 10–15 cm de tierra vegetal de buena calidad.</p>
""",
        "faq": [
            ("¿Cuánto pesa un metro cúbico de tierra?", "Entre 1,2 y 1,8 toneladas, según la humedad y el tipo de tierra. La tierra vegetal suelta y seca está en la parte baja del rango."),
            ("¿Cuánto cabe en un camión?", "Un camión de dos ejes lleva unos 6–8 m³ y uno de bañera grande, 15–20 m³. Pregunta al proveedor, porque también hay límite de peso."),
            ("¿Por qué pedir más tierra que el hueco?", "Porque la tierra que llega suelta ocupa más que una vez compactada. Si pides el volumen justo, el terreno quedará más bajo de lo previsto al asentarse."),
        ],
        "relacionadas": ["tierra-bancal-elevado", "pendiente-terreno-riego", "tepe-cesped-rollos", "acolchado-mulching-volumen"],
    },
    {
        "slug": "conejos-cria-produccion",
        "titulo": "Calculadora de producción de una cría de conejos",
        "titulo_seo": "Cría de conejos: gazapos al año, kilos de carne y pienso según las conejas",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los gazapos al año, los kilos de conejo y el pienso que necesita una cría de conejos según el número de conejas y el ritmo de partos.",
        "palabras": ["cria de conejos", "produccion conejos", "cuantos gazapos al año", "pienso conejos consumo", "rentabilidad conejos", "conejas reproductoras", "granja de conejos calculadora"],
        "intro": "Pon el número de conejas reproductoras y los datos de tu manejo. Los valores de partida son orientativos para una cría semiintensiva.",
        "campos": [
            {"id": "c", "etiqueta": "Conejas reproductoras", "valor": 10, "paso": 1, "min": 1},
            {"id": "p", "etiqueta": "Partos por coneja al año", "valor": 6, "paso": "any", "min": 0, "max": 9,
             "ayuda": "Unos 4–5 en cría extensiva, 6 en semiintensiva y 7–8 en intensiva."},
            {"id": "d", "etiqueta": "Gazapos destetados por parto", "valor": 8, "paso": "any", "min": 0},
            {"id": "m", "etiqueta": "Bajas durante el engorde", "valor": 10, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "pv", "etiqueta": "Peso de venta o sacrificio", "valor": 2.1, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ic", "etiqueta": "Pienso por kilo de conejo producido (índice global)", "valor": 3.8, "paso": "any", "min": 0, "unidad": "kg",
             "ayuda": "Incluye el pienso de las madres y los machos; suele estar entre 3,5 y 4,5."},
        ],
        "calculo": r"""
if (!(v.c >= 1)) return "Pon cuántas conejas tienes.";
if (!(v.p > 0) || !(v.d > 0)) return "Pon los partos al año y los gazapos destetados por parto.";
if (!(v.m >= 0) || v.m > 100) return "Las bajas tienen que estar entre 0 % y 100 %.";
if (!(v.pv > 0)) return "Pon el peso de venta.";
var dest = v.c * v.p * v.d, ven = dest * (1 - v.m / 100), kv = ven * v.pv;
return [["Gazapos destetados al año", dest, "int"], ["Conejos para vender o consumir al año", ven, "int"],
        ["Conejos por semana", ven / 52, "num"], ["Kilos de conejo vivo al año", kv, "int"],
        ["Kilos de canal al año (57 %)", kv * 0.57, "int"], ["Pienso al año (kg)", kv * v.ic, "int"],
        ["Pienso al mes (kg)", kv * v.ic / 12, "int"], ["Machos recomendados (1 por cada 8–10 conejas)", Math.ceil(v.c / 10), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La producción sale de multiplicar las conejas por los partos de cada una y por los gazapos que llegan al destete, y descontar las bajas del engorde. El pienso se estima con el índice de conversión global de la granja: los kilos de pienso que se gastan, contando madres, machos y reposición, por cada kilo de conejo que sale vendido.</p>
<code class="formula">Conejos al año = conejas × partos × destetados × (1 − bajas)<br>Pienso = conejos × peso de venta × índice de conversión</code>
<p>El rendimiento a la canal (la carne limpia, sin piel ni vísceras) ronda el 55–60 % del peso vivo; la calculadora usa un 57 %.</p>
<h2>Ejemplo</h2>
<p>10 conejas con 6 partos al año y 8 gazapos destetados por parto dan 480 gazapos. Con un 10 % de bajas quedan <strong>432 conejos</strong>, unos 8 por semana. A 2,1 kg son 907 kg de conejo vivo y unos 517 kg de canal. Con un índice de 3,8 hacen falta unos 3.450 kg de pienso al año, casi 290 kg al mes, y un macho para cubrirlas.</p>
<h2>Cómo interpretarlo</h2>
<p>Son cifras medias. La época del año, las enfermedades, la calidad del pienso y el manejo cambian mucho el resultado. Si vas a vender la carne o tener más que unos pocos animales para casa, consulta en tu comunidad autónoma el registro de la explotación y las normas de sanidad y bienestar animal.</p>
""",
        "faq": [
            ("¿Cuántas crías tiene una coneja al año?", "Con 5–7 partos al año y 8–9 gazapos destetados por parto, entre 40 y 60 gazapos."),
            ("¿Cuánto come un conejo de engorde?", "Desde el destete (unos 35 días) hasta la venta (unos 63–70 días) come entre 5 y 6 kg de pienso en total, alrededor de 120–150 g al día al final."),
            ("¿Cuántos machos necesito?", "Con monta natural, un macho por cada 8–10 conejas, y conviene tener uno de reserva. Con inseminación artificial no hacen falta."),
        ],
        "relacionadas": ["gallinas-huevos", "pienso-ganado-consumo", "gestacion-animales-granja", "consumo-agua-animales-granja"],
    },
    {
        "slug": "poda-lena-olivo-kilos",
        "titulo": "Calculadora de leña de poda de un olivar",
        "titulo_seo": "Cuántos kilos de leña da la poda de un olivar según los olivos y la cosecha",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de restos de poda de un olivar, cuánta leña gruesa y cuánto ramón salen, según el número de olivos y la cosecha media de aceituna.",
        "palabras": ["leña de olivo poda", "kilos de leña por olivo", "restos de poda olivar", "cuanta leña da un olivo", "ramon de olivo kilos", "leña de olivo por hectarea"],
        "intro": "Pon cuántos olivos vas a podar y cuántos kilos de aceituna da cada uno de media al año. Un olivo más productivo es más grande y da más poda.",
        "campos": [
            {"id": "n", "etiqueta": "Número de olivos", "valor": 100, "paso": 1, "min": 1},
            {"id": "kg", "etiqueta": "Cosecha media por olivo", "valor": 30, "paso": "any", "min": 0, "unidad": "kg de aceituna al año"},
            {"id": "pl", "etiqueta": "Parte de leña gruesa", "valor": 33, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "ayuda": "Ramas de más de 5 cm de diámetro. Una poda fuerte o de renovación da más leña gruesa; una poda ligera, casi todo ramón."},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Pon cuántos olivos vas a podar.";
if (!(v.kg > 0)) return "Pon la cosecha media de aceituna por olivo.";
if (!(v.pl >= 0) || v.pl > 100) return "La parte de leña gruesa tiene que estar entre 0 % y 100 %.";
var porOlivo = v.kg * 48 / 30, tot = porOlivo * v.n, le = tot * v.pl / 100;
return [["Restos de poda en total (kg)", tot, "int"], ["Leña gruesa (kg)", le, "int"],
        ["Ramón: ramas finas y hojas (kg)", tot - le, "int"], ["Restos de poda por olivo (kg)", porOlivo, "num"],
        ["Leña gruesa por olivo (kg)", porOlivo * v.pl / 100, "num"]];
""",
        "explicacion": """
<h2>Cómo se estima</h2>
<p>Se parte de los datos de L. Civantos (Delegación de Agricultura de Jaén), recogidos en la revista <em>Agricultura</em> del Ministerio de Agricultura: un olivo con una cosecha media de 30 kg de aceituna al año da en la poda unos <strong>16 kg de leña gruesa y 32 kg de ramón</strong> (ramas de 5 cm de diámetro o menos, con las hojas). Es decir, unos 48 kg de restos, de los que un tercio es leña.</p>
<code class="formula">Restos por olivo ≈ cosecha (kg) × 48 / 30<br>Leña gruesa = restos × % de leña</code>
<p>El cálculo es proporcional a la cosecha, porque un olivo que produce más suele tener más copa y más madera que podar.</p>
<h2>Ejemplo</h2>
<p>100 olivos de 30 kg de cosecha media: 48 × 100 = <strong>4.800 kg de restos</strong>, de los que casi <strong>1.600 kg son leña gruesa</strong> y 3.200 kg ramón.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una cifra orientativa: depende mucho de la variedad, del marco de plantación y de cada cuánto se poda. Un estudio de olivares mediterráneos publicado en la base AGRIS de la FAO encontró de media unos 1,3 t/ha de biomasa seca en poda anual y unos 3 t/ha en poda cada dos años. La leña recién cortada pesa bastante más que seca: pierde buena parte de su agua en los meses de secado. Para pasarla a estéreos o saber cuándo estará seca, usa las calculadoras relacionadas.</p>
""",
        "faq": [
            ("¿Cuánta leña da un olivo?", "Un olivo tradicional que da unos 30 kg de aceituna al año da en la poda unos 16 kg de leña gruesa y el doble de ramón. Un olivo grande y viejo con poda fuerte puede dar mucho más."),
            ("¿Qué es el ramón?", "Las ramas finas (de 5 cm de diámetro o menos) con sus hojas. Se suele triturar y dejar en el suelo como cubierta, o se da al ganado; la leña gruesa se aprovecha para quemar."),
            ("¿Es buena la leña de olivo?", "Sí: es densa, da mucho calor y hace buena brasa, pero necesita secarse bien (alrededor de un año) para arder sin humo."),
        ],
        "relacionadas": ["lena-estereo-kilos", "secado-lena-tiempo", "lena-poder-calorifico", "rendimiento-aceite-aceituna"],
    },
    {
        "slug": "helada-proteccion-cultivos",
        "titulo": "Calculadora de riesgo de helada esta noche",
        "titulo_seo": "¿Va a helar esta noche? Riesgo de helada según la temperatura y el punto de rocío",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima el riesgo de helada esta noche para tus cultivos según la temperatura y la humedad al anochecer, el cielo, el viento y la temperatura crítica.",
        "palabras": ["riesgo de helada", "va a helar esta noche", "prediccion helada cultivos", "punto de rocio helada", "helada huerto", "proteger cultivos helada", "temperatura minima punto de rocio"],
        "intro": "Mira la temperatura y la humedad relativa al anochecer (en tu estación o en la app del tiempo), cómo está el cielo y si hay viento. Pon la temperatura a la que se daña tu cultivo.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura al anochecer", "valor": 6, "paso": "any", "unidad": "°C"},
            {"id": "hr", "etiqueta": "Humedad relativa al anochecer", "valor": 60, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "cielo", "etiqueta": "Cielo esta noche", "tipo": "opciones", "valor": "desp",
             "opciones": [("desp", "Despejado"), ("nub", "Con nubes")]},
            {"id": "vto", "etiqueta": "Viento esta noche", "tipo": "opciones", "valor": "calma",
             "opciones": [("calma", "En calma o casi"), ("vto", "Con viento")]},
            {"id": "tc", "etiqueta": "Temperatura crítica del cultivo", "valor": 0, "paso": "any", "unidad": "°C",
             "ayuda": "A partir de qué temperatura se daña: muchas flores de frutales, entre −1 y −2 °C; tomates y pimientos, 0 °C; lechugas y coles adultas aguantan algo más."},
        ],
        "calculo": r"""
if (!(v.hr > 0) || v.hr > 100) return "La humedad relativa tiene que estar entre 1 % y 100 %.";
if (!(v.t > -40 && v.t < 50)) return "Pon una temperatura razonable.";
var a = 17.62, b = 243.12, g = Math.log(v.hr / 100) + a * v.t / (b + v.t), td = b * g / (a - g);
var nivel = td <= v.tc ? 2 : (td <= v.tc + 2 ? 1 : 0);
var malo = v.cielo === "desp" && v.vto === "calma";
if (!malo) nivel = Math.max(0, nivel - 1);
var txt = ["Bajo", "Moderado: vigila y ten preparada la protección", "Alto: protege el cultivo esta noche"][nivel];
var out = [["Riesgo de daño por helada", txt, "texto"], ["Punto de rocío al anochecer (°C)", td, "num"]];
out.push(["Mínima orientativa (°C)", malo ? "alrededor de " + td.toFixed(1).replace(".", ",") + " °C" : "probablemente por encima de " + td.toFixed(1).replace(".", ",") + " °C", "texto"]);
out.push(["Margen sobre la temperatura crítica (°C)", td - v.tc, "num"]);
if (td <= 0 && malo) out.push(["Tipo de helada probable", "Blanca, con escarcha", "texto"]);
else if (td < v.tc + 2 && td > 0 && malo) out.push(["Aviso", "Con aire muy seco puede helar sin escarcha (helada negra)", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se estima</h2>
<p>En las noches despejadas y sin viento, el suelo y las plantas pierden calor por radiación y el aire se enfría hasta acercarse al <strong>punto de rocío</strong>. Al llegar ahí, el vapor se condensa (rocío o escarcha) y suelta calor, lo que frena la bajada. Por eso una regla clásica de la agrometeorología es que <strong>la mínima de una noche despejada y en calma ronda el punto de rocío del anochecer</strong>. Los métodos de previsión que recoge la FAO en su manual de protección contra heladas parten de esta misma idea, ajustada con datos de cada sitio.</p>
<code class="formula">Punto de rocío (fórmula de Magnus): γ = ln(HR/100) + 17,62·T / (243,12 + T); Td = 243,12·γ / (17,62 − γ)</code>
<p>El riesgo es <strong>alto</strong> si el punto de rocío está por debajo de la temperatura crítica del cultivo, <strong>moderado</strong> si está a menos de 2 °C por encima y <strong>bajo</strong> en otro caso. Con nubes o viento la noche enfría menos y se baja un nivel.</p>
<h2>Ejemplo</h2>
<p>Al anochecer hay 6 °C y un 60 % de humedad, el cielo está despejado y no hay viento: el punto de rocío es de −1,2 °C. Para un cultivo que se daña a 0 °C, el riesgo es <strong>alto</strong> y lo probable es una helada blanca con escarcha.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una orientación, no una previsión: los fondos de valle y las hondonadas, donde se acumula el aire frío, pueden quedar 2–4 °C por debajo, y las plantas expuestas al cielo se enfrían más que el aire medido a 1,5 m. Si el riesgo es moderado o alto, cubre los cultivos con manta térmica o riega el día antes (el suelo húmedo guarda más calor). Consulta siempre también los avisos de AEMET.</p>
""",
        "faq": [
            ("¿Por qué la humedad importa tanto para las heladas?", "Porque con aire húmedo el punto de rocío es alto y la condensación frena el enfriamiento. Con aire seco, la temperatura puede bajar mucho más durante la noche."),
            ("¿Qué es una helada negra?", "Una helada con el aire tan seco que no se forma escarcha. No se ve, pero daña igual o más, porque las plantas se congelan por dentro sin aviso."),
            ("¿Cómo protejo el huerto de una helada?", "Cubre las plantas con manta térmica o tela antes del anochecer, riega el día anterior y acolcha el suelo. Retira las cubiertas por la mañana cuando suba la temperatura."),
        ],
        "relacionadas": ["calendario-siembra-cosecha", "grados-dia-cultivo", "invernadero-calefaccion", "punto-de-rocio"],
    },
    {
        "slug": "lena-chimenea-consumo-invierno",
        "titulo": "Calculadora de leña para un invierno con chimenea o estufa",
        "titulo_seo": "Cuánta leña gasta una chimenea o una estufa en un invierno: kilos y estéreos",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos y estéreos de leña que gasta una chimenea o una estufa en un invierno según la potencia, las horas al día, el rendimiento y la humedad.",
        "palabras": ["cuanta leña gasta una chimenea", "leña para un invierno", "consumo leña estufa", "kilos de leña al dia", "cuantos estereos de leña necesito", "consumo chimenea por hora"],
        "intro": "Pon el calor medio que da tu chimenea o estufa, cuántas horas la enciendes y cuántos días al año. La calculadora estima los kilos de leña y el coste.",
        "campos": [
            {"id": "pot", "etiqueta": "Calor medio que da encendida", "valor": 6, "paso": "any", "min": 0, "unidad": "kW",
             "ayuda": "Una estufa de 8–10 kW nominales suele trabajar a 5–7 kW de media. Para una sala de 30–40 m² bastan 3–5 kW."},
            {"id": "h", "etiqueta": "Horas encendida al día", "valor": 6, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "d", "etiqueta": "Días de uso al año", "valor": 150, "paso": 1, "min": 0, "unidad": "días",
             "ayuda": "De noviembre a marzo son unos 150 días."},
            {"id": "ren", "etiqueta": "Tipo de chimenea o estufa", "tipo": "opciones", "valor": "0.75",
             "opciones": [("0.2", "Chimenea abierta (rendimiento ~20 %)"), ("0.65", "Chimenea cerrada o cassette (~65 %)"),
                          ("0.75", "Estufa de leña moderna (~75 %)")]},
            {"id": "hum", "etiqueta": "Humedad de la leña", "valor": 20, "paso": "any", "min": 0, "max": 60, "unidad": "%",
             "ayuda": "Leña seca de un año: 15–20 %. Leña recién cortada: 40–50 %."},
            {"id": "pre", "etiqueta": "Precio de la leña", "valor": 0.18, "paso": "any", "min": 0, "unidad": "€/kg",
             "ayuda": "180 € la tonelada son 0,18 €/kg."},
        ],
        "calculo": r"""
if (!(v.pot > 0) || !(v.h > 0) || !(v.d > 0)) return "Pon la potencia, las horas al día y los días de uso.";
if (!(v.hum >= 0) || v.hum >= 60) return "La humedad tiene que estar entre 0 % y 60 %.";
var w = v.hum / 100, ren = Number(v.ren);
var pci = (18.5 * (1 - w) - 2.443 * w) / 3.6;
var util = v.pot * v.h * v.d, kg = util / ren / pci;
return [["Leña para la temporada (kg)", kg, "int"], ["Estéreos aproximados (leña apilada, ~400 kg)", kg / 400, "num"],
        ["Leña al día (kg)", kg / v.d, "num"], ["Leña por hora (kg/h)", kg / v.d / v.h, "num"],
        ["Calor útil en la casa (kWh)", util, "int"], ["Poder calorífico de la leña (kWh/kg)", pci, "num"],
        ["Coste de la temporada (€)", kg * v.pre, "eur0"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula el calor que necesitas en la casa: potencia × horas × días. Ese calor se divide entre el rendimiento de la chimenea (la parte del calor de la leña que llega a la habitación; el resto se va por el tiro) y entre el poder calorífico de la leña, que baja mucho con la humedad.</p>
<code class="formula">PCI (kWh/kg) = [18,5 × (1 − humedad) − 2,443 × humedad] / 3,6<br>Kilos de leña = potencia × horas × días / (rendimiento × PCI)</code>
<p>Se usa un poder calorífico de 18,5 MJ/kg para madera seca de frondosas (encina, roble, olivo), como en la calculadora de poder calorífico de la leña.</p>
<h2>Ejemplo</h2>
<p>Una estufa moderna (75 %) que da 6 kW de media durante 6 horas al día y 150 días: el calor útil es 6 × 6 × 150 = 5400 kWh. La leña al 20 % de humedad da 3,98 kWh/kg, así que hacen falta 5400 / (0,75 × 3,98) = <strong>unos 1810 kg</strong>, algo más de 4 estéreos y medio. A 0,18 €/kg son unos 326 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: el consumo real depende del aislamiento de la casa, del frío que haga y de cómo cargues la estufa. Fíjate en la diferencia entre tipos: con una chimenea abierta, el mismo calor en la sala necesita casi cuatro veces más leña que con una estufa. Y quemar leña húmeda no solo da menos calor, también ensucia el cristal y el tiro.</p>
""",
        "faq": [
            ("¿Cuánta leña gasta una chimenea al día?", "Una estufa moderna dando 6 kW durante 6 horas gasta unos 12 kg de leña seca al día. Una chimenea abierta, para dar el mismo calor, necesitaría más de 40 kg."),
            ("¿Cuántos kilos tiene un estéreo de leña?", "Un estéreo (1 m³ de leña apilada) de encina o roble seco pesa unos 400 kg; de pino, bastante menos. Depende de la madera, de la humedad y de lo bien apilada que esté."),
            ("¿Por qué es mejor la leña seca?", "Porque el agua de la leña se evapora gastando parte del calor. Con un 45 % de humedad la leña da casi la mitad de calor por kilo que con un 15 %."),
        ],
        "relacionadas": ["lena-poder-calorifico", "lena-estereo-kilos", "secado-lena-tiempo", "invernadero-calefaccion"],
    },
    {
        "slug": "carga-ganadera-pasto",
        "titulo": "Calculadora de carga ganadera de un prado",
        "titulo_seo": "Carga ganadera: cuántas vacas, ovejas o caballos puede mantener un prado",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos animales puede mantener un prado o una finca según las hectáreas, los kilos de hierba que produce y lo que come cada animal al día.",
        "palabras": ["carga ganadera", "cuantas vacas por hectarea", "cuantas ovejas por hectarea", "cuantos caballos por hectarea", "capacidad de pasto", "carga ganadera prado"],
        "intro": "Pon la superficie del prado, cuánta hierba produce al año (en materia seca) y qué animales vas a meter. La calculadora estima cuántos puede mantener.",
        "campos": [
            {"id": "ha", "etiqueta": "Superficie de pasto", "valor": 10, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "prod", "etiqueta": "Producción de hierba (materia seca)", "valor": 4000, "paso": "any", "min": 0, "unidad": "kg/ha al año",
             "ayuda": "Orientativo: pasto de secano pobre 1000–2500; dehesa o prado de secano bueno 2500–4500; prado de montaña húmedo 5000–8000; pradera de regadío 10 000–15 000."},
            {"id": "apr", "etiqueta": "Aprovechamiento de la hierba", "valor": 60, "paso": "any", "min": 1, "max": 100, "unidad": "%",
             "ayuda": "Parte de la hierba que comen de verdad: lo que se pisa, se ensucia o se deja para que rebrote no cuenta. Suele ser 50–70 %."},
            {"id": "an", "etiqueta": "Animal", "tipo": "opciones", "valor": "12",
             "opciones": [("12", "Vaca adulta (~550 kg): 12 kg de materia seca al día"), ("7", "Ternero o novilla (~300 kg): 7 kg/día"),
                          ("10", "Caballo (~450 kg): 10 kg/día"), ("5", "Burro o poni (~200 kg): 5 kg/día"),
                          ("1.5", "Oveja (~60 kg): 1,5 kg/día"), ("1.6", "Cabra (~55 kg): 1,6 kg/día")]},
            {"id": "dias", "etiqueta": "Días de pastoreo al año", "valor": 365, "paso": 1, "min": 1, "max": 366, "unidad": "días",
             "ayuda": "Si solo pastan una temporada, pon esos días: la hierba de todo el año se reparte en menos días."},
        ],
        "calculo": r"""
if (!(v.ha > 0) || !(v.prod > 0)) return "Pon la superficie y la producción de hierba.";
if (!(v.apr > 0) || v.apr > 100) return "El aprovechamiento tiene que estar entre 1 % y 100 %.";
if (!(v.dias > 0)) return "Pon los días de pastoreo.";
var cons = Number(v.an), disp = v.ha * v.prod * v.apr / 100, porAnimal = cons * v.dias;
var n = disp / porAnimal;
return [["Animales que puede mantener", n, "num"], ["Animales por hectárea", n / v.ha, "num"],
        ["Hectáreas por animal", v.ha / n, "num"], ["Hierba aprovechable al año (kg de materia seca)", disp, "int"],
        ["Lo que come un animal en ese tiempo (kg de materia seca)", porAnimal, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se compara la hierba que de verdad se pueden comer los animales con lo que come cada uno. Todo se mide en <strong>materia seca</strong> (la hierba sin el agua), porque la hierba fresca tiene un 70–85 % de agua y su peso engaña.</p>
<code class="formula">Hierba aprovechable = hectáreas × producción × aprovechamiento<br>Animales = hierba aprovechable / (consumo diario × días)</code>
<p>Como referencia, un rumiante come al día entre el 2 y el 3 % de su peso en materia seca. Los consumos de la lista son medias orientativas para animales sin grandes necesidades extra.</p>
<h2>Ejemplo</h2>
<p>Un prado de 10 ha que produce 4000 kg de materia seca por hectárea al año, con un 60 % de aprovechamiento, da 24 000 kg de hierba. Una vaca come 12 kg al día, es decir, 4380 kg al año: el prado mantiene 24 000 / 4380 = <strong>unas 5,5 vacas</strong> todo el año, algo más de media vaca por hectárea.</p>
<h2>Cómo interpretarlo</h2>
<p>La hierba no crece igual todo el año: en primavera sobra y en verano o invierno falta. Aunque las cuentas del año salgan, normalmente hace falta guardar heno o comprar pienso para los meses malos. Una vaca con cría o en lactación come bastante más de la media. Si el prado se queda pelado o aparecen calvas, la carga es demasiado alta. Si tu finca recibe ayudas, la carga ganadera que piden se mide con sus propias reglas.</p>
""",
        "faq": [
            ("¿Cuántas vacas caben por hectárea?", "Depende mucho del pasto: en un secano pobre, una vaca puede necesitar de 3 a 5 hectáreas; en un prado bueno de montaña, una hectárea mantiene casi una vaca; en una pradera de regadío, dos o más."),
            ("¿Cuántas ovejas equivalen a una vaca?", "Por lo que comen, una vaca adulta come como unas 7 u 8 ovejas."),
            ("¿Cómo sé cuánta hierba produce mi prado?", "Corta a ras la hierba de un cuadrado de 1 m × 1 m en el momento de máximo crecimiento, sécala y pésala: los gramos por metro cuadrado multiplicados por 10 son los kilos por hectárea de ese corte. Suma los cortes del año."),
        ],
        "relacionadas": ["heno-pacas-animales", "pienso-ganado-consumo", "consumo-agua-animales-granja", "vallado-finca"],
    },
    {
        "slug": "mezcla-sustrato-semilleros",
        "titulo": "Calculadora de sustrato casero: turba, fibra de coco, perlita y compost",
        "titulo_seo": "Mezcla de sustrato casero para semilleros y macetas: proporciones y litros",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los litros de turba, fibra de coco, perlita y compost para hacer un sustrato casero para semilleros, macetas, huerto urbano o cactus.",
        "palabras": ["sustrato casero semilleros", "mezcla de sustrato", "proporcion turba perlita", "sustrato para macetas casero", "fibra de coco y perlita proporcion", "sustrato cactus casero"],
        "intro": "Elige para qué es el sustrato y cuántos litros quieres preparar. También puedes poner tus propias proporciones.",
        "campos": [
            {"id": "l", "etiqueta": "Litros de sustrato que quieres", "valor": 50, "paso": "any", "min": 0, "unidad": "L",
             "ayuda": "Una maceta de 20 cm de diámetro lleva unos 4 L; una bandeja de semillero de 54 alveolos, unos 2–3 L."},
            {"id": "rec", "etiqueta": "Para qué es", "tipo": "opciones", "valor": "sem",
             "opciones": [("sem", "Semilleros (fino, ligero y con poco abono)"), ("mac", "Macetas y trasplante"),
                          ("hue", "Huerto en maceta o mesa de cultivo"), ("cac", "Cactus y suculentas (muy drenante)"),
                          ("per", "Mis propias proporciones")]},
            {"id": "pt", "etiqueta": "Turba", "valor": 40, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "segun": {"rec": {"sem": None, "mac": None, "hue": None, "cac": None, "per": "Turba"}}},
            {"id": "pc", "etiqueta": "Fibra de coco", "valor": 30, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "segun": {"rec": {"sem": None, "mac": None, "hue": None, "cac": None, "per": "Fibra de coco"}}},
            {"id": "pp", "etiqueta": "Perlita", "valor": 20, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "segun": {"rec": {"sem": None, "mac": None, "hue": None, "cac": None, "per": "Perlita"}}},
            {"id": "pk", "etiqueta": "Compost o humus de lombriz", "valor": 10, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "segun": {"rec": {"sem": None, "mac": None, "hue": None, "cac": None, "per": "Compost o humus de lombriz"}}},
        ],
        "calculo": r"""
if (!(v.l > 0)) return "Pon los litros de sustrato que quieres preparar.";
var R = {sem: [40, 30, 20, 10], mac: [30, 25, 15, 30], hue: [20, 20, 10, 50], cac: [20, 20, 40, 20]};
var p = v.rec === "per" ? [v.pt, v.pc, v.pp, v.pk] : R[v.rec];
if (p.some(function (x) { return !(x >= 0); })) return "Los porcentajes no pueden ser negativos.";
var s = p[0] + p[1] + p[2] + p[3];
if (Math.abs(s - 100) > 0.5) return "Los cuatro porcentajes tienen que sumar 100 % (ahora suman " + s.toFixed(1).replace(".", ",") + " %).";
var t = v.l * p[0] / 100, c = v.l * p[1] / 100, pe = v.l * p[2] / 100, k = v.l * p[3] / 100;
return [["Turba (L)", t, "num"], ["Fibra de coco (L)", c, "num"], ["Perlita (L)", pe, "num"], ["Compost o humus (L)", k, "num"],
        ["Ladrillos de fibra de coco de 650 g (~9 L cada uno)", Math.ceil(c / 9), "int"],
        ["Proporción turba : coco : perlita : compost", p.join(" : "), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada litro de sustrato se reparte según los porcentajes de la mezcla. Se mide todo en volumen (litros), que es como se venden la turba, la perlita y el compost. Las recetas que usa la calculadora son mezclas habituales de jardinería:</p>
<ul>
<li><strong>Semilleros</strong>: 40 % turba, 30 % fibra de coco, 20 % perlita y 10 % compost tamizado. Ligero y con poco abono, que las semillas no lo necesitan y un exceso quema las raíces.</li>
<li><strong>Macetas y trasplante</strong>: 30 % turba, 25 % coco, 15 % perlita y 30 % compost.</li>
<li><strong>Huerto en maceta</strong>: 20 % turba, 20 % coco, 10 % perlita y 50 % compost, porque tomates y pimientos comen mucho.</li>
<li><strong>Cactus y suculentas</strong>: 20 % turba, 20 % coco, 40 % perlita y 20 % compost, para que el agua no se quede.</li>
</ul>
<h2>Ejemplo</h2>
<p>Para 50 litros de sustrato de semilleros: 50 × 0,40 = <strong>20 L de turba</strong>, 15 L de fibra de coco, 10 L de perlita y 5 L de compost. Los 15 L de coco salen de 2 ladrillos prensados de 650 g.</p>
<h2>Cómo interpretarlo</h2>
<p>Humedece la turba y la fibra de coco antes de mezclar: secas repelen el agua. Tamiza el compost para los semilleros y mezcla bien hasta que el color sea uniforme. Si quieres prescindir de la turba, sustitúyela por más fibra de coco y compost; en ese caso vigila el riego, porque el coco se seca antes por arriba.</p>
""",
        "faq": [
            ("¿Qué mezcla es mejor para semilleros?", "Una mezcla ligera y fina con poco abono: por ejemplo, 40 % turba, 30 % fibra de coco, 20 % perlita y 10 % compost tamizado."),
            ("¿Cuántos litros da un ladrillo de fibra de coco?", "Un ladrillo prensado de unos 650 g da de 8 a 9 litros al hidratarlo; uno de 5 kg, unos 60–70 litros. Mira el envase, porque cambia según la marca."),
            ("¿Puedo usar tierra del jardín?", "Para semilleros no es buena idea: se apelmaza y puede traer hongos y semillas de malas hierbas. En macetas grandes se puede añadir algo de tierra tamizada a la mezcla."),
        ],
        "relacionadas": ["tierra-macetas-litros", "compost-proporcion", "tierra-bancal-elevado", "germinacion-semillas-siembra"],
    },
    {
        "slug": "compostera-volumen-familia",
        "titulo": "Calculadora del tamaño de la compostera según la familia",
        "titulo_seo": "Qué tamaño de compostera necesito: litros según personas y restos de jardín",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos litros de compostera necesitas según las personas de casa, los restos de cocina y de jardín y el tiempo que tarda en madurar el compost.",
        "palabras": ["tamaño compostera", "que compostera comprar", "litros compostera familia", "compostera 4 personas", "capacidad compostador", "compostera domestica tamaño"],
        "intro": "Pon cuántos sois en casa, cuántos restos de cocina tira cada uno y los restos de jardín de una semana normal.",
        "campos": [
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "kg", "etiqueta": "Restos de cocina por persona a la semana", "valor": 1.5, "paso": "any", "min": 0, "unidad": "kg",
             "ayuda": "Pieles, restos de fruta y verdura, posos de café, cáscaras de huevo. Una persona suele tirar entre 1 y 2 kg a la semana."},
            {"id": "jar", "etiqueta": "Restos de jardín a la semana (hojas, césped, poda fina)", "valor": 10, "paso": "any", "min": 0, "unidad": "L",
             "ayuda": "Un cubo normal son 10 L. Si no tienes jardín, pon 0."},
            {"id": "m", "etiqueta": "Meses que tarda en hacerse el compost", "valor": 6, "paso": "any", "min": 1, "max": 24, "unidad": "meses",
             "ayuda": "Con buen volteo y humedad, de 4 a 6 meses; sin cuidarlo mucho, de 9 a 12."},
        ],
        "calculo": r"""
if (!(v.p >= 1) || !(v.kg >= 0) || !(v.jar >= 0) || !(v.m >= 1)) return "Revisa los datos: las personas y los meses tienen que ser al menos 1.";
var cocina = v.p * v.kg / 0.5;
var sem = cocina + v.jar;
if (!(sem > 0)) return "Pon algún resto de cocina o de jardín.";
var semanas = v.m * 52 / 12;
var aportado = sem * semanas;
var cap = aportado * 0.5;
var tallas = [220, 300, 400, 600, 800, 1000];
var t = tallas.filter(function (x) { return x >= cap; })[0];
var rec = t ? t + " L" : Math.ceil(cap / 1000) + " composteras de 1000 L (o un compostador de obra)";
return [["Capacidad mínima de la compostera (L)", cap, "num"],
        ["Tamaño comercial recomendado", rec, "texto"],
        ["Restos que echas a la semana (L)", sem, "num"],
        ["Restos en todo el ciclo (L)", aportado, "num"],
        ["Compost maduro que obtendrás por ciclo (L, aprox.)", aportado * 0.3, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se pasan los restos de cocina a litros: los restos de cocina frescos pesan alrededor de <strong>medio kilo por litro</strong>. Se suman los restos de jardín y se multiplica por las semanas que tarda el compost en hacerse.</p>
<code class="formula">Restos por semana (L) = personas × kg por persona / 0,5 + restos de jardín<br>Capacidad ≈ restos por semana × semanas del ciclo × 0,5</code>
<p>El factor 0,5 se debe a que los restos van perdiendo volumen mientras se descomponen: al final del proceso ocupan un tercio o menos de lo que echaste. Así, la compostera no necesita guardar todo lo que tiras, sino más o menos la mitad.</p>
<h2>Ejemplo</h2>
<p>Una familia de 4 personas que tira 1,5 kg por persona a la semana produce 6 kg de restos de cocina, unos 12 litros. Con 10 litros de restos de jardín son 22 L a la semana. En 6 meses (26 semanas) echan unos 570 L, así que la compostera debe tener <strong>unos 290 L</strong>: les sirve una de 300 L.</p>
<h2>Cómo interpretarlo</h2>
<p>Si tienes mucho césped u hojas en otoño, una sola compostera se te puede quedar pequeña: muchas familias usan dos, una que se llena y otra que madura. Para un piso con terraza, una vermicompostera con lombrices de 30 a 60 L basta para 2 o 3 personas. El compost que obtienes es aproximado, porque depende de la humedad y de lo que eches.</p>
""",
        "faq": [
            ("¿Qué compostera necesita una familia de 4?", "Sin apenas jardín, una de 220 a 300 litros. Con jardín y césped, de 400 a 600 litros, o dos composteras que se van alternando."),
            ("¿Cuánto compost sale de una compostera?", "Alrededor de un 30 % del volumen de restos que echas. De una compostera de 300 L llena salen unos 80–100 L de compost maduro."),
            ("¿Cuánto tarda en hacerse el compost?", "De 4 a 6 meses si lo volteas, lo mantienes húmedo y mezclas restos verdes y secos. Sin voltearlo, puede tardar casi un año."),
        ],
        "relacionadas": ["compost-proporcion", "acolchado-mulching-volumen", "mezcla-sustrato-semilleros", "produccion-huerto"],
    },
    {
        "slug": "fertirrigacion-dosis-abono",
        "titulo": "Calculadora de fertirrigación: gramos de abono soluble por litro de riego",
        "titulo_seo": "Fertirrigación: cuánto abono soluble echar por litro según ppm de nitrógeno o conductividad",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los gramos de abono soluble por litro de agua de riego según las ppm de nitrógeno que quieres, la conductividad (CE) o una dosis fija.",
        "palabras": ["fertirrigacion dosis", "gramos abono por litro", "ppm nitrogeno riego", "conductividad abono riego", "dosis abono soluble", "calculo fertirrigacion"],
        "intro": "Elige cómo quieres fijar la dosis: por las ppm de nitrógeno, por la conductividad del agua o con los gramos por litro de la etiqueta. Si usas inyector o dosificador, pon su proporción.",
        "campos": [
            {"id": "modo", "etiqueta": "Cómo quieres calcular la dosis", "tipo": "opciones", "valor": "ppm",
             "opciones": [("ppm", "Por ppm de nitrógeno"), ("ce", "Por conductividad (CE)"), ("gl", "Gramos por litro de la etiqueta")]},
            {"id": "n", "etiqueta": "Nitrógeno (N) del abono", "valor": 20, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "ayuda": "Es el primer número del NPK: en un 20-20-20, un 20 %."},
            {"id": "ppm", "etiqueta": "Nitrógeno que quieres en el agua", "valor": 150, "paso": "any", "min": 0, "unidad": "ppm",
             "ayuda": "Hortalizas en crecimiento: 100–200 ppm. Plántulas y plantas de interior: 50–100 ppm.",
             "segun": {"modo": {"ppm": "Nitrógeno que quieres en el agua", "ce": None, "gl": None}}},
            {"id": "ceo", "etiqueta": "Conductividad final que quieres", "valor": 1.8, "paso": "any", "min": 0, "unidad": "mS/cm",
             "segun": {"modo": {"ppm": None, "ce": "Conductividad final que quieres", "gl": None}}},
            {"id": "cea", "etiqueta": "Conductividad de tu agua sin abono", "valor": 0.6, "paso": "any", "min": 0, "unidad": "mS/cm",
             "ayuda": "Mídela con un conductímetro. El agua del grifo suele estar entre 0,2 y 1 mS/cm."},
            {"id": "f", "etiqueta": "Conductividad que sube 1 g/L de este abono", "valor": 1, "paso": "any", "min": 0.01, "unidad": "mS/cm",
             "ayuda": "Viene en la ficha técnica del abono. Si no la tienes, deja 1: es lo habitual en los abonos solubles completos."},
            {"id": "gl", "etiqueta": "Dosis de la etiqueta", "valor": 1, "paso": "any", "min": 0, "unidad": "g/L",
             "segun": {"modo": {"ppm": None, "ce": None, "gl": "Dosis de la etiqueta"}}},
            {"id": "lit", "etiqueta": "Litros de agua del depósito o de un riego", "valor": 200, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "iny", "etiqueta": "Proporción del inyector (1 : …)", "valor": 0, "paso": "any", "min": 0,
             "ayuda": "Si usas un inyector o dosificador de 1:100, pon 100. Si mezclas el abono directamente en el agua de riego, deja 0."},
        ],
        "calculo": r"""
if (!(v.lit > 0)) return "Pon los litros de agua del riego.";
var g;
if (v.modo === "ppm") {
  if (!(v.n > 0)) return "Para calcular por ppm, el abono tiene que llevar nitrógeno: pon su porcentaje de N.";
  g = v.ppm / (v.n * 10);
} else if (v.modo === "ce") {
  if (!(v.f > 0)) return "Pon cuánto sube la conductividad 1 g/L del abono.";
  if (v.ceo <= v.cea) return "La conductividad que quieres tiene que ser mayor que la de tu agua sin abono.";
  g = (v.ceo - v.cea) / v.f;
} else {
  g = v.gl;
}
if (!(g >= 0)) return "Revisa los datos.";
var r = [["Abono por litro de agua de riego (g/L)", g, "num"],
         ["Abono para todo el depósito (g)", g * v.lit, "num"],
         ["Nitrógeno en el agua (ppm)", g * v.n * 10, "num"],
         ["Conductividad final estimada (mS/cm)", v.cea + g * v.f, "num"]];
if (v.iny > 0) {
  r.splice(1, 0, ["Abono por litro de solución madre del inyector (g/L)", g * v.iny, "num"]);
  if (g * v.iny > 250) r.push(["Aviso", "La solución madre pasa de 250 g/L: muchos abonos no se disuelven tanto. Usa un inyector de menos proporción o reparte en dos depósitos.", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una ppm es un miligramo por litro. Un abono con un 20 % de nitrógeno aporta 200 mg de N por cada gramo, así que se divide el nitrógeno que quieres entre lo que da cada gramo:</p>
<code class="formula">g/L = ppm de N / (% de N × 10)<br>g/L = (CE que quieres − CE del agua) / CE que sube 1 g/L</code>
<p>Si usas un inyector o dosificador de proporción 1:100, por cada litro de solución madre se riegan 100 litros, así que la solución madre tiene que ser 100 veces más concentrada.</p>
<h2>Ejemplo</h2>
<p>Para regar con 150 ppm de nitrógeno usando un abono 20-20-20: 150 / (20 × 10) = <strong>0,75 g por litro</strong>. En un depósito de 200 L son 150 g de abono. Si el agua tenía 0,6 mS/cm, la conductividad final será de unos 0,6 + 0,75 = 1,35 mS/cm.</p>
<h2>Cómo interpretarlo</h2>
<p>La conductividad es la forma más práctica de vigilar la concentración en el día a día: mide el agua que sale por el gotero. La mayoría de las hortalizas van bien entre 1,5 y 2,5 mS/cm; las plántulas, las fresas y las plantas de hoja, con menos. Si la conductividad del agua de drenaje sube mucho, el suelo está acumulando sales y conviene regar alguna vez solo con agua. La relación entre gramos y conductividad cambia con cada abono: si tienes la ficha técnica, usa su dato.</p>
""",
        "faq": [
            ("¿Cuántos gramos de abono soluble se echan por litro?", "Para la mayoría de hortalizas, entre 0,5 y 1,5 g por litro de agua de riego. En plantas de interior y semilleros, la mitad o menos."),
            ("¿Qué son las ppm de nitrógeno?", "Miligramos de nitrógeno por litro de agua. Con un abono 20-20-20, 1 g/L da 200 ppm de N."),
            ("¿Qué conductividad debe tener el agua de riego con abono?", "Para hortalizas, en general entre 1,5 y 2,5 mS/cm; para plántulas y cultivos sensibles a la sal, entre 0,8 y 1,5 mS/cm."),
        ],
        "relacionadas": ["abono-npk", "goteo-tiempo-riego", "necesidades-riego-eto", "riego-macetas-frecuencia"],
    },
    {
        "slug": "invernadero-ventilacion-renovaciones",
        "titulo": "Calculadora de ventilación de un invernadero: caudal, ventiladores y ventanas",
        "titulo_seo": "Ventilación de un invernadero: renovaciones por hora, caudal y número de ventiladores",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el caudal de aire que necesita tu invernadero según su tamaño y las renovaciones por hora, cuántos ventiladores poner y cuánta ventana abrir.",
        "palabras": ["ventilacion invernadero", "renovaciones por hora invernadero", "ventilador invernadero caudal", "cuantas ventanas invernadero", "extractor invernadero", "calculo ventilacion invernadero"],
        "intro": "Pon las medidas del invernadero, la época del año y el caudal de los ventiladores que quieres usar.",
        "campos": [
            {"id": "l", "etiqueta": "Largo", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "h", "etiqueta": "Altura media", "valor": 2.8, "paso": "any", "min": 0, "unidad": "m",
             "ayuda": "La media entre la altura del lateral y la de la cumbrera."},
            {"id": "ren", "etiqueta": "Época", "tipo": "opciones", "valor": "ver",
             "opciones": [("ver", "Verano: quitar calor (60 renovaciones/hora)"), ("pri", "Primavera y otoño (30 renovaciones/hora)"),
                          ("inv", "Invierno: solo quitar humedad (10 renovaciones/hora)"), ("per", "Otro número de renovaciones")]},
            {"id": "rp", "etiqueta": "Renovaciones por hora", "valor": 40, "paso": "any", "min": 0,
             "segun": {"ren": {"ver": None, "pri": None, "inv": None, "per": "Renovaciones por hora"}}},
            {"id": "q", "etiqueta": "Caudal de cada ventilador", "valor": 5000, "paso": "any", "min": 0, "unidad": "m³/h",
             "ayuda": "Viene en la ficha del ventilador. Usa el caudal con algo de presión, no el máximo «a boca libre»."},
        ],
        "calculo": r"""
if (!(v.l > 0) || !(v.a > 0) || !(v.h > 0)) return "Pon el largo, el ancho y la altura del invernadero.";
var R = {ver: 60, pri: 30, inv: 10};
var n = v.ren === "per" ? v.rp : R[v.ren];
if (!(n > 0)) return "Pon un número de renovaciones por hora mayor que cero.";
var vol = v.l * v.a * v.h, suelo = v.l * v.a;
var caudal = vol * n;
var r = [["Caudal de aire necesario (m³/h)", caudal, "num"],
         ["Volumen del invernadero (m³)", vol, "num"],
         ["Caudal por minuto (m³/min)", caudal / 60, "num"]];
if (v.q > 0) r.push(["Ventiladores necesarios", Math.ceil(caudal / v.q - 1e-9), "int"]);
r.push(["Superficie de ventanas para ventilación natural (m², 20 % del suelo)", suelo * 0.2, "num"]);
r.push(["Superficie de ventanas mínima (m², 15 % del suelo)", suelo * 0.15, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una renovación es cambiar una vez todo el aire del invernadero. El caudal necesario es el volumen del invernadero por las renovaciones que quieres en una hora:</p>
<code class="formula">Volumen = largo × ancho × altura media<br>Caudal (m³/h) = volumen × renovaciones por hora<br>Ventiladores = caudal / caudal de cada ventilador</code>
<p>Como referencia orientativa, en verano se busca cambiar el aire aproximadamente una vez por minuto (60 renovaciones por hora) para que la temperatura dentro no suba mucho más que fuera. En primavera y otoño basta con la mitad, y en invierno solo se ventila para quitar humedad y evitar hongos.</p>
<h2>Ejemplo</h2>
<p>Un invernadero de 10 × 6 m con 2,8 m de altura media tiene 168 m³. En verano necesita 168 × 60 = <strong>10 080 m³/h</strong>: con ventiladores de 5000 m³/h, harían falta 3. Si se ventila solo con ventanas, conviene que sumen unos 12 m² (el 20 % de los 60 m² de suelo).</p>
<h2>Cómo interpretarlo</h2>
<p>Coloca los ventiladores en un extremo y las entradas de aire en el contrario, para que el aire cruce todo el invernadero. En la ventilación natural funcionan mejor las ventanas cenitales (arriba) combinadas con laterales, porque el aire caliente sube. En zonas de mucho sol, la ventilación sola no basta: hace falta también malla de sombreo o encalado.</p>
""",
        "faq": [
            ("¿Cuántas renovaciones de aire necesita un invernadero?", "En verano, alrededor de una por minuto (60 por hora). En primavera y otoño, unas 30 por hora, y en invierno, de 5 a 10 por hora para quitar humedad."),
            ("¿Cuánta ventana necesita un invernadero?", "Para ventilar sin ventiladores, las ventanas deben sumar entre el 15 y el 25 % de la superficie de suelo, mejor con parte de ellas en el techo."),
            ("¿Dónde se pone el ventilador del invernadero?", "En una pared extrema, sacando el aire, con la entrada de aire en la pared contraria. Así el aire recorre todo el invernadero."),
        ],
        "relacionadas": ["invernadero-calefaccion", "sombreo-malla-invernadero", "grados-dia-cultivo", "helada-proteccion-cultivos"],
    },
    {
        "slug": "riego-cesped-minutos-aspersor",
        "titulo": "Calculadora de minutos de riego del césped con aspersores",
        "titulo_seo": "Cuántos minutos regar el césped con aspersor según el caudal y la época",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos minutos regar el césped con aspersores o difusores según la superficie, el caudal, la época del año y los riegos por semana.",
        "palabras": ["cuanto tiempo regar cesped aspersor", "minutos riego cesped", "riego cesped verano minutos", "pluviometria aspersor", "programar riego cesped", "cuanta agua necesita el cesped"],
        "intro": "Pon los metros de césped que riega el sector, cuántos aspersores o difusores tiene y su caudal (viene en la ficha o en la boquilla), la época y cuántos días a la semana riegas.",
        "campos": [
            {"id": "s", "etiqueta": "Superficie de césped del sector", "valor": 100, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "n", "etiqueta": "Número de aspersores o difusores", "valor": 4, "paso": 1, "min": 1},
            {"id": "q", "etiqueta": "Caudal de cada aspersor", "valor": 800, "paso": "any", "min": 0, "unidad": "l/h",
             "ayuda": "Un difusor suele gastar de 200 a 500 l/h y un aspersor de turbina de 500 a 1.500 l/h. Si lo tienes en l/min, multiplícalo por 60."},
            {"id": "ep", "etiqueta": "Época del año (clima templado o mediterráneo)", "tipo": "opciones", "valor": "5",
             "opciones": [("1", "Invierno: 1 mm al día"), ("2.5", "Otoño: 2,5 mm al día"), ("3.5", "Primavera: 3,5 mm al día"),
                          ("5", "Verano: 5 mm al día"), ("6.5", "Verano muy caluroso o seco: 6,5 mm al día")]},
            {"id": "r", "etiqueta": "Riegos por semana", "valor": 3, "paso": 1, "min": 1, "max": 14},
        ],
        "calculo": r"""
if (!(v.s > 0)) return "Pon la superficie de césped.";
if (!(v.n > 0) || !(v.q > 0)) return "Pon cuántos aspersores hay y su caudal.";
if (!(v.r > 0)) return "Pon cuántos días a la semana riegas.";
var ef = 0.75, mmSem = Number(v.ep) * 7 / ef;
var pluv = v.n * v.q / v.s;
var mmRiego = mmSem / v.r, min = mmRiego / pluv * 60;
var mm = Math.floor(min), ss = Math.round((min - mm) * 60);
if (ss === 60) { mm++; ss = 0; }
return [["Minutos de cada riego", min, "num"], ["Tiempo en minutos y segundos", mm + " min " + ss + " s", "texto"],
        ["Pluviometría del sector (mm/h)", pluv, "num"], ["Agua en cada riego (l)", mmRiego * v.s, "int"],
        ["Agua a la semana (l)", mmSem * v.s, "int"], ["Agua al mes, unos 30 días (m³)", mmSem * v.s / 7 * 30 / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un litro de agua repartido en un metro cuadrado es <strong>1 mm</strong> de riego. Por eso la <strong>pluviometría</strong> del sector, lo que «llueve» con los aspersores en una hora, es el caudal total dividido entre la superficie:</p>
<code class="formula">Pluviometría (mm/h) = aspersores × caudal (l/h) / superficie (m²)<br>Agua a la semana (mm) = necesidad diaria × 7 / 0,75<br>Minutos por riego = (agua a la semana / riegos) / pluviometría × 60</code>
<p>La necesidad diaria de cada época es una media orientativa para un césped en un clima templado o mediterráneo (la evapotranspiración del césped). Se divide entre 0,75 porque el riego por aspersión pierde parte del agua por viento, evaporación y zonas que se mojan de más: la FAO da eficiencias de aplicación del 65 al 85 % para la aspersión.</p>
<h2>Ejemplo</h2>
<p>100 m² con 4 aspersores de 800 l/h dan 3.200 l/h, una pluviometría de 32 mm/h. En verano el césped gasta unos 5 mm al día: 35 mm a la semana, que con las pérdidas son 46,7 mm. Repartidos en 3 riegos, son 15,6 mm por riego: <strong>unos 29 minutos</strong> cada vez.</p>
<h2>Cómo interpretarlo</h2>
<p>Riega al amanecer o de noche, cuando hay menos viento y evaporación. Si ves charcos o el agua corre antes de terminar, divide el riego en dos tandas con media hora entre ellas para que la tierra lo absorba. Si llueve, descuenta los litros de lluvia de esa semana. Para afinar la pluviometría real, pon unos vasos rectos repartidos por el césped durante 15 minutos y mide los milímetros de agua que recogen.</p>
""",
        "faq": [
            ("¿Cuántos minutos se riega el césped con difusores?", "Los difusores tienen una pluviometría alta, de 30 a 50 mm/h, así que en verano bastan 10 a 20 minutos por riego. Los aspersores de turbina, con 10 a 15 mm/h, necesitan de 30 a 60 minutos."),
            ("¿Es mejor regar poco cada día o mucho pocos días?", "Pocos riegos más largos: el agua llega más hondo, las raíces crecen más y el césped aguanta mejor el calor. Tres riegos a la semana en verano suelen ser suficientes."),
            ("¿Cómo sé si el césped tiene sed?", "Si al pisarlo la hierba no se levanta y queda la huella, o toma un tono gris azulado, necesita agua."),
        ],
        "relacionadas": ["riego-jardin-litros", "necesidades-riego-eto", "goteo-tiempo-riego", "semillas-cesped"],
    },
    {
        "slug": "patatas-siembra-kilos",
        "titulo": "Calculadora de patatas de siembra para el huerto",
        "titulo_seo": "Cuántos kilos de patata de siembra necesito según los metros del huerto",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas plantas de patata caben en tu huerto según el marco de plantación, los kilos de patata de siembra que hay que comprar y la cosecha esperada.",
        "palabras": ["cuantos kilos de patata para sembrar", "patata de siembra por metro cuadrado", "marco plantacion patatas", "cuantas patatas plantar", "kilos patata siembra hectarea", "cosecha de patatas por planta"],
        "intro": "Pon los metros cuadrados que vas a dedicar a la patata, la distancia entre surcos y entre plantas, y el peso de cada trozo o patata que vas a enterrar.",
        "campos": [
            {"id": "s", "etiqueta": "Superficie para patatas", "valor": 20, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "dl", "etiqueta": "Distancia entre surcos", "valor": 70, "paso": "any", "min": 1, "unidad": "cm",
             "ayuda": "Lo habitual es de 60 a 80 cm para poder aporcar."},
            {"id": "dp", "etiqueta": "Distancia entre plantas en el surco", "valor": 30, "paso": "any", "min": 1, "unidad": "cm",
             "ayuda": "De 25 a 35 cm; más juntas dan patatas más pequeñas."},
            {"id": "g", "etiqueta": "Peso de cada patata o trozo de siembra", "valor": 50, "paso": "any", "min": 1, "unidad": "g",
             "ayuda": "Una patata de siembra de calibre 35–55 mm pesa unos 40–70 g. Si partes patatas grandes, cada trozo debe pesar al menos 40 g y tener 2 o 3 ojos."},
        ],
        "calculo": r"""
if (!(v.s > 0)) return "Pon la superficie.";
if (!(v.dl > 0) || !(v.dp > 0)) return "Pon las distancias entre surcos y entre plantas.";
if (!(v.g > 0)) return "Pon el peso de cada patata de siembra.";
var dens = 10000 / (v.dl * v.dp), pl = Math.floor(v.s * dens + 1e-9);
var kg = pl * v.g / 1000;
return [["Plantas que caben", pl, "int"], ["Patata de siembra a comprar (kg)", kg * 1.05, "num"],
        ["Plantas por m²", dens, "num"], ["Siembra equivalente por hectárea (kg/ha)", dens * 10000 * v.g / 1000, "int"],
        ["Cosecha esperada, mínimo (kg)", pl * 0.6, "int"], ["Cosecha esperada, buena (kg)", pl * 1.2, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada planta ocupa un rectángulo de la distancia entre surcos por la distancia entre plantas. Con un marco de 70 × 30 cm, cada una ocupa 0,21 m², y caben 4,8 plantas por metro cuadrado.</p>
<code class="formula">Plantas = superficie (m²) × 10.000 / (surcos (cm) × plantas (cm))<br>Kilos de siembra = plantas × peso de cada patata / 1.000 (+ 5 % de margen)</code>
<p>Se añade un 5 % por si alguna patata sale podrida o sin brotar. La cosecha se estima entre 0,6 y 1,2 kg por planta, que es lo normal en un huerto familiar según la variedad, el riego y el suelo.</p>
<h2>Ejemplo</h2>
<p>20 m² con un marco de 70 × 30 cm: 20 × 10.000 / 2.100 = <strong>95 plantas</strong>. Con patatas de siembra de 50 g hacen falta 4,75 kg, unos <strong>5 kg</strong> con el margen. Puedes esperar una cosecha de 57 a 114 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>En el campo se siembran unos 2.000–2.500 kg de patata por hectárea, y la calculadora da ese orden con los valores por defecto. Compra patata de siembra certificada, no de consumo: está libre de virus y no lleva antigerminantes. Pon las patatas a brotar en un sitio con luz unas semanas antes y entiérralas a 8–10 cm cuando la tierra pase de 10 °C.</p>
""",
        "faq": [
            ("¿Cuántas patatas salen de una planta?", "En un huerto, de 0,6 a 1,2 kg por planta, unas 6 a 12 patatas medianas. Con buen riego y variedades productivas puede ser más."),
            ("¿Se puede partir la patata de siembra?", "Sí, si es grande. Cada trozo debe tener al menos 2 o 3 ojos y pesar unos 40 g. Deja que la herida se seque uno o dos días antes de plantarlo."),
            ("¿Cuántos kilos de patata de siembra hacen falta por hectárea?", "Entre 2.000 y 2.500 kg con patatas de 45–55 g y un marco de 70–75 × 30 cm."),
        ],
        "relacionadas": ["marco-plantacion", "produccion-huerto", "abono-npk", "calendario-siembra-cosecha"],
    },
    {
        "slug": "poda-olivo-produccion-alternancia",
        "titulo": "Calculadora de vecería del olivo: año de carga y de descarga",
        "titulo_seo": "Vecería del olivo: índice de alternancia entre año de carga y de descarga",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el índice de vecería o alternancia de tus olivos con las cosechas de un año de carga y uno de descarga, la producción media y el aceite que sale.",
        "palabras": ["veceria olivo", "año de carga y descarga olivo", "alternancia olivar", "indice de veceria", "produccion media olivar", "por que el olivo da un año si y otro no"],
        "intro": "Pon los kilos de aceituna de un año bueno (de carga) y del siguiente año malo (de descarga), y el rendimiento graso que te dio la almazara.",
        "campos": [
            {"id": "a", "etiqueta": "Cosecha del año de carga", "valor": 6000, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "b", "etiqueta": "Cosecha del año de descarga", "valor": 2000, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "rg", "etiqueta": "Rendimiento graso de la aceituna", "valor": 20, "paso": "any", "min": 0, "max": 40, "unidad": "%",
             "ayuda": "El que da la almazara: suele estar entre el 16 y el 24 %."},
            {"id": "pa", "etiqueta": "Precio del aceite (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.a >= 0) || !(v.b >= 0) || v.a + v.b <= 0) return "Pon las cosechas de los dos años.";
if (!(v.rg >= 0)) return "Pon el rendimiento graso.";
var A = Math.max(v.a, v.b), B = Math.min(v.a, v.b);
var I = (A - B) / (A + B), med = (A + B) / 2;
var nivel = I < 0.2 ? "Baja: producción casi regular" : I < 0.5 ? "Moderada" : I < 0.8 ? "Fuerte" : "Muy fuerte: casi un año sin cosecha";
var r = [["Índice de vecería (0 a 1)", I, "num"], ["Alternancia", nivel, "texto"],
         ["Producción media por año (kg)", med, "int"], ["El año malo da, respecto al bueno", B / A * 100, "pct"],
         ["Aceite medio por año (kg)", med * v.rg / 100, "int"], ["Aceite medio por año (litros)", med * v.rg / 100 / 0.916, "int"]];
if (v.pa > 0) r.push(["Ingreso medio por año del aceite", med * v.rg / 100 * v.pa, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El olivo tiene tendencia a la <strong>vecería</strong>: un año de mucha cosecha agota sus reservas y el árbol apenas florece al año siguiente. Para medirla se usa el índice de alternancia de dos años seguidos:</p>
<code class="formula">Índice = (cosecha del año de carga − cosecha del año de descarga) / (suma de las dos)<br>Aceite = producción media × rendimiento graso / 100</code>
<p>Un índice de 0 es una producción igual todos los años y uno de 1, un año con cosecha y otro sin nada. Por debajo de 0,2 la alternancia es baja; entre 0,2 y 0,5, moderada, y desde 0,5, fuerte. Para pasar los kilos de aceite a litros se usa una densidad de 0,916 kg/l.</p>
<h2>Ejemplo</h2>
<p>Un olivar que da 6.000 kg un año y 2.000 kg al siguiente tiene un índice de (6.000 − 2.000) / 8.000 = <strong>0,5</strong>: alternancia fuerte. La producción media es de 4.000 kg de aceituna al año, que con un rendimiento del 20 % son 800 kg de aceite, unos 873 litros.</p>
<h2>Cómo interpretarlo</h2>
<p>La vecería se suaviza con una poda cada año, más suave en el año de descarga y más intensa antes del de carga, con un riego y un abonado regulares y recogiendo la aceituna pronto en los años de mucha carga para que el árbol no se agote. Compara varios años si puedes: el índice de dos años solos se ve muy afectado por una helada o una sequía.</p>
""",
        "faq": [
            ("¿Por qué el olivo da un año sí y otro no?", "Porque las aceitunas de un año de mucha carga consumen las reservas que el árbol necesita para formar las yemas de flor del año siguiente, que brotan en la madera del año anterior."),
            ("¿Cómo se reduce la vecería?", "Con una poda anual equilibrada, riego y abonado regulares, un aclareo de fruto en los años de carga excesiva y una recolección temprana."),
            ("¿Qué índice de vecería es normal?", "En olivar tradicional de secano es frecuente un índice de 0,4 a 0,6. En olivar de regadío bien manejado suele bajar de 0,3."),
        ],
        "relacionadas": ["rendimiento-aceite-aceituna", "poda-lena-olivo-kilos", "marco-plantacion", "riego-arboles-frutales"],
    },
    {
        "slug": "cepas-vina-hectarea",
        "titulo": "Calculadora de cepas por hectárea de un viñedo y kilos de uva",
        "titulo_seo": "Cuántas cepas caben en una hectárea de viña según el marco y cuántos kilos de uva da",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas cepas caben en tu viñedo según la distancia entre filas y entre cepas, los kilos de uva esperados y los litros de vino aproximados.",
        "palabras": ["cepas por hectarea", "marco de plantacion viña", "cuantas cepas en una hectarea", "kilos de uva por cepa", "produccion viñedo hectarea", "litros de vino por kilo de uva"],
        "intro": "Pon la distancia entre filas y entre cepas, la superficie y los kilos que esperas por cepa. Si no lo sabes, una viña en espaldera suele dar de 2 a 4 kg por cepa.",
        "campos": [
            {"id": "a", "etiqueta": "Distancia entre filas", "valor": 2.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "b", "etiqueta": "Distancia entre cepas de la misma fila", "valor": 1.2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "s", "etiqueta": "Superficie del viñedo", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "kg", "etiqueta": "Kilos de uva por cepa", "valor": 3, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "rend", "etiqueta": "Litros de vino por cada 100 kg de uva", "valor": 70, "paso": "any", "min": 0, "max": 90, "unidad": "l"},
        ],
        "calculo": r"""
if (!(v.a > 0) || !(v.b > 0)) return "Pon las distancias entre filas y entre cepas.";
if (!(v.s > 0)) return "Pon la superficie.";
var cha = 10000 / (v.a * v.b), c = cha * v.s, kg = c * v.kg;
return [["Cepas por hectárea", cha, "int"], ["Cepas en tu viñedo", c, "int"], ["Superficie por cepa (m²)", v.a * v.b, "num"],
        ["Uva esperada (kg)", kg, "int"], ["Uva por hectárea (kg/ha)", cha * v.kg, "int"],
        ["Vino aproximado (litros)", kg * v.rend / 100, "int"], ["Botellas de 75 cl aproximadas", kg * v.rend / 100 / 0.75, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada cepa ocupa un rectángulo de la distancia entre filas por la distancia entre cepas. Una hectárea son 10.000 m², así que:</p>
<code class="formula">Cepas por hectárea = 10.000 / (distancia entre filas × distancia entre cepas)<br>Uva (kg) = cepas × kg por cepa<br>Vino (l) = uva (kg) × rendimiento / 100</code>
<p>El rendimiento en vino depende de cuánto se prense la uva: en vinos de calidad se suele sacar de 60 a 75 litros por cada 100 kg.</p>
<h2>Ejemplo</h2>
<p>Una viña en espaldera a 2,5 × 1,2 m tiene <strong>3.333 cepas por hectárea</strong>. Con 3 kg por cepa son 10.000 kg de uva por hectárea, unos 7.000 litros de vino (unas 9.300 botellas) con un rendimiento del 70 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Los viñedos tradicionales en vaso de secano suelen tener de 1.100 a 2.500 cepas por hectárea y producir poco por cepa; las espalderas, de 2.500 a 4.500, con más producción. Si tu viña está en una denominación de origen, su reglamento fija una producción máxima por hectárea y a veces una densidad mínima de plantación: compruébalo antes de plantar o de calcular lo que podrás vender.</p>
""",
        "faq": [
            ("¿Cuántas cepas caben en una hectárea?", "Depende del marco: a 3 × 1,5 m caben unas 2.222; a 2,5 × 1,2 m, unas 3.333, y a 2,2 × 1 m, unas 4.545."),
            ("¿Cuántos kilos de uva da una cepa?", "Lo normal es entre 1 y 2 kg en vaso de secano y entre 2 y 5 kg en espaldera con riego, según la variedad, el año y la poda."),
            ("¿Cuántos litros de vino salen de 100 kg de uva?", "Entre 60 y 75 litros en vinos de calidad. Prensando más se puede sacar algo más, pero el vino de prensa tiene menos calidad."),
        ],
        "relacionadas": ["marco-plantacion", "densidad-siembra-cultivos", "riego-arboles-frutales", "poda-lena-olivo-kilos"],
    },
    {
        "slug": "produccion-almendro-kilos",
        "titulo": "Calculadora de producción de almendros: kilos en cáscara y en grano",
        "titulo_seo": "Cuántos kilos de almendra da una plantación: en cáscara, en grano y por hectárea",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de almendra en cáscara y en grano de tu plantación según los árboles, los kilos por árbol y el rendimiento de la variedad, y lo que valen.",
        "palabras": ["produccion almendro por arbol", "kilos de almendra por hectarea", "rendimiento almendra cascara grano", "cuantos kilos da un almendro", "almendra en grano rendimiento", "rentabilidad almendro"],
        "intro": "Pon los árboles, los kilos de almendra en cáscara (ya sin la piel verde) que esperas por árbol y el rendimiento en grano de tu variedad. El precio es opcional.",
        "campos": [
            {"id": "n", "etiqueta": "Número de almendros", "valor": 300, "paso": 1, "min": 0},
            {"id": "kg", "etiqueta": "Almendra en cáscara por árbol", "valor": 10, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "rend", "etiqueta": "Rendimiento en grano de la variedad", "valor": 28, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "ha", "etiqueta": "Superficie de la plantación (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pr", "etiqueta": "Precio de la almendra en grano (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de almendros.";
if (!(v.kg > 0)) return "Pon los kilos por árbol.";
if (!(v.rend > 0 && v.rend <= 100)) return "Pon un rendimiento en grano entre 1 y 100 %.";
var c = v.n * v.kg, g = c * v.rend / 100;
var r = [["Almendra en cáscara (kg)", c, "int"], ["Almendra en grano (kg)", g, "int"], ["Grano por árbol (kg)", g / v.n, "num"]];
if (v.ha > 0) { r.push(["Grano por hectárea (kg/ha)", g / v.ha, "int"]); r.push(["Árboles por hectárea", v.n / v.ha, "int"]); }
if (v.pr > 0) { r.push(["Valor de la cosecha", g * v.pr, "eur0"]); if (v.ha > 0) r.push(["Valor por hectárea", g * v.pr / v.ha, "eur0"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La almendra se cosecha con la piel verde (el ruezno o pellejo), que se quita enseguida. Lo que queda es la almendra en cáscara, y al partirla sale el grano o pepita. El <strong>rendimiento en grano</strong> es el porcentaje de la cáscara que es grano: alrededor del 25 % en variedades de cáscara dura como la Marcona, y del 30 al 35 % en variedades como Guara o Lauranne.</p>
<code class="formula">Cáscara (kg) = árboles × kg por árbol<br>Grano (kg) = cáscara × rendimiento / 100</code>
<h2>Ejemplo</h2>
<p>300 almendros en una hectárea con 10 kg de almendra en cáscara cada uno dan 3.000 kg en cáscara. Con un rendimiento del 28 % son <strong>840 kg de grano</strong>, 2,8 kg por árbol. A 5 €/kg el grano valdría 4.200 €.</p>
<h2>Cómo interpretarlo</h2>
<p>La producción cambia muchísimo entre secano y regadío: un almendral tradicional de secano suele quedarse en unos cientos de kilos de grano por hectárea, mientras que uno intensivo con riego puede pasar de 1.500 kg. Las heladas en la floración, la falta de polinización y la vecería hacen que un año malo dé mucho menos. Las almendras se venden casi siempre por kilo de grano, aunque se entreguen en cáscara.</p>
""",
        "faq": [
            ("¿Cuántos kilos de almendra da un almendro?", "En secano, de 2 a 8 kg en cáscara por árbol, según el año. En regadío intensivo, de 10 a 20 kg o más."),
            ("¿Qué es el rendimiento de la almendra?", "El porcentaje de grano que sale de la almendra en cáscara. Un rendimiento del 30 % significa que de 100 kg en cáscara salen 30 kg de pepita."),
            ("¿Cuántos almendros se plantan por hectárea?", "En secano tradicional, de 150 a 300; en regadío intensivo, de 300 a 600, y en seto superintensivo, más de 1.000."),
        ],
        "relacionadas": ["marco-plantacion", "riego-arboles-frutales", "poda-olivo-produccion-alternancia", "cepas-vina-hectarea"],
    },
    {
        "slug": "produccion-nogal-nueces",
        "titulo": "Calculadora de producción de nogales: kilos de nueces en cáscara y en grano",
        "titulo_seo": "Cuántos kilos de nueces da un nogal: producción por árbol, por hectárea y en grano",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de nueces en cáscara y en grano de tus nogales según los árboles, su edad, los kilos de un árbol adulto y el rendimiento de la variedad.",
        "palabras": ["cuantos kilos de nueces da un nogal", "produccion nogal por hectarea", "rendimiento nuez chandler", "nogal cuantos años para producir", "kilos nueces por arbol", "rentabilidad nogal"],
        "intro": "Pon los nogales, su edad y los kilos de nuez seca en cáscara que da un árbol adulto en tu zona. El rendimiento en grano depende de la variedad.",
        "campos": [
            {"id": "n", "etiqueta": "Número de nogales", "valor": 200, "paso": 1, "min": 0},
            {"id": "edad", "etiqueta": "Edad de los árboles desde la plantación", "valor": 10, "paso": 1, "min": 0, "unidad": "años"},
            {"id": "kg", "etiqueta": "Nuez seca en cáscara de un árbol adulto", "valor": 20, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "rend", "etiqueta": "Rendimiento en grano de la variedad", "valor": 48, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "ha", "etiqueta": "Superficie de la plantación (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pr", "etiqueta": "Precio de la nuez en cáscara (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de nogales.";
if (!(v.kg > 0)) return "Pon los kilos de un árbol adulto.";
if (!(v.rend > 0 && v.rend <= 100)) return "Pon un rendimiento en grano entre 1 y 100 %.";
if (!(v.edad >= 0)) return "Pon la edad de los árboles.";
var e = Math.floor(v.edad);
var f = e < 4 ? 0 : e >= 10 ? 1 : [0.05, 0.15, 0.3, 0.5, 0.7, 0.85][e - 4];
var c = v.n * v.kg * f, g = c * v.rend / 100;
if (f === 0) return [["Producción este año", "Un nogal injertado no suele dar una cosecha apreciable hasta el 4.º o 5.º año.", "texto"],
                     ["Producción esperada en plena producción (kg en cáscara)", v.n * v.kg, "int"]];
var r = [["Nueces en cáscara (kg)", c, "int"], ["Nueces en grano (kg)", g, "int"], ["Cáscara por árbol (kg)", c / v.n, "num"],
         ["Porcentaje de la producción adulta", f * 100, "pct"]];
if (v.ha > 0) { r.push(["Cáscara por hectárea (kg/ha)", c / v.ha, "int"]); r.push(["Árboles por hectárea", v.n / v.ha, "int"]); }
if (v.pr > 0) { r.push(["Valor de la cosecha", c * v.pr, "eur0"]); if (v.ha > 0) r.push(["Valor por hectárea", c * v.pr / v.ha, "eur0"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La nuez se cosecha cuando se abre la cáscara verde (el ruezno), y se seca hasta que el grano queda crujiente. Lo que se pesa es la nuez seca en cáscara. El <strong>rendimiento en grano</strong> es el porcentaje de ese peso que es pepita: suele estar entre el 40 y el 50 %, cerca del 48–50 % en variedades como Chandler.</p>
<code class="formula">Cáscara (kg) = árboles × kg de un árbol adulto × factor de edad<br>Grano (kg) = cáscara × rendimiento / 100</code>
<p>El factor de edad es orientativo para nogales injertados en regadío: nada hasta el 3.er año, un 5 % el 4.º, un 15 % el 5.º, un 30 % el 6.º, un 50 % el 7.º, un 70 % el 8.º, un 85 % el 9.º y la producción plena desde el 10.º.</p>
<h2>Ejemplo</h2>
<p>200 nogales Chandler de 10 años en una hectárea, con 20 kg de nuez seca por árbol: 200 × 20 = <strong>4.000 kg en cáscara</strong> por hectárea. Con un rendimiento del 48 % salen 1.920 kg de grano.</p>
<h2>Cómo interpretarlo</h2>
<p>Una plantación intensiva en regadío y en plena producción suele dar de 3.000 a 5.000 kg de nuez en cáscara por hectárea, con 150 a 280 árboles. Un nogal tradicional de semilla tarda muchos más años en producir, aunque de adulto y aislado puede dar bastante más por árbol. Las heladas tardías en la brotación y la bacteriosis pueden hundir la cosecha de un año.</p>
""",
        "faq": [
            ("¿Cuántos kilos de nueces da un nogal?", "Un nogal adulto en plantación intensiva da de 15 a 25 kg de nuez seca en cáscara. Un nogal grande aislado puede superar esa cifra."),
            ("¿Cuántos años tarda un nogal en dar nueces?", "Un nogal injertado da las primeras nueces hacia el 4.º o 5.º año y llega a plena producción hacia el 10.º. Uno de semilla puede tardar de 8 a 12 años en empezar."),
            ("¿Cuánto grano sale de un kilo de nueces?", "Entre 400 y 500 g de pepita por kilo de nuez seca en cáscara, según la variedad."),
        ],
        "relacionadas": ["produccion-almendro-kilos", "marco-plantacion", "riego-arboles-frutales", "cepas-vina-hectarea"],
    },
    {
        "slug": "plantas-fresas-metro-cuadrado",
        "titulo": "Calculadora de plantas de fresa por metro cuadrado o por bancal",
        "titulo_seo": "Cuántas plantas de fresa por metro cuadrado: marco de plantación y kilos de fresas",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas plantas de fresa caben en un bancal o una parcela según la distancia entre plantas y entre filas, y cuántos kilos de fresas puedes esperar.",
        "palabras": ["cuantas plantas de fresa por metro cuadrado", "distancia plantar fresas", "marco plantacion fresas", "kilos de fresa por planta", "fresas en bancal", "plantar fresas huerto"],
        "intro": "Pon el largo y el ancho del bancal o la parcela y a qué distancia vas a poner las plantas. Las fresas se suelen plantar a 25–35 cm entre sí.",
        "campos": [
            {"id": "largo", "etiqueta": "Largo del bancal o parcela", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ancho", "etiqueta": "Ancho del bancal o parcela", "valor": 1.2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "dp", "etiqueta": "Distancia entre plantas de una fila", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "df", "etiqueta": "Distancia entre filas", "valor": 40, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "kgp", "etiqueta": "Producción esperada por planta", "tipo": "opciones", "valor": "0.4",
             "opciones": [("0.25", "Baja: primer año o poco sol (0,25 kg)"), ("0.4", "Normal en un huerto (0,4 kg)"), ("0.7", "Alta: cultivo profesional (0,7 kg)")]},
        ],
        "calculo": r"""
if (!(v.largo > 0) || !(v.ancho > 0)) return "Pon el largo y el ancho.";
if (!(v.dp > 0) || !(v.df > 0)) return "Pon las distancias entre plantas y entre filas.";
var filas = Math.max(1, Math.floor(v.ancho * 100 / v.df + 1e-9));
var porFila = Math.max(1, Math.floor(v.largo * 100 / v.dp + 1e-9));
var n = filas * porFila, area = v.largo * v.ancho, kg = n * Number(v.kgp);
return [["Plantas de fresa", n, "int"], ["Filas", filas, "int"], ["Plantas por fila", porFila, "int"],
        ["Plantas por metro cuadrado", n / area, "num"], ["Fresas por temporada (kg)", kg, "num"],
        ["Fresas por metro cuadrado (kg)", kg / area, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada planta ocupa un rectángulo de «distancia entre plantas» por «distancia entre filas». En el ancho caben tantas filas como veces entra la distancia entre filas, y en cada fila tantas plantas como veces entra la distancia entre plantas en el largo:</p>
<code class="formula">Filas = ancho / distancia entre filas (redondeando hacia abajo)<br>Plantas por fila = largo / distancia entre plantas (redondeando hacia abajo)<br>Plantas = filas × plantas por fila</code>
<p>La producción es orientativa: en un huerto casero una planta suele dar de 0,25 a 0,5 kg de fresas por temporada, y en cultivo profesional con riego por goteo, acolchado y variedades de día neutro, de 0,6 a 1 kg.</p>
<h2>Ejemplo</h2>
<p>Un bancal de 3 × 1,2 m con plantas a 30 cm y filas a 40 cm: 3 filas de 10 plantas, <strong>30 plantas de fresa</strong>, unas 8 por metro cuadrado. A 0,4 kg por planta, unos 12 kg de fresas por temporada.</p>
<h2>Consejos</h2>
<p>Las fresas necesitan al menos 6 horas de sol, un suelo suelto y algo ácido, y riego frecuente sin encharcar. Se plantan en otoño o al final del invierno, con la corona a ras de suelo. Las plantas producen bien 2 o 3 años; después conviene renovarlas con los estolones.</p>
""",
        "faq": [
            ("¿Cuántas plantas de fresa caben en un metro cuadrado?", "De 6 a 10 plantas, a 25–35 cm entre plantas y 35–45 cm entre filas. En cultivo profesional se ponen unas 6 o 7 por metro cuadrado."),
            ("¿Cuántos kilos de fresas da una planta?", "En un huerto, de 250 a 500 g por temporada. En cultivo profesional, de 600 g a 1 kg."),
            ("¿Cuántas plantas de fresa necesito para una familia?", "Para tener fresas frescas en temporada, unas 20 a 30 plantas bastan para una familia de 4, que dan de 8 a 12 kg."),
        ],
        "relacionadas": ["plantas-por-metro-cuadrado", "marco-plantacion", "produccion-huerto", "tierra-bancal-elevado"],
    },
    {
        "slug": "produccion-castano-castanas",
        "titulo": "Calculadora de producción de castaños: kilos de castañas por árbol y por hectárea",
        "titulo_seo": "Cuántos kilos de castañas da un castaño: producción según los árboles y la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos y el número de castañas de un castañar según los árboles, su edad, los kilos de un castaño adulto y el calibre, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos de castañas da un castaño", "produccion castaño por hectarea", "castaño cuantos años para dar castañas", "kilos castañas por arbol", "rentabilidad castaño", "calibre castañas por kilo"],
        "intro": "Pon los castaños, los años desde que se injertaron o plantaron y los kilos que da un árbol adulto en tu zona. El calibre y el precio son opcionales.",
        "campos": [
            {"id": "n", "etiqueta": "Número de castaños", "valor": 150, "paso": 1, "min": 0},
            {"id": "edad", "etiqueta": "Años desde la plantación o el injerto", "valor": 15, "paso": 1, "min": 0, "unidad": "años"},
            {"id": "kg", "etiqueta": "Castañas de un árbol adulto", "valor": 25, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "cal", "etiqueta": "Calibre: castañas por kilo (opcional)", "valor": 80, "paso": 1, "min": 0},
            {"id": "ha", "etiqueta": "Superficie del castañar (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pr", "etiqueta": "Precio de la castaña (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de castaños.";
if (!(v.kg > 0)) return "Pon los kilos de un árbol adulto.";
if (!(v.edad >= 0)) return "Pon los años de los árboles.";
var e = Math.floor(v.edad);
var f = e < 4 ? 0 : e >= 15 ? 1 : [0.05, 0.1, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95][e - 4];
if (f === 0) return [["Producción este año", "Un castaño injertado no suele dar una cosecha apreciable hasta el 4.º o 5.º año.", "texto"],
                     ["Producción esperada en plena producción (kg)", v.n * v.kg, "int"]];
var c = v.n * v.kg * f;
var r = [["Castañas (kg)", c, "int"], ["Castañas por árbol (kg)", c / v.n, "num"], ["Porcentaje de la producción adulta", f * 100, "pct"]];
if (v.cal > 0) r.push(["Número de castañas, aproximado", c * v.cal, "int"]);
if (v.ha > 0) { r.push(["Castañas por hectárea (kg/ha)", c / v.ha, "int"]); r.push(["Árboles por hectárea", v.n / v.ha, "int"]); }
if (v.pr > 0) { r.push(["Valor de la cosecha", c * v.pr, "eur0"]); if (v.ha > 0) r.push(["Valor por hectárea", c * v.pr / v.ha, "eur0"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La producción es el número de árboles por los kilos que da un castaño adulto, corregidos por un factor de edad orientativo para castaños injertados: nada hasta el 3.er año, un 5 % el 4.º, y de ahí sube poco a poco (un 25 % el 7.º, un 55 % el 10.º, un 85 % el 13.º) hasta la plena producción hacia el 15.º año.</p>
<code class="formula">Castañas (kg) = árboles × kg de un árbol adulto × factor de edad<br>Número de castañas = kg × castañas por kilo</code>
<p>El calibre se expresa en castañas por kilo: las de calibre grande, muy valoradas para asar y para marrón glacé, van de 50 a 70 por kilo, y las pequeñas pasan de 100.</p>
<h2>Ejemplo</h2>
<p>150 castaños de 15 años en una hectárea, con 25 kg cada uno: 150 × 25 = <strong>3.750 kg de castañas</strong> por hectárea, unas 300.000 castañas con un calibre de 80 por kilo.</p>
<h2>Cómo interpretarlo</h2>
<p>Un castaño adulto en plantación suele dar de 15 a 40 kg, y los grandes castaños centenarios de los soutos tradicionales pueden dar bastante más, aunque con años muy irregulares. La avispilla del castaño, el chancro y la tinta, y los veranos secos pueden reducir mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántos kilos de castañas da un castaño?", "Un castaño adulto en plantación da de 15 a 40 kg por año. Uno joven, de 5 a 8 años, se queda en unos pocos kilos."),
            ("¿Cuántos años tarda un castaño en dar castañas?", "Un castaño injertado empieza a dar castañas hacia el 4.º o 5.º año y llega a plena producción hacia los 15. Uno de semilla puede tardar más de 10 años."),
            ("¿Cuántas castañas hay en un kilo?", "Depende del calibre: de 50 a 70 las grandes, de 70 a 90 las medianas y más de 100 las pequeñas."),
        ],
        "relacionadas": ["produccion-nogal-nueces", "produccion-almendro-kilos", "marco-plantacion", "riego-arboles-frutales"],
    },
    {
        "slug": "litros-vino-kilos-uva",
        "titulo": "Calculadora de litros de vino por kilos de uva",
        "titulo_seo": "Cuántos litros de vino salen de 100 kilos de uva: mosto, vino y grado probable",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos litros de mosto y de vino salen de tus kilos de uva tinta o blanca, cuántas botellas llenas y qué grado de alcohol tendrá según el azúcar.",
        "palabras": ["cuantos litros de vino salen de 100 kilos de uva", "kilos de uva por litro de vino", "rendimiento uva vino", "vino casero cantidades", "grado alcoholico probable mosto", "cuanta uva para una botella de vino"],
        "intro": "Pon los kilos de uva y el tipo de vino. Si sabes el azúcar del mosto (con un refractómetro o un mostímetro), ponlo para calcular el grado probable.",
        "campos": [
            {"id": "kg", "etiqueta": "Uva", "valor": 100, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "tipo", "etiqueta": "Tipo de vino", "tipo": "opciones", "valor": "0.70",
             "opciones": [("0.70", "Tinto (fermentado con la piel y prensado)"), ("0.65", "Rosado"), ("0.62", "Blanco (solo el mosto prensado)")]},
            {"id": "az", "etiqueta": "Azúcar del mosto (opcional)", "valor": 220, "paso": "any", "min": 0, "unidad": "g/L"},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Pon los kilos de uva.";
var mosto = v.kg * Number(v.tipo), vino = mosto * 0.95;
var r = [["Mosto (litros)", mosto, "num"], ["Vino tras trasiegos y lías (litros)", vino, "num"],
         ["Botellas de 75 cl", Math.floor(vino / 0.75), "int"], ["Uva por botella (kg)", 0.75 / (Number(v.tipo) * 0.95), "num"],
         ["Orujo y raspón que quedan, aproximado (kg)", v.kg * (1 - Number(v.tipo)), "int"]];
if (v.az > 0) r.push(["Grado alcohólico probable", v.az / 16.83, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>De cada kilo de uva sale una parte de mosto (el zumo) y el resto queda como orujo (pieles y pepitas) y raspón. En vinificación casera o pequeña bodega se suele contar unos 0,70 litros de mosto por kilo en tinto, que se prensa después de fermentar con la piel, 0,65 en rosado y unos 0,62 en blanco, donde se prensa la uva antes de fermentar. Después se pierde alrededor de un 5 % en los trasiegos y las lías.</p>
<code class="formula">Mosto (L) = kg de uva × rendimiento<br>Vino (L) ≈ mosto × 0,95<br>Grado probable (% vol) ≈ azúcar (g/L) / 16,83</code>
<p>El grado alcohólico probable usa el factor habitual en enología: hacen falta unos 16,83 g de azúcar por litro de mosto para obtener 1 % vol de alcohol si fermenta todo.</p>
<h2>Ejemplo</h2>
<p>100 kg de uva tinta dan unos 70 litros de mosto y <strong>unos 66,5 litros de vino</strong>, 88 botellas de 75 cl; es decir, alrededor de 1,1 kg de uva por botella. Con 220 g/L de azúcar, el vino tendrá unos 13,1 % vol.</p>
<h2>Cómo interpretarlo</h2>
<p>El rendimiento cambia con la variedad, lo madura que esté la uva y lo fuerte que se prense: con prensas pequeñas manuales se saca menos, y las bodegas que buscan calidad no aprovechan el último prensado. Si el vino no termina de fermentar, quedará azúcar residual y menos grados de los calculados.</p>
""",
        "faq": [
            ("¿Cuántos litros de vino salen de 100 kilos de uva?", "Unos 65–70 litros de vino tinto y unos 60 litros de blanco, después de los trasiegos."),
            ("¿Cuántos kilos de uva hacen falta para una botella de vino?", "Alrededor de 1,1 kg en tinto y 1,3 kg en blanco por botella de 75 cl."),
            ("¿Cómo se calcula el grado de un vino a partir del mosto?", "Se divide el azúcar del mosto en g/L entre 16,83. Un mosto con 230 g/L dará un vino de unos 13,7 % vol si fermenta todo el azúcar."),
        ],
        "relacionadas": ["cepas-vina-hectarea", "rendimiento-aceite-aceituna", "cerveza-casera-densidad", "licor-casero-graduacion"],
    },
    {
        "slug": "produccion-pistachero-kilos",
        "titulo": "Calculadora de producción de pistacheros: kilos de pistacho por árbol y por hectárea",
        "titulo_seo": "Cuántos kilos de pistacho da un pistachero: producción según la edad, en cáscara y en grano",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de pistacho seco en cáscara y en grano de tu plantación según los árboles, su edad, los kilos de un árbol adulto y el rendimiento.",
        "palabras": ["cuantos kilos de pistacho da un arbol", "produccion pistacho por hectarea", "pistachero cuantos años para producir", "rendimiento pistacho secano regadio", "kilos pistacho por arbol", "rentabilidad pistacho"],
        "intro": "Pon los pistacheros hembra (los machos solo polinizan), los años desde la plantación y los kilos de pistacho seco en cáscara de un árbol adulto en tu zona.",
        "campos": [
            {"id": "n", "etiqueta": "Pistacheros hembra", "valor": 280, "paso": 1, "min": 0},
            {"id": "edad", "etiqueta": "Años desde la plantación", "valor": 12, "paso": 1, "min": 0, "unidad": "años"},
            {"id": "kg", "etiqueta": "Pistacho seco en cáscara de un árbol adulto", "valor": 8, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "rend", "etiqueta": "Grano sobre el peso en cáscara", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "ha", "etiqueta": "Superficie de la plantación (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pr", "etiqueta": "Precio del pistacho en cáscara (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de pistacheros hembra.";
if (!(v.kg > 0)) return "Pon los kilos de un árbol adulto.";
if (!(v.rend > 0 && v.rend <= 100)) return "Pon un rendimiento en grano entre 1 y 100 %.";
if (!(v.edad >= 0)) return "Pon los años de los árboles.";
var e = Math.floor(v.edad);
var f = e < 5 ? 0 : e >= 13 ? 1 : [0.05, 0.1, 0.2, 0.35, 0.5, 0.65, 0.8, 0.9][e - 5];
if (f === 0) return [["Producción este año", "Un pistachero no suele dar una cosecha apreciable hasta el 5.º o 6.º año desde la plantación.", "texto"],
                     ["Producción esperada en plena producción (kg en cáscara)", v.n * v.kg, "int"]];
var c = v.n * v.kg * f, g = c * v.rend / 100;
var r = [["Pistacho seco en cáscara (kg)", c, "int"], ["Pistacho en grano (kg)", g, "int"], ["Cáscara por árbol (kg)", c / v.n, "num"],
         ["Porcentaje de la producción adulta", f * 100, "pct"]];
if (v.ha > 0) { r.push(["Cáscara por hectárea (kg/ha)", c / v.ha, "int"]); r.push(["Árboles hembra por hectárea", v.n / v.ha, "int"]); }
if (v.pr > 0) { r.push(["Valor de la cosecha", c * v.pr, "eur0"]); if (v.ha > 0) r.push(["Valor por hectárea", c * v.pr / v.ha, "eur0"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El pistacho se cosecha con la piel (el pellejo o epicarpio), se pela y se seca. Lo que se pesa y se vende es el pistacho seco en cáscara. La producción es el número de árboles hembra por los kilos de un árbol adulto, corregidos por un factor de edad orientativo: nada hasta el 4.º año, un 5 % el 5.º, un 20 % el 7.º, un 50 % el 9.º, un 80 % el 11.º y plena producción desde el 13.º.</p>
<code class="formula">Cáscara (kg) = árboles hembra × kg de un árbol adulto × factor de edad<br>Grano (kg) = cáscara × rendimiento / 100</code>
<p>El grano suele ser alrededor de la mitad del peso del pistacho seco en cáscara.</p>
<h2>Ejemplo</h2>
<p>280 pistacheros de 12 años en una hectárea de secano, con 8 kg por árbol adulto: 280 × 8 × 0,9 = <strong>2.016 kg de pistacho en cáscara</strong> y unos 1.008 kg de grano.</p>
<h2>Cómo interpretarlo</h2>
<p>El pistachero es muy vecero: alterna años de mucha cosecha con años flojos, así que conviene pensar en la media de dos años. En secano, un árbol adulto suele dar de 3 a 10 kg, y en regadío, de 10 a 20 kg o más. Necesita un macho cada 8 a 12 hembras para la polinización, y los inviernos con pocas horas de frío reducen la cosecha.</p>
""",
        "faq": [
            ("¿Cuántos kilos de pistacho da un árbol?", "En secano, de 3 a 10 kg de pistacho seco en cáscara por árbol adulto; en regadío, de 10 a 20 kg o más, con mucha diferencia entre años."),
            ("¿Cuántos años tarda un pistachero en producir?", "Da las primeras cosechas hacia el 5.º o 6.º año desde la plantación y llega a plena producción hacia el 12.º o 13.º."),
            ("¿Cuántos pistacheros se plantan por hectárea?", "Entre 200 y 400, con un macho por cada 8 a 12 hembras. Un marco habitual es de 7 × 5 o 7 × 6 m."),
        ],
        "relacionadas": ["produccion-almendro-kilos", "produccion-nogal-nueces", "marco-plantacion", "poda-olivo-produccion-alternancia"],
    },
{
        "slug": "volumen-silo-ensilado",
        "titulo": "Calculadora de capacidad de un silo de ensilado",
        "titulo_seo": "Cuántas toneladas de ensilado caben en un silo de trinchera o de torre y para cuántos días da",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el volumen y las toneladas de ensilado de maíz o hierba de un silo de trinchera o de torre, la materia seca y cuántos días de comida da para tu ganado.",
        "palabras": ["capacidad silo ensilado", "toneladas ensilado silo trinchera", "densidad ensilado maiz", "calcular silo de maiz", "cuanto ensilado necesito vacas", "volumen silo"],
        "intro": "Elige el tipo de silo y pon sus medidas. La densidad depende de lo bien pisado que esté: un silo de maíz bien compactado tiene unos 700 kg/m³.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de silo", "tipo": "opciones", "valor": "trin", "opciones": [("trin", "Trinchera o plataforma (rectangular)"), ("torre", "Torre (cilíndrico)")]},
            {"id": "l", "etiqueta": "Largo", "valor": 30, "paso": "any", "min": 0, "unidad": "m", "segun": {"tipo": {"trin": "Largo", "torre": None}}},
            {"id": "a", "etiqueta": "Ancho", "valor": 10, "paso": "any", "min": 0, "unidad": "m", "segun": {"tipo": {"trin": "Ancho", "torre": "Diámetro interior"}}},
            {"id": "h", "etiqueta": "Altura media del ensilado", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "dens", "etiqueta": "Densidad del ensilado", "valor": 700, "paso": "any", "min": 0, "unidad": "kg/m³"},
            {"id": "ms", "etiqueta": "Materia seca", "valor": 33, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "perd", "etiqueta": "Pérdidas de conservación", "valor": 10, "paso": "any", "min": 0, "max": 90, "unidad": "%"},
            {"id": "anim", "etiqueta": "Número de animales", "valor": 50, "paso": "any", "min": 0},
            {"id": "cons", "etiqueta": "Ensilado por animal y día", "valor": 30, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.a > 0) || !(v.h > 0) || (v.tipo === "trin" && !(v.l > 0))) return "Pon las medidas del silo.";
if (!(v.dens > 0)) return "Pon la densidad del ensilado.";
if (!(v.ms > 0 && v.ms <= 100) || !(v.perd >= 0 && v.perd < 100)) return "Revisa la materia seca y las pérdidas.";
var vol = v.tipo === "trin" ? v.l * v.a * v.h : Math.PI * v.a * v.a / 4 * v.h;
var t = vol * v.dens / 1000, util = t * (1 - v.perd / 100);
var r = [["Ensilado que cabe (t de materia fresca)", t, "num"], ["Volumen del silo (m³)", vol, "num"],
         ["Materia seca (t)", t * v.ms / 100, "num"], ["Ensilado aprovechable tras las pérdidas (t)", util, "num"],
         ["Densidad en materia seca (kg MS/m³)", v.dens * v.ms / 100, "int"]];
if (v.anim > 0 && v.cons > 0) r.push(["Días de comida para tus animales", util * 1000 / (v.anim * v.cons), "dias"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El volumen de un silo de trinchera es largo × ancho × altura media, y el de una torre, π × diámetro² / 4 × altura. Las toneladas salen de multiplicar por la densidad del ensilado:</p>
<code class="formula">toneladas = volumen (m³) × densidad (kg/m³) / 1.000<br>materia seca = toneladas × % MS<br>días = toneladas × (1 − pérdidas) × 1.000 / (animales × kg por animal y día)</code>
<h2>Ejemplo</h2>
<p>Una trinchera de 30 × 10 m con 3 m de ensilado de maíz tiene 900 m³. A 700 kg/m³ caben <strong>630 t</strong>, con un 33 % de materia seca: 208 t de MS. Con un 10 % de pérdidas quedan 567 t, que dan para 378 días a 50 vacas que comen 30 kg al día.</p>
<h2>Cómo interpretarlo</h2>
<p>La densidad es lo que más cambia el resultado: un silo de maíz bien pisado tiene unos 650–800 kg/m³ de materia fresca (alrededor de 225–250 kg de materia seca por m³), y uno de hierba, algo menos. Cuanto más compacto, menos aire queda y menos se pierde. Las pérdidas habituales están entre el 8 y el 20 %, más en la capa de arriba y en el frente si se avanza despacio. Para saber la densidad real, pesa una muestra de volumen conocido.</p>
""",
        "faq": [
            ("¿Cuántos kilos pesa un metro cúbico de ensilado de maíz?", "Entre 650 y 800 kg de materia fresca si está bien pisado. Con un 33 % de materia seca son unos 215–265 kg de MS por m³."),
            ("¿Cuánto ensilado come una vaca al día?", "Una vaca de leche puede comer entre 25 y 40 kg de ensilado de maíz al día según la ración; una de carne o una novilla, menos."),
            ("¿Cuánto se pierde en un silo?", "Normalmente entre un 8 y un 20 % de la materia seca, por la fermentación, el aire que entra al abrirlo y la capa superior estropeada."),
        ],
        "relacionadas": ["heno-pacas-animales", "pienso-ganado-consumo", "carga-ganadera-pasto", "consumo-agua-animales-granja"],
    },
{
        "slug": "diametro-tuberia-riego",
        "titulo": "Calculadora de diámetro de tubería de riego y pérdida de carga",
        "titulo_seo": "Qué diámetro de tubería de riego necesito según el caudal, y cuánta presión se pierde",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el diámetro interior mínimo de una tubería de riego según el caudal y la velocidad del agua, y la pérdida de presión de tu tubería con Hazen-Williams.",
        "palabras": ["diametro tuberia riego", "que diametro de tuberia necesito", "perdida de carga tuberia", "calculo tuberia polietileno riego", "caudal tuberia 32 mm", "hazen williams calculadora"],
        "intro": "Pon el caudal que tiene que pasar (la suma de goteros o aspersores que riegan a la vez), el diámetro interior de la tubería que quieres comprobar y su longitud.",
        "campos": [
            {"id": "q", "etiqueta": "Caudal", "valor": 30, "paso": "any", "min": 0, "unidad": "L/min"},
            {"id": "vmax", "etiqueta": "Velocidad máxima del agua", "valor": 1.5, "paso": "any", "min": 0, "unidad": "m/s"},
            {"id": "d", "etiqueta": "Diámetro interior de tu tubería", "valor": 26, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "l", "etiqueta": "Longitud de la tubería", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "mat", "etiqueta": "Material", "tipo": "opciones", "valor": "150", "opciones": [("150", "Polietileno o PVC (C = 150)"), ("130", "Polietileno viejo o con incrustaciones (C = 130)"), ("120", "Acero galvanizado (C = 120)")]},
        ],
        "calculo": r"""
if (!(v.q > 0)) return "Pon el caudal.";
if (!(v.vmax > 0)) return "Pon la velocidad máxima (1,5 m/s es lo habitual en riego).";
var Q = v.q / 60000, dmin = Math.sqrt(4 * Q / (Math.PI * v.vmax)) * 1000;
var r = [["Diámetro interior mínimo (mm)", dmin, "num"], ["Caudal (m³/h)", v.q * 0.06, "num"]];
if (v.d > 0) {
  var D = v.d / 1000, vel = Q / (Math.PI * D * D / 4);
  var hf = 10.67 * Math.pow(Q, 1.852) / (Math.pow(v.mat, 1.852) * Math.pow(D, 4.8704));
  r.push(["Velocidad del agua en tu tubería (m/s)", vel, "num"]);
  r.push(["Pérdida de carga por cada 100 m (m.c.a.)", hf * 100, "num"]);
  if (v.l > 0) { r.push(["Pérdida de carga en toda la tubería (m.c.a.)", hf * v.l, "num"]); r.push(["Pérdida de presión en toda la tubería (bar)", hf * v.l * 0.0981, "num"]); }
  r.push(["¿Vale tu tubería?", vel <= v.vmax ? "Sí: el agua va a menos de " + String(v.vmax).replace(".", ",") + " m/s" : "Se queda pequeña: el agua va demasiado rápido", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El caudal es la velocidad del agua por la sección de la tubería. Para no perder demasiada presión ni tener golpes de ariete, en riego se procura que el agua no pase de 1,5 m/s (algunos usan 2 m/s en tuberías principales). De ahí sale el diámetro interior mínimo:</p>
<code class="formula">D mínimo = √(4 × Q / (π × v máx))</code>
<p>La pérdida de carga (presión que se pierde por el rozamiento) se calcula con la fórmula de Hazen-Williams, con el caudal Q en m³/s, el diámetro D en metros y el coeficiente C del material:</p>
<code class="formula">pérdida (m) = 10,67 × L × Q^1,852 / (C^1,852 × D^4,87)<br>1 m de columna de agua = 0,0981 bar</code>
<h2>Ejemplo</h2>
<p>Para 30 L/min (1,8 m³/h) a 1,5 m/s hace falta un diámetro interior de al menos <strong>20,6 mm</strong>. Una tubería de polietileno de 32 mm con 26 mm de diámetro interior lleva el agua a 0,94 m/s y pierde unos 4 m de columna de agua (0,39 bar) cada 100 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Ojo: las tuberías de polietileno se venden por el diámetro exterior. El interior depende del grosor de la pared y de la presión nominal (PN): una de 32 mm puede tener de 26 a 28 mm por dentro. Mira la ficha del fabricante. Si la pérdida de presión en toda la tubería es mayor que lo que te sobra de la bomba o la red, sube un diámetro. Los codos, las llaves y los filtros añaden algo más de pérdida (un 10–20 % suele bastar como margen).</p>
""",
        "faq": [
            ("¿Qué diámetro de tubería necesito para 2.000 litros por hora?", "2.000 L/h son 33 L/min: a 1,5 m/s hace falta un diámetro interior de unos 22 mm, así que una tubería de polietileno de 32 mm va bien."),
            ("¿Qué velocidad del agua es la recomendada en riego?", "Entre 0,5 y 1,5 m/s. Por encima hay más pérdida de presión, ruido y golpes de ariete al cerrar las llaves."),
            ("¿Cuánta presión se pierde en una tubería?", "Depende mucho del diámetro: al reducir el diámetro a la mitad, la pérdida se multiplica por unas 29. Por eso conviene no quedarse justo."),
        ],
        "relacionadas": ["caudal-bomba-riego-altura", "goteo-tiempo-riego", "litros-por-minuto-caudal", "ley-de-poiseuille-caudal"],
    },
    {
        "slug": "hanegadas-tahullas-a-hectareas",
        "titulo": "Conversor de hanegadas, tahúllas, mojadas y cuarteradas a hectáreas",
        "titulo_seo": "Hanegadas, tahúllas, mojadas y cuarteradas a hectáreas y metros cuadrados",
        "categoria": "jardin-y-campo",
        "descripcion": "Pasa hanegadas valencianas, tahúllas murcianas, mojadas catalanas y cuarteradas mallorquinas a hectáreas y m², y al revés, o usa el valor de tu zona.",
        "palabras": ["hanegada a metros cuadrados", "cuanto es una hanegada", "tahulla en metros", "tahulla a hectareas", "mojada en metros cuadrados", "cuarterada a hectareas", "fanecada metros"],
        "intro": "Escribe la superficie y su unidad. Estas medidas cambian de un pueblo a otro: si en tu zona se usa otro valor, elige «Otra medida de mi zona» y pon cuántos m² tiene.",
        "campos": [
            {"id": "x", "etiqueta": "Superficie", "valor": 10, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "831", "opciones": [("831", "Hanegadas o fanecadas (Valencia, 831 m²)"), ("1118", "Tahúllas (Murcia, 1.118 m²)"), ("4896", "Mojadas (Barcelona, 4.896 m²)"), ("7103", "Cuarteradas (Mallorca, 7.103 m²)"), ("10000", "Hectáreas"), ("1", "Metros cuadrados"), ("zona", "Otra medida de mi zona")]},
            {"id": "mz", "etiqueta": "Metros cuadrados de la medida de tu zona", "valor": 1000, "paso": "any", "min": 0, "unidad": "m²", "segun": {"u": {"831": None, "1118": None, "4896": None, "7103": None, "10000": None, "1": None, "zona": "Metros cuadrados de la medida de tu zona"}}},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "Escribe una superficie mayor que 0.";
var f = v.u === "zona" ? v.mz : Number(v.u);
if (!(f > 0)) return "Pon cuántos metros cuadrados tiene la medida de tu zona.";
var m2 = v.x * f;
return [["Hectáreas", m2 / 10000, "num"], ["Metros cuadrados", m2, "int"], ["Hanegadas (831 m²)", m2 / 831, "num"],
        ["Tahúllas (1.118 m²)", m2 / 1118, "num"], ["Mojadas (4.896 m²)", m2 / 4896, "num"], ["Cuarteradas (7.103 m²)", m2 / 7103, "num"],
        ["Fanegas de Castilla (6.440 m²)", m2 / 6439.56, "num"]];
""",
        "explicacion": """
<h2>Las medidas tradicionales del Mediterráneo</h2>
<p>Antes del sistema métrico, cada zona medía la tierra a su manera, y muchas escrituras, catastros antiguos y conversaciones de pueblo siguen usando estas unidades. Los valores más habituales son:</p>
<ul>
<li><strong>Hanegada o fanecada</strong> (Comunidad Valenciana): 831 m². Doce hanegadas son casi una hectárea.</li>
<li><strong>Tahúlla</strong> (huerta de Murcia y parte de Alicante): 1.118 m².</li>
<li><strong>Mojada</strong> (Barcelona y buena parte de Cataluña): 4.896 m², la mitad de una hectárea, aproximadamente.</li>
<li><strong>Cuarterada</strong> (Mallorca): 7.103 m².</li>
</ul>
<code class="formula">m² = superficie × m² de la unidad<br>hectáreas = m² / 10.000</code>
<h2>Ejemplo</h2>
<p>Un campo de 10 hanegadas tiene 10 × 831 = 8.310 m², es decir, <strong>0,83 hectáreas</strong>. Son unas 7,4 tahúllas o 1,7 mojadas.</p>
<h2>Cómo interpretarlo</h2>
<p>Son valores de referencia: la tahúlla de la Vega Baja, la mojada de otras comarcas catalanas o la cuarterada de Menorca e Ibiza pueden ser algo distintas. Si tienes una escritura o un dato de la cámara agraria con los m² exactos de la unidad de tu pueblo, usa «Otra medida de mi zona». Para trámites oficiales vale siempre la superficie del Catastro en m² o hectáreas.</p>
""",
        "faq": [
            ("¿Cuántos metros cuadrados tiene una hanegada?", "831 m² en la Comunidad Valenciana. Una hectárea son unas 12 hanegadas."),
            ("¿Cuánto es una tahúlla en metros?", "En la huerta de Murcia, 1.118 m². Unas 9 tahúllas hacen una hectárea."),
            ("¿Cuánto mide una mojada?", "Unos 4.896 m² en la zona de Barcelona, casi media hectárea, aunque en otras comarcas puede variar."),
        ],
        "relacionadas": ["fanegas-a-hectareas", "hectareas-metros", "acres-a-hectareas", "marco-plantacion"],
    },
    {
        "slug": "plastico-invernadero-tunel",
        "titulo": "Calculadora de plástico para invernadero de túnel",
        "titulo_seo": "Metros de plástico para un invernadero de túnel según ancho, alto y largo",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el ancho y el largo de la lámina de plástico para cubrir un invernadero o microtúnel, los frontales, los m² totales y lo que pesa según las galgas.",
        "palabras": ["plastico invernadero tunel metros", "cuanto plastico necesito invernadero", "ancho plastico invernadero", "plastico 800 galgas peso", "microtunel plastico medidas", "lamina invernadero calcular"],
        "intro": "Pon el ancho del túnel en el suelo, su altura en el centro y el largo. Añade lo que vas a enterrar a cada lado y lo que sobra en cada extremo para sujetarlo.",
        "campos": [
            {"id": "an", "etiqueta": "Ancho del túnel en el suelo", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "al", "etiqueta": "Altura en el centro", "valor": 2.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "la", "etiqueta": "Largo del túnel", "valor": 20, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "en", "etiqueta": "Plástico para enterrar o sujetar en cada lateral", "valor": 0.3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ex", "etiqueta": "Sobrante en cada extremo", "valor": 0.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "fr", "etiqueta": "Frontales", "tipo": "opciones", "valor": "si", "opciones": [("si", "Cerrar también los dos frontales con plástico"), ("no", "Sin frontales (o de otro material)")]},
            {"id": "mi", "etiqueta": "Grosor del plástico", "valor": 200, "paso": "any", "min": 0, "unidad": "micras", "ayuda": "200 micras son 800 galgas (1 galga = 0,25 micras)."},
        ],
        "calculo": r"""
if (!(v.an > 0) || !(v.al > 0) || !(v.la > 0)) return "Pon el ancho, la altura y el largo del túnel.";
var a = v.an / 2, b = v.al;
var arco = Math.PI / 2 * (3 * (a + b) - Math.sqrt((3 * a + b) * (a + 3 * b)));
var ancho = arco + 2 * (v.en || 0), largo = v.la + 2 * (v.ex || 0);
var cub = ancho * largo, fro = v.fr === "si" ? Math.PI * a * b : 0;
var tot = cub + fro;
var r = [["Ancho de la lámina para la cubierta (m)", ancho, "num"],
         ["Largo de la lámina (m)", largo, "num"],
         ["Plástico de la cubierta (m²)", cub, "num"]];
if (fro > 0) r.push(["Plástico de los dos frontales (m²)", fro, "num"]);
r.push(["Plástico total (m²)", tot, "num"]);
r.push(["Longitud del arco (m)", arco, "num"]);
r.push(["Superficie cubierta en el suelo (m²)", v.an * v.la, "num"]);
if (v.mi > 0) r.push(["Peso del plástico (kg)", tot * v.mi * 1e-6 * 920, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El arco del túnel se trata como media elipse, con la mitad del ancho y la altura como semiejes (si la altura es la mitad del ancho, es un medio círculo). Su longitud se obtiene con la aproximación de Ramanujan:</p>
<code class="formula">arco = π/2 × (3(a + b) − √((3a + b)(a + 3b)))<br>a = ancho / 2 · b = altura</code>
<p>Al arco se le suma lo que se entierra a cada lado, y al largo lo que sobra en cada extremo. Cada frontal es media elipse, con un área de π × a × b / 2. El peso se calcula con la densidad del polietileno (920 kg/m³):</p>
<code class="formula">kg = m² × micras / 1.000.000 × 920</code>
<h2>Ejemplo</h2>
<p>Un túnel de 5 m de ancho, 2,5 m de alto y 20 m de largo tiene un arco de 7,85 m. Enterrando 30 cm a cada lado, la lámina tiene que medir <strong>8,45 m de ancho y 21 m de largo</strong> (177 m²). Los frontales suman 19,6 m² más: 197 m² en total, que en 800 galgas pesan unos 36 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>El plástico de invernadero se vende en anchos fijos (por ejemplo 6, 8, 10 o 12 m): elige el siguiente ancho que cubra tu medida. Para los frontales se suelen aprovechar recortes, pero deja algo de margen para las puertas y para fijarlo al marco. Si el túnel tiene paredes laterales rectas, mide el contorno de un arco con una cinta y usa ese dato como referencia.</p>
""",
        "faq": [
            ("¿Qué ancho de plástico necesito para un túnel de 3 metros?", "Si tiene 1,5 m de alto en el centro, el arco mide unos 4,7 m; con 30 cm para enterrar a cada lado necesitas un plástico de al menos 5,3 m, así que uno de 6 m."),
            ("¿Qué son las galgas del plástico?", "Una medida del grosor: 1 galga son 0,25 micras. Para invernaderos se usa de 600 a 800 galgas (150 a 200 micras); para microtúneles, menos."),
            ("¿Cuánto dura el plástico de invernadero?", "El tratado contra los rayos ultravioleta dura de 2 a 4 campañas según el grosor y el sol de la zona; el plástico normal se rompe en pocos meses."),
        ],
        "relacionadas": ["invernadero-ventilacion-renovaciones", "invernadero-calefaccion", "sombreo-malla-invernadero", "tierra-bancal-elevado"],
    },
    {
        "slug": "pacas-heno-hectarea",
        "titulo": "Calculadora de pacas de paja o heno por hectárea",
        "titulo_seo": "Cuántas pacas de paja o heno salen por hectárea según el rendimiento",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas pacas pequeñas, grandes o redondas de paja o heno saldrán de tu campo según las hectáreas, los kilos por hectárea y el peso de cada paca.",
        "palabras": ["cuantas pacas salen por hectarea", "pacas de paja por hectarea", "rendimiento heno hectarea", "peso paca de paja", "pacas alfalfa hectarea", "paca grande cuanto pesa"],
        "intro": "Pon las hectáreas, los kilos de paja o heno que esperas por hectárea y el tipo de paca. Si sabes lo que pesan tus pacas, elige «Otro peso».",
        "campos": [
            {"id": "ha", "etiqueta": "Superficie", "valor": 10, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "kh", "etiqueta": "Paja o heno por hectárea", "valor": 3000, "paso": "any", "min": 0, "unidad": "kg/ha"},
            {"id": "p", "etiqueta": "Tipo de paca", "tipo": "opciones", "valor": "22", "opciones": [("22", "Pequeña (unos 22 kg)"), ("300", "Gran paca de 120 × 70 cm (unos 300 kg)"), ("400", "Gran paca de 120 × 90 cm (unos 400 kg)"), ("250", "Redonda de 1,2 m (unos 250 kg)"), ("400r", "Redonda de 1,5 m (unos 400 kg)"), ("otro", "Otro peso")]},
            {"id": "po", "etiqueta": "Peso de cada paca", "valor": 350, "paso": "any", "min": 0, "unidad": "kg", "segun": {"p": {"22": None, "300": None, "400": None, "250": None, "400r": None, "otro": "Peso de cada paca"}}},
            {"id": "pr", "etiqueta": "Precio por paca (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.ha > 0)) return "Pon la superficie en hectáreas.";
if (!(v.kh > 0)) return "Pon los kilos por hectárea.";
var kg = v.p === "otro" ? v.po : parseFloat(v.p);
if (!(kg > 0)) return "Pon el peso de cada paca.";
var tot = v.ha * v.kh, n = tot / kg;
var r = [["Pacas en total", Math.round(n), "int"],
         ["Pacas por hectárea", n / v.ha, "num"],
         ["Cosecha total (kg)", tot, "int"],
         ["Cosecha total (toneladas)", tot / 1000, "num"]];
if (v.pr > 0) { r.push(["Valor de las pacas", Math.round(n) * v.pr, "eur0"]); r.push(["Precio por tonelada", v.pr / kg * 1000, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Basta con dividir lo que se cosecha entre lo que pesa cada paca:</p>
<code class="formula">kg totales = hectáreas × kg por hectárea<br>pacas = kg totales / peso de una paca</code>
<h2>Ejemplo</h2>
<p>10 hectáreas de paja de cereal a 3.000 kg/ha dan 30 toneladas. En pacas pequeñas de 22 kg son <strong>unas 1.364 pacas</strong>, 136 por hectárea. En grandes pacas de 400 kg serían 75.</p>
<h2>Cómo interpretarlo</h2>
<p>El rendimiento cambia mucho. La paja de trigo o cebada suele dar de 2.000 a 4.000 kg/ha en secano y más en regadío, según la altura del corte y la variedad. La alfalfa en regadío da de 1.500 a 3.000 kg de heno por hectárea en cada corte, con varios cortes al año. El peso de las pacas depende de la empacadora, de la presión y de la humedad: pesa unas cuantas y usa tu media con «Otro peso» para afinar.</p>
""",
        "faq": [
            ("¿Cuánto pesa una paca de paja pequeña?", "Entre 18 y 25 kg, según la empacadora y la humedad. Las de heno de alfalfa suelen pesar algo más."),
            ("¿Cuánto pesa una paca grande?", "Las prismáticas de 120 × 70 cm pesan unos 250 a 350 kg, y las de 120 × 90 cm, de 350 a 500 kg. Las redondas de 1,5 m, unos 300 a 500 kg."),
            ("¿Cuántas pacas de paja salen por hectárea?", "Con 3.000 kg/ha, unas 136 pacas pequeñas de 22 kg o unas 8 grandes de 400 kg por hectárea."),
        ],
        "relacionadas": ["heno-pacas-animales", "rendimiento-cosecha-hectarea", "carga-ganadera-pasto", "pienso-ganado-consumo"],
    },
    {
        "slug": "produccion-naranjo-kilos",
        "titulo": "Calculadora de producción de naranjos y mandarinos",
        "titulo_seo": "Cuántos kilos de naranjas o mandarinas da un árbol y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de naranjas o mandarinas por árbol y por hectárea según la edad de los árboles y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un naranjo", "produccion naranjo por arbol", "kilos de naranjas por hectarea", "produccion mandarino kilos", "rendimiento citricos hectarea", "naranjos por hectarea"],
        "intro": "Pon cuántos árboles tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 400, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad de los árboles", "tipo": "opciones", "valor": "80", "opciones": [("8", "3 a 4 años (unos 8 kg por árbol)"), ("25", "5 a 7 años (unos 25 kg)"), ("50", "8 a 12 años (unos 50 kg)"), ("80", "Adultos, más de 12 años (unos 80 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 100, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"8": None, "25": None, "50": None, "80": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">cosecha (kg) = árboles × kilos por árbol<br>hectáreas = árboles × distancia entre filas × distancia entre árboles / 10.000</code>
<p>Si no sabes lo que dan tus árboles, el cálculo usa valores orientativos para cítricos en regadío bien llevados: unos 8 kg a los 3 o 4 años, 25 kg de los 5 a los 7, 50 kg de los 8 a los 12 y unos 80 kg en árboles adultos.</p>
<h2>Ejemplo</h2>
<p>400 naranjos adultos a 6 × 4 m ocupan 0,96 ha (417 árboles por hectárea). Con 80 kg por árbol dan 32.000 kg, es decir, <strong>unos 33.300 kg por hectárea</strong>. A 0,25 €/kg la cosecha valdría 8.000 €.</p>
<h2>Cómo interpretarlo</h2>
<p>La producción real varía mucho con la variedad, el patrón, el riego, el abonado, las heladas y el año: un naranjo adulto muy vigoroso puede pasar de 150 kg, y uno viejo o mal regado quedarse en 30. Muchas mandarinas, como las clementinas, son veceras: alternan un año de mucha carga con otro de poca. Para afinar, pesa la cosecha de unos cuantos árboles representativos y usa «Mis propios kilos».</p>
""",
        "faq": [
            ("¿Cuántos kilos de naranjas da un naranjo?", "Un naranjo adulto en regadío suele dar de 50 a 120 kg al año. Los primeros años da poco: de 5 a 10 kg a los 3 o 4 años."),
            ("¿Cuántos naranjos caben en una hectárea?", "Con un marco de 6 × 4 m caben unos 417; con 5 × 3 m, unos 667. Los marcos más estrechos producen antes pero necesitan más poda."),
            ("¿Cuándo empieza a dar fruto un naranjo?", "Un árbol injertado de vivero empieza a dar algo de fruta al segundo o tercer año y llega a su producción plena hacia los 10 o 12 años."),
        ],
        "relacionadas": ["marco-plantacion", "riego-arboles-frutales", "produccion-almendro-kilos", "rendimiento-cosecha-hectarea"],
    },
    {
        "slug": "produccion-avellano-kilos",
        "titulo": "Calculadora de producción de avellanos",
        "titulo_seo": "Cuántos kilos de avellanas da un avellano y una hectárea, en cáscara y en grano",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de avellana en cáscara y en grano de tu plantación según la edad de los avellanos, el riego, el marco y el rendimiento de la variedad.",
        "palabras": ["produccion avellano por arbol", "kilos de avellana por hectarea", "cuantos kilos da un avellano", "rendimiento avellana grano", "avellanos por hectarea", "rentabilidad avellano"],
        "intro": "Pon los avellanos, su edad o lo que dan, el marco de plantación y el rendimiento en grano de tu variedad. El precio es opcional.",
        "campos": [
            {"id": "n", "etiqueta": "Número de avellanos", "valor": 500, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad y riego", "tipo": "opciones", "valor": "5", "opciones": [("1", "3 a 5 años (alrededor de 1 kg por árbol)"), ("3", "6 a 8 años (unos 3 kg)"), ("5", "Adultos en regadío (unos 5 kg)"), ("2", "Adultos en secano (unos 2 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Avellana en cáscara por árbol", "valor": 4, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"1": None, "3": None, "5": None, "2": None, "propio": "Avellana en cáscara por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre avellanos de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "rend", "etiqueta": "Rendimiento en grano de la variedad", "valor": 45, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "pr", "etiqueta": "Precio de la avellana en cáscara (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de avellanos.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
if (!(v.rend > 0 && v.rend <= 100)) return "Pon un rendimiento en grano entre 1 y 100 %.";
var c = v.n * kg, g = c * v.rend / 100;
var r = [["Avellana en cáscara (kg)", c, "int"], ["Avellana en grano (kg)", g, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Avellanos por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Cáscara por hectárea (kg/ha)", c / ha, "int"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", c * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">cáscara (kg) = avellanos × kg por árbol<br>grano (kg) = cáscara × rendimiento / 100<br>hectáreas = avellanos × distancia entre filas × distancia en la fila / 10.000</code>
<p>El <strong>rendimiento en grano</strong> es la parte del peso de la avellana en cáscara que es fruto: suele estar entre el 40 y el 48 % (la Negreta, la variedad típica de Tarragona, ronda el 45 %).</p>
<h2>Ejemplo</h2>
<p>500 avellanos adultos en regadío a 5 × 4 m ocupan una hectárea. Con 5 kg por árbol dan <strong>2.500 kg de avellana en cáscara</strong> y, con un rendimiento del 45 %, 1.125 kg de grano.</p>
<h2>Cómo interpretarlo</h2>
<p>Los valores por edad son orientativos. Un avellanar tradicional de secano suele quedarse entre 500 y 1.000 kg de cáscara por hectárea, mientras que uno en regadío bien llevado puede dar de 2.000 a 3.000 kg o más. Las heladas en la floración (en pleno invierno), la falta de polinizadores y los años de sequía bajan mucho la cosecha. Las avellanas se suelen vender en cáscara y el precio se ajusta según el rendimiento del lote.</p>
""",
        "faq": [
            ("¿Cuántos kilos de avellanas da un avellano?", "En secano, de 1 a 3 kg en cáscara por árbol adulto; en regadío, de 4 a 6 kg o más."),
            ("¿Cuántos avellanos se plantan por hectárea?", "Con el marco tradicional de 5 × 4 m, unos 500; en plantaciones intensivas, de 600 a 800."),
            ("¿Cuándo empieza a producir un avellano?", "Da sus primeras avellanas al tercer o cuarto año y llega a la producción plena hacia los 8 o 10 años."),
        ],
        "relacionadas": ["produccion-almendro-kilos", "produccion-nogal-nueces", "marco-plantacion", "riego-arboles-frutales"],
    },
    {
        "slug": "pastor-electrico-hilo-postes",
        "titulo": "Calculadora de pastor eléctrico: hilo, postes y aisladores",
        "titulo_seo": "Pastor eléctrico: metros de hilo o cinta, postes y aisladores para un cercado",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los metros de hilo, cordón o cinta, los postes, los aisladores y los rollos que necesitas para un pastor eléctrico según el perímetro y las líneas.",
        "palabras": ["pastor electrico cuanto hilo", "pastor electrico postes distancia", "cercado electrico calculo", "cinta pastor electrico metros", "aisladores pastor electrico", "cerca electrica vacas caballos ovejas"],
        "intro": "Pon el largo y el ancho del cercado (o su perímetro), cuántas líneas de hilo vas a poner y cada cuántos metros va un poste. Si es una línea recta que no cierra, pon el largo y deja el ancho a 0.",
        "campos": [
            {"id": "la", "etiqueta": "Largo del cercado", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "an", "etiqueta": "Ancho del cercado", "valor": 50, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "h", "etiqueta": "Líneas de hilo o cinta", "tipo": "opciones", "valor": "2", "opciones": [("1", "1 línea (vacas)"), ("2", "2 líneas (vacas, caballos)"), ("3", "3 líneas (caballos, cerdos)"), ("4", "4 líneas (ovejas, cabras)"), ("5", "5 líneas (ovejas, cabras, contra jabalíes)")]},
            {"id": "s", "etiqueta": "Distancia entre postes", "valor": 8, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pu", "etiqueta": "Ancho total de las puertas", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "m", "etiqueta": "Margen para atar y tensar", "valor": 5, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "r", "etiqueta": "Metros de cada rollo", "valor": 250, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
if (!(v.la > 0)) return "Pon el largo del cercado.";
var cerr = v.an > 0, per = cerr ? 2 * (v.la + v.an) : v.la;
var tramo = per - (v.pu || 0);
if (!(tramo > 0)) return "Las puertas no pueden ocupar todo el perímetro.";
if (!(v.s > 0)) return "Pon la distancia entre postes.";
var h = Number(v.h), hilo = tramo * h * (1 + (v.m || 0) / 100);
var postes = cerr ? Math.ceil(per / v.s - 1e-9) : Math.ceil(per / v.s - 1e-9) + 1;
var esq = cerr ? 4 : 2;
var r = [["Hilo, cordón o cinta (m)", hilo, "int"],
         ["Perímetro (m)", per, "int"],
         ["Postes en total (aprox.)", postes, "int"],
         ["Aisladores (aprox.)", postes * h, "int"],
         ["Postes de esquina o de tensión", esq, "int"]];
if (v.r > 0) r.push(["Rollos", Math.ceil(hilo / v.r - 1e-9), "int"]);
if (cerr) r.push(["Superficie cercada (m²)", v.la * v.an, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">perímetro = 2 × (largo + ancho)<br>hilo = (perímetro − puertas) × líneas × (1 + margen)<br>postes = perímetro / distancia entre postes · aisladores = postes × líneas</code>
<p>Si el cercado no cierra (una línea recta), el hilo se cuenta solo sobre el largo y hace falta un poste más para el final. Las puertas se descuentan del hilo, pero no de los postes: en cada lado de una puerta va un poste igualmente.</p>
<h2>Ejemplo</h2>
<p>Un cercado de 100 × 50 m tiene 300 m de perímetro. Quitando 4 m de puerta y con 2 líneas y un 5 % de margen, hacen falta <strong>unos 622 m de hilo</strong>: 3 rollos de 250 m. Con un poste cada 8 m son unos 38 postes y 76 aisladores.</p>
<h2>Cómo interpretarlo</h2>
<p>En terreno llano y con hilo bien tensado se suelen poner postes cada 8 a 15 m; con cinta ancha, en zonas de viento o en terreno irregular, cada 4 a 6 m. Las esquinas y los extremos llevan postes más fuertes, con riostra. La altura de las líneas depende del animal: para vacas, una a la altura de la nariz (unos 80–90 cm); para ovejas y cabras, varias más bajas y juntas. Elige un pastor (el aparato) con potencia suficiente para la longitud total de hilo y la vegetación que vaya a tocarlo; mira lo que indica el fabricante.</p>
""",
        "faq": [
            ("¿Cada cuántos metros se pone un poste del pastor eléctrico?", "Con hilo o cordón, cada 8 a 15 m en terreno llano. Con cinta ancha o mucho viento, cada 4 a 6 m."),
            ("¿Cuántos hilos necesito para un pastor eléctrico?", "Para vacas suele bastar con 1 o 2 líneas; para caballos, 2 o 3; para ovejas y cabras, de 3 a 5 líneas más bajas."),
            ("¿Cuánto hilo necesito para una hectárea?", "Un cuadrado de una hectárea (100 × 100 m) tiene 400 m de perímetro: con 2 líneas son unos 800 m de hilo más el margen."),
        ],
        "relacionadas": ["vallado-finca", "carga-ganadera-pasto", "corral-gallinas-espacio", "hectareas-metros"],
    },
    {
        "slug": "produccion-olivo-kilos-arbol",
        "titulo": "Calculadora de producción de olivos: kilos de aceituna por árbol y por hectárea",
        "titulo_seo": "Cuántos kilos de aceituna da un olivo y una hectárea según el marco y el riego",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de aceituna de tu olivar por árbol y por hectárea según el marco y el sistema (secano, regadío o superintensivo), y el aceite que darían.",
        "palabras": ["cuantos kilos da un olivo", "kilos aceituna por hectarea", "produccion olivo secano", "produccion olivar superintensivo", "olivos por hectarea marco", "rendimiento olivar regadio"],
        "intro": "Pon la superficie y el marco de plantación (la distancia entre filas y entre olivos). Si sabes los kilos que da cada árbol en un año normal, ponlos; si no, se usa una cifra orientativa según el sistema.",
        "campos": [
            {"id": "ha", "etiqueta": "Superficie del olivar", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "a", "etiqueta": "Distancia entre filas", "valor": 7, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "b", "etiqueta": "Distancia entre olivos de la fila", "valor": 7, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "s", "etiqueta": "Sistema", "tipo": "opciones", "valor": "18",
             "opciones": [("18", "Tradicional de secano (unos 18 kg por árbol)"), ("35", "Tradicional de regadío (unos 35 kg)"),
                          ("28", "Intensivo de regadío (unos 28 kg)"), ("7", "Superintensivo en seto (unos 7 kg)")]},
            {"id": "kg", "etiqueta": "Kilos por olivo si los sabes (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "rend", "etiqueta": "Rendimiento en aceite (opcional)", "valor": 20, "paso": "any", "min": 0, "max": 40, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.ha > 0)) return "Pon la superficie del olivar.";
if (!(v.a > 0) || !(v.b > 0)) return "Pon las dos distancias del marco de plantación.";
var porHa = 10000 / (v.a * v.b), arb = porHa * v.ha;
var kg = v.kg > 0 ? v.kg : Number(v.s);
var tot = arb * kg;
var r = [["Olivos por hectárea", porHa, "int"], ["Olivos en total", arb, "int"], ["Kilos por olivo usados", kg, "num"],
         ["Aceituna en total (kg)", tot, "int"], ["Aceituna por hectárea (kg/ha)", tot / v.ha, "int"]];
if (v.rend > 0) { r.push(["Aceite (kg)", tot * v.rend / 100, "int"]); r.push(["Aceite (litros)", tot * v.rend / 100 / 0.916, "int"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se cuentan los olivos: una hectárea son 10.000 m², y cada olivo ocupa la distancia entre filas por la distancia entre árboles. Después se multiplican por los kilos de aceituna de cada uno.</p>
<code class="formula">olivos por hectárea = 10.000 ÷ (distancia entre filas × distancia entre olivos)<br>kilos = olivos × kilos por olivo</code>
<p>Si no pones tus kilos por árbol, se usa una cifra orientativa de un año normal en plena producción: unos <strong>18 kg</strong> en un olivar tradicional de secano (80 a 150 olivos por hectárea), <strong>35 kg</strong> en tradicional de regadío, <strong>28 kg</strong> en intensivo de regadío (de 200 a 600 olivos por hectárea) y <strong>7 kg</strong> en superintensivo en seto (de 1.200 a 2.000 por hectárea). El aceite se calcula con el rendimiento graso y una densidad de 0,916 kg por litro.</p>
<h2>Ejemplo</h2>
<p>Una hectárea con marco de 7 × 7 m tiene 204 olivos. En secano, a 18 kg por árbol, da unos <strong>3.670 kg de aceituna</strong>. Con un rendimiento del 20 % son 735 kg de aceite, unos 800 litros.</p>
<h2>Cómo interpretarlo</h2>
<p>El olivo es muy vecero: alterna años de mucha y de poca cosecha, y la lluvia de primavera y otoño cambia mucho la producción del secano. Usa la media de varios años de tu finca para que el cálculo se acerque a la realidad, y ten en cuenta que los olivos jóvenes no llegan a plena producción hasta los 7–10 años en tradicional o 3–4 en superintensivo.</p>
""",
        "faq": [
            ("¿Cuántos kilos de aceituna da un olivo?", "Un olivo tradicional adulto de secano da de 10 a 30 kg en un año normal, y de regadío, de 25 a 50 kg. En superintensivo, de 5 a 10 kg por árbol."),
            ("¿Cuántos olivos caben en una hectárea?", "Con marco de 10 × 10 m, 100; con 7 × 7 m, 204; con 6 × 4 m, 416; y en superintensivo, con 4 × 1,5 m, 1.666."),
            ("¿Cuántos kilos de aceituna da una hectárea de olivar?", "En secano tradicional, de 2.000 a 4.000 kg en un año normal; en intensivo o superintensivo de regadío, de 8.000 a 12.000 kg."),
        ],
        "relacionadas": ["rendimiento-aceite-aceituna", "marco-plantacion", "poda-olivo-produccion-alternancia", "poda-lena-olivo-kilos"],
    },
    {
        "slug": "produccion-cerezo-kilos",
        "titulo": "Calculadora de producción de cerezos: kilos por árbol y por hectárea",
        "titulo_seo": "Cuántos kilos de cerezas da un cerezo según su edad y la plantación",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de cerezas que dan tus cerezos según la edad, si son de patrón vigoroso o enanizante, por árbol y por hectárea, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un cerezo", "produccion cerezo por arbol", "kilos cerezas por hectarea", "cerezo cuando empieza a producir", "rendimiento cerezo intensivo", "produccion cereza edad"],
        "intro": "Pon cuántos cerezos tienes, su edad y el tipo de plantación. Si sabes lo que da un árbol adulto en tu finca, ponlo para afinar. La superficie y el precio son opcionales.",
        "campos": [
            {"id": "n", "etiqueta": "Número de cerezos", "valor": 300, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad de los árboles", "valor": 6, "paso": 1, "min": 0, "unidad": "años"},
            {"id": "s", "etiqueta": "Tipo de plantación", "tipo": "opciones", "valor": "trad",
             "opciones": [("trad", "Tradicional, patrón vigoroso (unos 35 kg por árbol adulto)"), ("int", "Intensiva, patrón enanizante tipo Gisela (unos 12 kg)")]},
            {"id": "kg", "etiqueta": "Kilos de un árbol adulto en tu finca (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ha", "etiqueta": "Superficie (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pr", "etiqueta": "Precio de venta (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de cerezos.";
if (!(v.e >= 0)) return "Pon la edad de los árboles.";
var e = Math.floor(v.e), f;
if (v.s === "trad") { f = [0, 0, 0, 0.1, 0.25, 0.45, 0.65, 0.85][e]; if (e >= 8) f = 1; }
else { f = [0, 0, 0.1, 0.35, 0.7][e]; if (e >= 5) f = 1; }
var adulto = v.kg > 0 ? v.kg : (v.s === "trad" ? 35 : 12);
var porArbol = adulto * f, tot = porArbol * v.n;
var r = [["Kilos por cerezo este año", porArbol, "num"], ["Cerezas en total (kg)", tot, "int"], ["Porcentaje de plena producción", f * 100, "pct"]];
if (v.ha > 0) { r.push(["Kilos por hectárea", tot / v.ha, "int"]); r.push(["Cerezos por hectárea", v.n / v.ha, "int"]); }
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
if (f === 0) r.push(["Aviso", "A esta edad el cerezo todavía no da una cosecha que merezca la pena", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de lo que da un cerezo en plena producción y se multiplica por un porcentaje según su edad, porque el cerezo tarda unos años en entrar en producción:</p>
<ul>
<li><strong>Tradicional, patrón vigoroso</strong> (de 250 a 400 árboles por hectárea): empieza a dar fruta a los 3–4 años y llega a plena producción hacia el octavo. Se cuentan unos 35 kg por árbol adulto.</li>
<li><strong>Intensiva, patrón enanizante</strong> como Gisela 5 o 6 (de 800 a 1.500 árboles por hectárea): produce antes, desde el segundo o tercer año, y está a pleno rendimiento hacia el quinto. Se cuentan unos 12 kg por árbol.</li>
</ul>
<code class="formula">kilos = árboles × kilos de un árbol adulto × % de plena producción según la edad</code>
<p>Son cifras orientativas de un año normal. Si pones los kilos de un árbol adulto de tu finca, se usan en lugar de la referencia.</p>
<h2>Ejemplo</h2>
<p>300 cerezos tradicionales de 6 años están al 65 % de su producción: 35 × 0,65 = 22,75 kg por árbol, unos <strong>6.825 kg de cereza</strong>. A 3 €/kg serían 20.475 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El cerezo es muy sensible a las heladas en la floración, a la lluvia antes de la cosecha (que raja la fruta) y a la polinización: muchas variedades necesitan otra variedad compatible cerca. Un año malo puede dar la mitad de lo calculado.</p>
""",
        "faq": [
            ("¿Cuántos kilos de cerezas da un cerezo?", "Un cerezo adulto de patrón vigoroso da de 25 a 50 kg en un año normal. Uno de patrón enanizante, de 8 a 15 kg, pero se plantan muchos más por hectárea."),
            ("¿Cuántos años tarda un cerezo en dar fruto?", "De 3 a 4 años en patrón vigoroso y de 2 a 3 en patrones enanizantes. La plena producción llega a los 7–8 años y a los 4–5, respectivamente."),
            ("¿Cuántos kilos de cereza da una hectárea?", "Entre 8.000 y 15.000 kg en plantaciones adultas bien llevadas, y algo más en las intensivas con cubierta antilluvia."),
        ],
        "relacionadas": ["produccion-almendro-kilos", "produccion-naranjo-kilos", "marco-plantacion", "rendimiento-cosecha-hectarea"],
    },
    {
        "slug": "agua-bebedero-gallinas-dias",
        "titulo": "Calculadora de cuántos días dura el bebedero y el comedero de las gallinas",
        "titulo_seo": "Cuántos días dura un bebedero o un comedero de gallinas según su capacidad",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos días dura el agua del bebedero y el pienso del comedero de tus gallinas según cuántas tienes, la capacidad y si hace calor.",
        "palabras": ["cuanta agua bebe una gallina", "bebedero gallinas cuantos dias", "cuanto pienso come una gallina al dia", "comedero gallinas capacidad", "consumo agua gallinas verano", "pienso gallinas ponedoras al mes"],
        "intro": "Pon cuántas gallinas tienes, la capacidad del bebedero y del comedero y el tiempo que hace.",
        "campos": [
            {"id": "n", "etiqueta": "Número de gallinas", "valor": 6, "paso": 1, "min": 0},
            {"id": "beb", "etiqueta": "Capacidad del bebedero", "valor": 10, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "com", "etiqueta": "Capacidad del comedero", "valor": 5, "paso": "any", "min": 0, "unidad": "kg de pienso"},
            {"id": "t", "etiqueta": "Tiempo", "tipo": "opciones", "valor": "0.25",
             "opciones": [("0.2", "Fresco (menos de 15 °C)"), ("0.25", "Templado (15 a 25 °C)"), ("0.35", "Calor (25 a 30 °C)"), ("0.5", "Mucho calor (más de 30 °C)")]},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas gallinas tienes.";
var agua = v.n * Number(v.t), pienso = v.n * 0.12;
var r = [["Agua al día (litros)", agua, "num"], ["Pienso al día (kg)", pienso, "num"]];
if (v.beb > 0) r.push(["Días que dura el bebedero", v.beb / agua, "num"]);
if (v.com > 0) r.push(["Días que dura el comedero", v.com / pienso, "num"]);
r.push(["Pienso al mes (kg)", pienso * 30, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una gallina ponedora adulta come unos <strong>120 g de pienso al día</strong> y bebe más o menos el doble en agua: unos <strong>250 ml al día</strong> con temperaturas templadas. Con frío bebe algo menos, y con calor mucho más, porque se refresca jadeando: por encima de 30 °C puede beber el doble.</p>
<code class="formula">días del bebedero = litros ÷ (gallinas × litros por gallina al día)<br>días del comedero = kg ÷ (gallinas × 0,12 kg)</code>
<h2>Ejemplo</h2>
<p>6 gallinas con tiempo templado beben 6 × 0,25 = 1,5 litros al día: un bebedero de 10 litros dura <strong>unos 6,7 días</strong>. Comen 0,72 kg de pienso al día, así que un comedero de 5 kg dura unos 7 días, y en un mes gastan unos 22 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Aunque el bebedero dure una semana, conviene cambiar el agua cada 2 o 3 días (a diario en verano) y limpiarlo, para que no críe algas ni bacterias. Si picotean restos de la huerta o pastan, comerán menos pienso; si el comedero está al alcance de pájaros o ratones, se vaciará antes.</p>
""",
        "faq": [
            ("¿Cuánta agua bebe una gallina al día?", "Unos 250 ml con temperaturas suaves. En verano, con más de 30 °C, puede llegar a medio litro."),
            ("¿Cuánto pienso come una gallina al día?", "Una ponedora adulta come de 110 a 130 g de pienso al día: unos 3,5 kg al mes."),
            ("¿Qué tamaño de bebedero necesito?", "Para 6 gallinas, uno de 5 a 10 litros da para 3 a 6 días. Con calor, calcula el doble de agua o pon un segundo bebedero a la sombra."),
        ],
        "relacionadas": ["gallinas-huevos", "corral-gallinas-espacio", "consumo-agua-animales-granja", "pienso-ganado-consumo"],
    },
    {
        "slug": "produccion-melocotonero-kilos",
        "titulo": "Calculadora de producción de melocotoneros y nectarinos",
        "titulo_seo": "Cuántos kilos de melocotones da un melocotonero según su edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de melocotones o nectarinas que dan tus árboles según la edad y el tipo de plantación, por árbol y por hectárea, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un melocotonero", "produccion melocotonero por arbol", "kilos melocoton por hectarea", "produccion nectarina hectarea", "melocotonero cuando da fruto", "rendimiento melocotonero"],
        "intro": "Pon cuántos melocotoneros o nectarinos tienes, su edad y el tipo de plantación. Si sabes lo que da un árbol adulto en tu finca, ponlo para afinar. La superficie y el precio son opcionales.",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 500, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad de los árboles", "valor": 4, "paso": 1, "min": 0, "unidad": "años"},
            {"id": "s", "etiqueta": "Tipo de plantación", "tipo": "opciones", "valor": "vaso",
             "opciones": [("vaso", "Tradicional en vaso, de 400 a 600 árboles/ha (unos 50 kg por árbol adulto)"), ("int", "Intensiva en eje o seto, de 1.000 a 1.500 árboles/ha (unos 30 kg)")]},
            {"id": "kg", "etiqueta": "Kilos de un árbol adulto en tu finca (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ha", "etiqueta": "Superficie (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pr", "etiqueta": "Precio de venta (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
if (!(v.e >= 0)) return "Pon la edad de los árboles.";
var e = Math.floor(v.e), f;
if (v.s === "vaso") { f = [0, 0, 0.2, 0.5, 0.8][e]; if (e >= 5) f = 1; }
else { f = [0, 0.1, 0.4, 0.8][e]; if (e >= 4) f = 1; }
var adulto = v.kg > 0 ? v.kg : (v.s === "vaso" ? 50 : 30);
var porArbol = adulto * f, tot = porArbol * v.n;
var r = [["Kilos por árbol este año", porArbol, "num"], ["Fruta en total (kg)", tot, "int"], ["Porcentaje de plena producción", f * 100, "pct"]];
if (v.ha > 0) { r.push(["Kilos por hectárea", tot / v.ha, "int"]); r.push(["Árboles por hectárea", v.n / v.ha, "int"]); }
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
if (f === 0) r.push(["Aviso", "A esta edad el árbol todavía no da una cosecha que merezca la pena", "texto"]);
if (e > 18) r.push(["Aviso", "Pasados los 15–20 años el melocotonero produce cada vez menos y se suele arrancar", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de lo que da un árbol en plena producción y se multiplica por un porcentaje según su edad. El melocotonero es un frutal precoz: empieza a dar fruta al segundo o tercer año.</p>
<ul>
<li><strong>Tradicional en vaso</strong> (de 400 a 600 árboles por hectárea): un 20 % de la cosecha adulta el segundo año, el 50 % el tercero, el 80 % el cuarto y plena producción desde el quinto, con unos 50 kg por árbol.</li>
<li><strong>Intensiva en eje o seto</strong> (de 1.000 a 1.500 árboles por hectárea): produce antes y llega a plena producción hacia el cuarto año, con unos 30 kg por árbol.</li>
</ul>
<code class="formula">kilos = árboles × kilos de un árbol adulto × % de plena producción según la edad</code>
<p>Sirve igual para nectarinas, paraguayos y platerinas. Son cifras orientativas de un año normal, con aclareo de frutos y riego; en secano la producción es bastante menor. Si pones los kilos de un árbol adulto de tu finca, se usan en lugar de la referencia.</p>
<h2>Ejemplo</h2>
<p>500 melocotoneros en vaso de 4 años en una hectárea están al 80 %: 50 × 0,8 = 40 kg por árbol, <strong>20.000 kg</strong> en total. A 0,60 €/kg serían 12.000 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Las heladas en la floración, el granizo y la falta de aclareo cambian mucho la cosecha: sin aclarar salen muchos frutos pequeños que valen menos. Una plantación adulta bien llevada da entre 25.000 y 40.000 kg por hectárea.</p>
""",
        "faq": [
            ("¿Cuántos kilos de melocotones da un árbol?", "Un melocotonero adulto en vaso da de 40 a 60 kg en un año normal con riego. En plantaciones intensivas, de 20 a 40 kg por árbol."),
            ("¿Cuántos años tarda un melocotonero en dar fruto?", "Empieza a dar algo al segundo o tercer año y llega a plena producción hacia el cuarto o quinto."),
            ("¿Cuántos kilos de melocotón da una hectárea?", "Entre 25.000 y 40.000 kg en una plantación adulta de regadío bien llevada."),
        ],
        "relacionadas": ["produccion-cerezo-kilos", "produccion-almendro-kilos", "marco-plantacion", "rendimiento-cosecha-hectarea"],
    },
    {
        "slug": "produccion-manzano-kilos",
        "titulo": "Calculadora de producción de manzanos: kilos por árbol y por hectárea",
        "titulo_seo": "Cuántos kilos de manzanas da un manzano según el patrón y la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de manzanas que dan tus manzanos según la edad y el patrón (vigoroso, semivigoroso o enanizante), por árbol y por hectárea, y su valor.",
        "palabras": ["cuantos kilos da un manzano", "produccion manzano por arbol", "kilos manzanas por hectarea", "manzano m9 produccion", "manzano cuando da fruto", "rendimiento manzano patron"],
        "intro": "Pon cuántos manzanos tienes, su edad y el patrón sobre el que están injertados. Si sabes lo que da un árbol adulto en tu finca, ponlo para afinar. La superficie y el precio son opcionales.",
        "campos": [
            {"id": "n", "etiqueta": "Número de manzanos", "valor": 1000, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad de los árboles", "valor": 5, "paso": 1, "min": 0, "unidad": "años"},
            {"id": "s", "etiqueta": "Patrón", "tipo": "opciones", "valor": "semi",
             "opciones": [("vig", "Vigoroso o franco, de 250 a 400 árboles/ha (unos 100 kg por árbol adulto)"),
                          ("semi", "Semivigoroso tipo MM106, de 800 a 1.200 árboles/ha (unos 45 kg)"),
                          ("ena", "Enanizante tipo M9, de 2.500 a 3.500 árboles/ha (unos 20 kg)")]},
            {"id": "kg", "etiqueta": "Kilos de un árbol adulto en tu finca (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ha", "etiqueta": "Superficie (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pr", "etiqueta": "Precio de venta (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de manzanos.";
if (!(v.e >= 0)) return "Pon la edad de los árboles.";
var e = Math.floor(v.e), t = {vig: [0, 0, 0, 0, 0.1, 0.25, 0.4, 0.55, 0.7, 0.85], semi: [0, 0, 0.1, 0.3, 0.5, 0.75], ena: [0, 0.1, 0.4, 0.7]}[v.s];
var f = e < t.length ? t[e] : 1, adulto = v.kg > 0 ? v.kg : {vig: 100, semi: 45, ena: 20}[v.s];
var porArbol = adulto * f, tot = porArbol * v.n;
var r = [["Kilos por manzano este año", porArbol, "num"], ["Manzanas en total (kg)", tot, "int"], ["Porcentaje de plena producción", f * 100, "pct"]];
if (v.ha > 0) { r.push(["Kilos por hectárea", tot / v.ha, "int"]); r.push(["Manzanos por hectárea", v.n / v.ha, "int"]); }
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
if (f === 0) r.push(["Aviso", "A esta edad el manzano todavía no da una cosecha que merezca la pena", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo que da un manzano depende sobre todo del <strong>patrón</strong>, la raíz sobre la que se injerta, que decide el tamaño del árbol y lo pronto que entra en producción:</p>
<ul>
<li><strong>Vigoroso o franco</strong>: árboles grandes de unos 100 kg en plena producción, que empiezan a dar fruta hacia el cuarto o quinto año y llegan al máximo hacia el décimo.</li>
<li><strong>Semivigoroso (MM106)</strong>: unos 45 kg por árbol, empieza al segundo o tercer año y está a pleno rendimiento hacia el sexto.</li>
<li><strong>Enanizante (M9)</strong>: árboles pequeños en espaldera de unos 20 kg, pero muy precoces (plena producción al cuarto año) y con muchos más árboles por hectárea.</li>
</ul>
<code class="formula">kilos = árboles × kilos de un árbol adulto × % de plena producción según la edad</code>
<p>Son cifras orientativas de un año normal en regadío o zona húmeda. Si pones los kilos de un árbol adulto de tu finca, se usan en lugar de la referencia.</p>
<h2>Ejemplo</h2>
<p>1.000 manzanos sobre MM106 de 5 años en una hectárea están al 75 %: 45 × 0,75 = 33,75 kg por árbol, <strong>33.750 kg</strong> de manzana. A 0,40 €/kg serían 13.500 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El manzano tiende a la vecería: tras un año de mucha carga, el siguiente da menos. Se corrige con aclareo de frutos y poda. Las plantaciones modernas en M9 bien llevadas pasan de 50.000 kg por hectárea; las tradicionales en patrón franco suelen quedarse en 20.000–35.000.</p>
""",
        "faq": [
            ("¿Cuántos kilos de manzanas da un manzano?", "Un manzano grande en patrón franco da de 80 a 150 kg; uno en MM106, de 30 a 60 kg, y uno en M9, de 15 a 25 kg."),
            ("¿Cuántos años tarda un manzano en dar fruto?", "En patrón enanizante M9, uno o dos años; en MM106, dos o tres, y en patrón franco, de cuatro a seis."),
            ("¿Cuántos kilos de manzana da una hectárea?", "De 20.000 a 35.000 kg en plantaciones tradicionales y de 50.000 a 70.000 kg en plantaciones intensivas en M9."),
        ],
        "relacionadas": ["produccion-melocotonero-kilos", "produccion-cerezo-kilos", "marco-plantacion", "rendimiento-cosecha-hectarea"],
    },
    {
        "slug": "alimentacion-colmenas-jarabe",
        "titulo": "Calculadora de jarabe para alimentar colmenas",
        "titulo_seo": "Cuánto azúcar y agua para el jarabe de las colmenas en otoño o primavera",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el azúcar y el agua para preparar jarabe 2:1 de otoño o 1:1 de primavera para alimentar tus colmenas, según cuántas tengas y cuánto les das.",
        "palabras": ["jarabe para abejas proporcion", "alimentar colmenas azucar", "jarabe 2:1 abejas", "jarabe 1:1 colmenas primavera", "cuanto azucar por colmena", "alimentacion artificial abejas otoño"],
        "intro": "Pon cuántas colmenas tienes, el tipo de jarabe y cuántos litros de jarabe le vas a dar a cada una en total.",
        "campos": [
            {"id": "n", "etiqueta": "Número de colmenas", "valor": 10, "paso": 1, "min": 1},
            {"id": "tipo", "etiqueta": "Tipo de jarabe", "tipo": "opciones", "valor": "2",
             "opciones": [("2", "Otoño, para reservas: 2:1 (2 kg de azúcar por litro de agua)"), ("1.5", "Intermedio 3:2 (1,5 kg por litro)"), ("1", "Primavera, estimulante: 1:1 (1 kg por litro)")]},
            {"id": "l", "etiqueta": "Jarabe por colmena", "valor": 6, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "pr", "etiqueta": "Precio del azúcar (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon cuántas colmenas tienes.";
if (!(v.l > 0)) return "Pon cuántos litros de jarabe das a cada colmena.";
var r = Number(v.tipo), litrosAgua1 = 1 + 0.63 * r, jarabe = v.n * v.l;
var agua = jarabe / litrosAgua1, azucar = agua * r;
var res = [["Azúcar (kg)", azucar, "num"], ["Agua (litros)", agua, "num"], ["Jarabe total (litros)", jarabe, "num"],
           ["Azúcar por colmena (kg)", azucar / v.n, "num"], ["Peso del jarabe por colmena (kg)", (azucar + agua) / v.n, "num"]];
if (v.pr > 0) res.push(["Coste del azúcar", azucar * v.pr, "eur"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El jarabe se prepara disolviendo azúcar blanco en agua caliente (sin que llegue a hervir). La proporción se da en peso de azúcar por volumen de agua:</p>
<ul>
<li><strong>2:1 en otoño</strong>: muy concentrado, para que las abejas lo almacenen como reserva para el invierno sin tener que evaporar mucha agua.</li>
<li><strong>1:1 en primavera</strong>: más parecido al néctar, estimula a la reina a poner y a la colonia a crecer.</li>
</ul>
<p>Al disolverse, cada kilo de azúcar añade unos 0,63 litros de volumen, así que 1 litro de agua con 2 kg de azúcar da unos 2,26 litros de jarabe, y con 1 kg, unos 1,63 litros.</p>
<code class="formula">litros de jarabe por litro de agua = 1 + 0,63 × kg de azúcar por litro<br>agua = jarabe ÷ ese valor · azúcar = agua × proporción</code>
<h2>Ejemplo</h2>
<p>10 colmenas a 6 litros de jarabe 2:1 cada una son 60 litros: hacen falta 60 ÷ 2,26 = <strong>26,5 litros de agua y 53,1 kg de azúcar</strong>, unos 5,3 kg de azúcar por colmena.</p>
<h2>Cómo interpretarlo</h2>
<p>Para pasar el invierno, una colmena necesita según la zona de 12 a 20 kg de miel de reserva; pesa o revisa los cuadros antes de decidir cuánto darle. Alimenta al atardecer y dentro de la colmena para no provocar pillaje, y no uses miel de otras colmenas ni azúcar moreno, que puede sentar mal a las abejas.</p>
""",
        "faq": [
            ("¿Cómo se hace el jarabe 2:1 para abejas?", "Se calienta 1 litro de agua y se disuelven 2 kg de azúcar blanco removiendo, sin que hierva. Salen unos 2,26 litros de jarabe."),
            ("¿Cuándo se da jarabe 1:1 y cuándo 2:1?", "El 1:1 se da a finales del invierno y en primavera para estimular la cría. El 2:1, a finales del verano y en otoño, para que acumulen reservas."),
            ("¿Cuánto azúcar necesita una colmena para el invierno?", "Depende de la miel que ya tenga: si le faltan reservas, se le suelen dar de 5 a 10 kg de azúcar en jarabe 2:1, repartidos en varias tomas antes del frío."),
        ],
        "relacionadas": ["colmena-miel", "azucar-almibar", "calendario-siembra-cosecha", "gallinas-huevos"],
    },
    {
        "slug": "produccion-peral-kilos",
        "titulo": "Calculadora de producción de perales: kilos por árbol y por hectárea",
        "titulo_seo": "Cuántos kilos de peras da un peral según el patrón y la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de peras que dan tus perales según la edad y el patrón (franco, membrillero o plantación intensiva), por árbol y por hectárea, y su valor.",
        "palabras": ["cuantos kilos da un peral", "produccion peral por arbol", "kilos de peras por hectarea", "peral membrillero produccion", "peral cuando da fruto", "rendimiento peral hectarea"],
        "intro": "Pon cuántos perales tienes, su edad y el patrón sobre el que están injertados. Si sabes lo que da un árbol adulto en tu finca, ponlo para afinar. La superficie y el precio son opcionales.",
        "campos": [
            {"id": "n", "etiqueta": "Número de perales", "valor": 1000, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad de los árboles", "valor": 5, "paso": 1, "min": 0, "unidad": "años"},
            {"id": "s", "etiqueta": "Patrón", "tipo": "opciones", "valor": "semi",
             "opciones": [("vig", "Franco o vigoroso, de 300 a 450 árboles/ha (unos 90 kg por árbol adulto)"),
                          ("semi", "Membrillero, de 1.000 a 1.500 árboles/ha (unos 30 kg)"),
                          ("ena", "Membrillero en plantación intensiva, de 2.500 a 3.500 árboles/ha (unos 15 kg)")]},
            {"id": "kg", "etiqueta": "Kilos de un árbol adulto en tu finca (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ha", "etiqueta": "Superficie (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pr", "etiqueta": "Precio de venta (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de perales.";
if (!(v.e >= 0)) return "Pon la edad de los árboles.";
var e = Math.floor(v.e), t = {vig: [0, 0, 0, 0, 0, 0.1, 0.25, 0.4, 0.55, 0.7, 0.85], semi: [0, 0, 0, 0.1, 0.3, 0.5, 0.75], ena: [0, 0, 0.1, 0.35, 0.65, 0.85]}[v.s];
var f = e < t.length ? t[e] : 1, adulto = v.kg > 0 ? v.kg : {vig: 90, semi: 30, ena: 15}[v.s];
var porArbol = adulto * f, tot = porArbol * v.n;
var r = [["Kilos por peral este año", porArbol, "num"], ["Peras en total (kg)", tot, "int"], ["Porcentaje de plena producción", f * 100, "pct"]];
if (v.ha > 0) { r.push(["Kilos por hectárea", tot / v.ha, "int"]); r.push(["Perales por hectárea", v.n / v.ha, "int"]); }
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
if (f === 0) r.push(["Aviso", "A esta edad el peral todavía no da una cosecha que merezca la pena", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El peral tarda más que el manzano en dar fruta, y lo que da depende sobre todo del <strong>patrón</strong>, la raíz sobre la que se injerta:</p>
<ul>
<li><strong>Franco o vigoroso</strong>: árboles grandes de unos 90 kg en plena producción, que empiezan a dar peras hacia el quinto o sexto año y llegan al máximo hacia los once.</li>
<li><strong>Membrillero</strong>: árboles medianos de unos 30 kg, que empiezan al tercer año y están a pleno rendimiento hacia el séptimo.</li>
<li><strong>Membrillero en plantación intensiva</strong> (eje o espaldera): árboles pequeños de unos 15 kg, muy precoces y con muchos árboles por hectárea.</li>
</ul>
<code class="formula">kilos = árboles × kilos de un árbol adulto × % de plena producción según la edad</code>
<p>Son cifras orientativas de un año normal en regadío. Si pones los kilos de un árbol adulto de tu finca, se usan en lugar de la referencia.</p>
<h2>Ejemplo</h2>
<p>1.000 perales sobre membrillero de 5 años en una hectárea están al 50 %: 30 × 0,5 = 15 kg por árbol, <strong>15.000 kg</strong> de peras. Cuando sean adultos darán unos 30.000 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Las variedades se comportan distinto: la Conferencia es muy productiva y regular, y la Blanquilla o la Ercolini suelen dar algo menos. El peral necesita polinizadores cerca (otra variedad que florezca a la vez) y sufre con las heladas en flor, que pueden dejar un año casi sin cosecha. Las plantaciones intensivas bien llevadas pasan de 40.000 kg por hectárea.</p>
""",
        "faq": [
            ("¿Cuántos kilos de peras da un peral?", "Un peral grande en patrón franco da de 60 a 120 kg; uno sobre membrillero, de 20 a 40 kg, y uno en plantación intensiva, de 10 a 20 kg."),
            ("¿Cuántos años tarda un peral en dar fruto?", "Sobre membrillero, unos tres años; en patrón franco, de cinco a siete."),
            ("¿Cuántos kilos de peras da una hectárea?", "De 20.000 a 30.000 kg en plantaciones tradicionales y de 35.000 a 50.000 kg en plantaciones intensivas."),
        ],
        "relacionadas": ["produccion-manzano-kilos", "produccion-melocotonero-kilos", "marco-plantacion", "rendimiento-cosecha-hectarea"],
    },
    {
        "slug": "produccion-higuera-higos-kilos",
        "titulo": "Calculadora de producción de higueras: kilos de higos y brevas",
        "titulo_seo": "Cuántos kilos de higos o brevas da una higuera según la edad y el riego",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de higos y brevas que dan tus higueras según la edad y si son de secano o de regadío, por árbol y por hectárea, y su valor.",
        "palabras": ["cuantos kilos da una higuera", "produccion higuera por arbol", "kilos de higos por hectarea", "higuera cuando da fruto", "brevas por higuera", "higuera secano produccion"],
        "intro": "Pon cuántas higueras tienes, su edad y si las riegas. Si sabes lo que da una higuera adulta en tu finca, ponlo para afinar. La superficie y el precio son opcionales.",
        "campos": [
            {"id": "n", "etiqueta": "Número de higueras", "valor": 100, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad de los árboles", "valor": 6, "paso": 1, "min": 0, "unidad": "años"},
            {"id": "s", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "reg",
             "opciones": [("sec", "Secano, de 150 a 280 árboles/ha (unos 25 kg por árbol adulto)"), ("reg", "Regadío, de 400 a 600 árboles/ha (unos 45 kg)")]},
            {"id": "kg", "etiqueta": "Kilos de una higuera adulta en tu finca (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ha", "etiqueta": "Superficie (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "pr", "etiqueta": "Precio de venta (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de higueras.";
if (!(v.e >= 0)) return "Pon la edad de los árboles.";
var e = Math.floor(v.e), t = [0, 0, 0.05, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9];
var f = e < t.length ? t[e] : 1, adulto = v.kg > 0 ? v.kg : {sec: 25, reg: 45}[v.s];
var porArbol = adulto * f, tot = porArbol * v.n;
var r = [["Kilos por higuera este año", porArbol, "num"], ["Higos y brevas en total (kg)", tot, "int"], ["Porcentaje de plena producción", f * 100, "pct"],
         ["Higos secos que darían (kg, aprox.)", tot / 3.5, "int"]];
if (v.ha > 0) { r.push(["Kilos por hectárea", tot / v.ha, "int"]); r.push(["Higueras por hectárea", v.n / v.ha, "int"]); }
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
if (f === 0) r.push(["Aviso", "A esta edad la higuera todavía no da una cosecha que merezca la pena", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La higuera empieza a dar algo de fruta hacia el segundo o el tercer año y llega a plena producción hacia el noveno. Lo que da depende sobre todo del agua:</p>
<ul>
<li><strong>Secano</strong>: higueras grandes y separadas que dan unos 25 kg en un año normal.</li>
<li><strong>Regadío</strong>: con riego por goteo y más árboles por hectárea, unos 45 kg por higuera adulta.</li>
</ul>
<code class="formula">kilos = higueras × kilos de un árbol adulto × % de plena producción según la edad</code>
<p>Los kilos incluyen las brevas, que en las variedades bíferas salen a principios de verano en la madera del año anterior, y los higos, que maduran a finales de verano. Para higos secos se cuentan unos 3,5 kg de higo fresco por cada kilo seco.</p>
<h2>Ejemplo</h2>
<p>100 higueras de regadío de 6 años están al 60 %: 45 × 0,6 = 27 kg por árbol, <strong>2.700 kg</strong> de higos y brevas, o unos 770 kg si se secan.</p>
<h2>Cómo interpretarlo</h2>
<p>Son cifras orientativas: la higuera es muy rústica pero da mucho más con algo de riego en verano, y una higuera vieja y grande de un huerto puede pasar de 100 kg. Las lluvias en plena maduración rajan los higos y estropean parte de la cosecha. Si podas fuerte en invierno, perderás buena parte de las brevas de ese año.</p>
""",
        "faq": [
            ("¿Cuántos kilos da una higuera?", "Una higuera adulta da de 20 a 30 kg en secano y de 40 a 60 kg con riego. Una higuera vieja y grande puede pasar de 100 kg."),
            ("¿Cuántos años tarda una higuera en dar higos?", "Da los primeros higos al segundo o tercer año y llega a plena producción hacia los 8 o 10 años."),
            ("¿Qué diferencia hay entre brevas e higos?", "Las brevas son la primera cosecha, a principios de verano, y solo las dan las higueras bíferas. Los higos son la segunda, de agosto a octubre."),
        ],
        "relacionadas": ["produccion-almendro-kilos", "produccion-olivo-kilos-arbol", "riego-arboles-frutales", "marco-plantacion"],
    },
    {
        "slug": "produccion-limonero-kilos",
        "titulo": "Calculadora de producción de limoneros",
        "titulo_seo": "Cuántos kilos de limones da un limonero y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de limones por árbol y por hectárea según la edad de los limoneros y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un limonero", "produccion limonero por arbol", "kilos de limones por hectarea", "limoneros por hectarea", "rendimiento limonero", "limonero cuando da fruto"],
        "intro": "Pon cuántos limoneros tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 300, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad de los árboles", "tipo": "opciones", "valor": "110", "opciones": [("10", "3 a 4 años (unos 10 kg por árbol)"), ("35", "5 a 7 años (unos 35 kg)"), ("70", "8 a 12 años (unos 70 kg)"), ("110", "Adultos, más de 12 años (unos 110 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 100, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"10": None, "35": None, "70": None, "110": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 7, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de árboles por los kilos que da cada uno, que dependen sobre todo de la edad. Como referencia para limoneros en regadío y bien cuidados (variedades Fino o Verna):</p>
<ul>
<li>De 3 a 4 años: unos 10 kg por árbol.</li>
<li>De 5 a 7 años: unos 35 kg.</li>
<li>De 8 a 12 años: unos 70 kg.</li>
<li>Adultos de más de 12 años: unos 110 kg.</li>
</ul>
<code class="formula">cosecha = árboles × kg por árbol<br>superficie (ha) = árboles × distancia entre filas × distancia entre árboles ÷ 10.000</code>
<h2>Ejemplo</h2>
<p>300 limoneros adultos a 7 × 5 m: 300 × 110 = <strong>33.000 kg</strong> de limones en 1,05 hectáreas, unos 31.400 kg por hectárea con 286 árboles por hectárea.</p>
<h2>Cómo interpretarlo</h2>
<p>El limonero es el cítrico que más produce por árbol, porque florece varias veces al año: el Fino se recoge en otoño e invierno y el Verna en primavera y verano. Las heladas, la falta de agua en verano y el exceso de carga de un año (que hace que el siguiente dé menos) cambian mucho la cosecha. Si sabes lo que dan tus árboles, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos da un limonero?", "Un limonero adulto en regadío da de 80 a 150 kg al año. Uno joven, de 3 o 4 años, unos 10 kg."),
            ("¿Cuántos limoneros caben en una hectárea?", "Con el marco tradicional de 7 × 5 m, unos 285. Con plantaciones más densas, de 6 × 4 m, unos 415."),
            ("¿Cuántos kilos de limones da una hectárea?", "Una plantación adulta bien llevada da de 30.000 a 45.000 kg por hectárea."),
        ],
        "relacionadas": ["produccion-naranjo-kilos", "marco-plantacion", "riego-arboles-frutales", "helada-proteccion-cultivos"],
    },
    {
        "slug": "produccion-aguacate-kilos",
        "titulo": "Calculadora de producción de aguacates",
        "titulo_seo": "Cuántos kilos de aguacates da un árbol y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de aguacates por árbol y por hectárea según la edad de los árboles y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un aguacate", "produccion aguacate por arbol", "kilos de aguacate por hectarea", "aguacates por hectarea", "rendimiento aguacate hass", "aguacate cuando da fruto"],
        "intro": "Pon cuántos árboles tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 200, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad de los árboles", "tipo": "opciones", "valor": "45", "opciones": [("5", "3 a 4 años (unos 5 kg por árbol)"), ("20", "5 a 7 años (unos 20 kg)"), ("35", "8 a 10 años (unos 35 kg)"), ("45", "Adultos, más de 10 años (unos 45 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 50, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"5": None, "20": None, "35": None, "45": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"],
         ["Aguacates aproximados (de unos 220 g)", tot / 0.22, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de árboles por los kilos que da cada uno, que dependen sobre todo de la edad. Como referencia para aguacates Hass injertados, en regadío y bien cuidados:</p>
<ul>
<li>De 3 a 4 años: unos 5 kg por árbol, las primeras cosechas.</li>
<li>De 5 a 7 años: unos 20 kg.</li>
<li>De 8 a 10 años: unos 35 kg.</li>
<li>Adultos de más de 10 años: unos 45 kg.</li>
</ul>
<code class="formula">cosecha = árboles × kg por árbol<br>superficie (ha) = árboles × distancia entre filas × distancia entre árboles ÷ 10.000</code>
<p>El número de aguacates se calcula con un peso medio de 220 g por pieza, que es lo normal en Hass.</p>
<h2>Ejemplo</h2>
<p>200 aguacates adultos a 6 × 6 m: 200 × 45 = <strong>9.000 kg</strong> en 0,72 hectáreas, unos 12.500 kg por hectárea con 278 árboles por hectárea, unos 41.000 aguacates.</p>
<h2>Cómo interpretarlo</h2>
<p>El aguacate es muy vecero: tras un año de mucha carga suele venir uno flojo, así que conviene pensar en la media de varios años. En España la media de las plantaciones está por debajo de lo que dan las mejor llevadas, que pasan de 15.000 kg por hectárea. Necesita mucha agua, no aguanta las heladas ni los suelos encharcados, y un aguacate de semilla sin injertar puede tardar más de 8 años en dar fruta.</p>
""",
        "faq": [
            ("¿Cuántos kilos da un árbol de aguacate?", "Un aguacate Hass adulto bien cuidado da de 30 a 60 kg al año, es decir, de 140 a 270 aguacates."),
            ("¿Cuántos años tarda un aguacate en dar fruto?", "Un árbol injertado da las primeras cosechas al tercer o cuarto año. Uno de semilla puede tardar de 8 a 15 años y no siempre da buena fruta."),
            ("¿Cuántos kilos de aguacate da una hectárea?", "Una plantación adulta da de 8.000 a 15.000 kg por hectárea, y más de 20.000 en las mejor llevadas en buenos años."),
        ],
        "relacionadas": ["produccion-naranjo-kilos", "riego-arboles-frutales", "marco-plantacion", "helada-proteccion-cultivos"],
    },
    {
        "slug": "produccion-ciruelo-kilos",
        "titulo": "Calculadora de producción de ciruelos",
        "titulo_seo": "Cuántos kilos de ciruelas da un ciruelo y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de ciruelas por árbol y por hectárea según la edad de los ciruelos y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un ciruelo", "produccion ciruelo por arbol", "kilos de ciruelas por hectarea", "ciruelos por hectarea", "rendimiento ciruelo japones", "ciruelo cuando da fruto"],
        "intro": "Pon cuántos ciruelos tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 500, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad", "tipo": "opciones", "valor": "45", "opciones": [("5", "3 a 4 años (unos 5 kg por árbol)"), ("20", "5 a 6 años (unos 20 kg)"), ("35", "7 a 10 años (unos 35 kg)"), ("45", "Adultos, más de 10 años (unos 45 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 40, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"5": None, "20": None, "35": None, "45": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"],
         ["Ciruelas aproximadas (de unos 50 g)", tot / 0.05, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de árboles por los kilos que da cada uno, que dependen sobre todo de la edad. Como referencia para ciruelos en regadío y bien cuidados (sobre todo ciruelo japonés, el más plantado en España):</p>
<ul>
<li>De 3 a 4 años: unos 5 kg por árbol, las primeras cosechas.</li>
<li>De 5 a 6 años: unos 20 kg.</li>
<li>De 7 a 10 años: unos 35 kg.</li>
<li>Adultos de más de 10 años: unos 45 kg.</li>
</ul>
<code class="formula">cosecha = árboles × kg por árbol<br>superficie (ha) = árboles × distancia entre filas × distancia entre árboles ÷ 10.000</code>
<p>El número de ciruelas se calcula con un peso medio de 50 g por pieza: las japonesas grandes pesan más y las europeas pequeñas, como la claudia, menos.</p>
<h2>Ejemplo</h2>
<p>500 ciruelos adultos a 5 × 4 m: 500 × 45 = <strong>22.500 kg</strong> de ciruelas en 1 hectárea, con 500 árboles por hectárea.</p>
<h2>Cómo interpretarlo</h2>
<p>El ciruelo florece pronto y las heladas de primavera pueden llevarse buena parte de la cosecha. Muchas variedades necesitan otra cercana que las polinice, y sin aclareo de frutos dan muchas ciruelas pequeñas. En secano la producción baja mucho. Si sabes lo que dan tus árboles, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos da un ciruelo?", "Un ciruelo adulto en regadío da de 30 a 60 kg al año. Uno joven, de 3 o 4 años, unos 5 kg."),
            ("¿Cuántos años tarda un ciruelo en dar fruto?", "Un ciruelo injertado da las primeras ciruelas al tercer o cuarto año y llega a plena producción hacia los 8 o 10 años."),
            ("¿Cuántos kilos de ciruelas da una hectárea?", "Una plantación adulta bien llevada da de 20.000 a 30.000 kg por hectárea."),
        ],
        "relacionadas": ["produccion-melocotonero-kilos", "produccion-cerezo-kilos", "marco-plantacion", "riego-arboles-frutales"],
    },
    {
        "slug": "produccion-albaricoquero-kilos",
        "titulo": "Calculadora de producción de albaricoqueros",
        "titulo_seo": "Cuántos kilos de albaricoques da un albaricoquero y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de albaricoques por árbol y por hectárea según la edad de los albaricoqueros y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un albaricoquero", "produccion albaricoquero por arbol", "kilos de albaricoques por hectarea", "albaricoqueros por hectarea", "rendimiento albaricoquero", "albaricoquero cuando da fruto"],
        "intro": "Pon cuántos albaricoqueros tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 330, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad", "tipo": "opciones", "valor": "60", "opciones": [("5", "3 a 4 años (unos 5 kg por árbol)"), ("25", "5 a 6 años (unos 25 kg)"), ("45", "7 a 12 años (unos 45 kg)"), ("60", "Adultos, más de 12 años (unos 60 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 50, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"5": None, "25": None, "45": None, "60": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"],
         ["Albaricoques aproximados (de unos 50 g)", tot / 0.05, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de árboles por los kilos que da cada uno, que dependen sobre todo de la edad. Como referencia para albaricoqueros en regadío y bien cuidados:</p>
<ul>
<li>De 3 a 4 años: unos 5 kg por árbol, las primeras cosechas.</li>
<li>De 5 a 6 años: unos 25 kg.</li>
<li>De 7 a 12 años: unos 45 kg.</li>
<li>Adultos de más de 12 años: unos 60 kg.</li>
</ul>
<code class="formula">cosecha = árboles × kg por árbol<br>superficie (ha) = árboles × distancia entre filas × distancia entre árboles ÷ 10.000</code>
<p>El número de albaricoques se calcula con un peso medio de 50 g por pieza.</p>
<h2>Ejemplo</h2>
<p>330 albaricoqueros adultos a 6 × 5 m: 330 × 60 = <strong>19.800 kg</strong> de albaricoques en 0,99 hectáreas, unos 20.000 kg por hectárea con 333 árboles por hectárea.</p>
<h2>Cómo interpretarlo</h2>
<p>El albaricoquero es de los frutales que antes florecen, en febrero o marzo, y una helada en la floración puede dejarlo casi sin fruta: por eso la cosecha varía mucho de un año a otro. También es sensible a las lluvias en la maduración, que rajan la fruta. En secano produce bastante menos. Si sabes lo que dan tus árboles, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos da un albaricoquero?", "Un albaricoquero adulto en regadío da de 40 a 80 kg en un año normal. Uno joven, de 3 o 4 años, unos 5 kg."),
            ("¿Cuántos años tarda un albaricoquero en dar fruto?", "Empieza a dar algo al tercer o cuarto año y llega a plena producción hacia los 7 u 8 años."),
            ("¿Cuántos kilos de albaricoques da una hectárea?", "Una plantación adulta de regadío da de 15.000 a 25.000 kg por hectárea, según la variedad y las heladas del año."),
        ],
        "relacionadas": ["produccion-melocotonero-kilos", "produccion-almendro-kilos", "marco-plantacion", "helada-proteccion-cultivos"],
    },
    {
        "slug": "produccion-granado-kilos",
        "titulo": "Calculadora de producción de granados",
        "titulo_seo": "Cuántos kilos de granadas da un granado y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos y el número de granadas por árbol y por hectárea según la edad de los granados y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un granado", "produccion granado por arbol", "kilos de granadas por hectarea", "granados por hectarea", "rendimiento granado mollar", "granado cuando da fruto"],
        "intro": "Pon cuántos granados tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 500, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad", "tipo": "opciones", "valor": "40", "opciones": [("5", "2 a 3 años (unos 5 kg por árbol)"), ("15", "4 a 5 años (unos 15 kg)"), ("30", "6 a 8 años (unos 30 kg)"), ("40", "Adultos, más de 8 años (unos 40 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 40, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"5": None, "15": None, "30": None, "40": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"],
         ["Granadas aproximadas (de unos 350 g)", tot / 0.35, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de árboles por los kilos que da cada uno, que dependen sobre todo de la edad. Como referencia para granados en regadío y bien cuidados (como la Mollar de Elche):</p>
<ul>
<li>De 2 a 3 años: unos 5 kg por árbol, las primeras granadas.</li>
<li>De 4 a 5 años: unos 15 kg.</li>
<li>De 6 a 8 años: unos 30 kg.</li>
<li>Adultos de más de 8 años: unos 40 kg.</li>
</ul>
<code class="formula">cosecha = árboles × kg por árbol<br>superficie (ha) = árboles × distancia entre filas × distancia entre árboles ÷ 10.000</code>
<p>El número de granadas se calcula con un peso medio de 350 g por pieza.</p>
<h2>Ejemplo</h2>
<p>500 granados adultos a 5 × 4 m: 500 × 40 = <strong>20.000 kg</strong> de granadas en 1 hectárea, unas 57.000 granadas.</p>
<h2>Cómo interpretarlo</h2>
<p>El granado aguanta bien el calor y la sequía, pero para dar buena fruta necesita riego regular: los cambios bruscos de humedad al final del verano rajan las granadas. La poda para formar el árbol y quitar los chupones del pie mejora el tamaño. Si sabes lo que dan tus árboles, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos da un granado?", "Un granado adulto en regadío da de 30 a 50 kg al año, unas 85 a 140 granadas."),
            ("¿Cuántos años tarda un granado en dar fruto?", "Da las primeras granadas al segundo o tercer año y llega a plena producción hacia los 7 u 8 años."),
            ("¿Cuántos kilos de granadas da una hectárea?", "Una plantación adulta bien llevada da de 15.000 a 30.000 kg por hectárea."),
        ],
        "relacionadas": ["produccion-higuera-higos-kilos", "marco-plantacion", "riego-arboles-frutales", "produccion-ciruelo-kilos"],
    },
    {
        "slug": "produccion-kiwi-kilos",
        "titulo": "Calculadora de producción de kiwis",
        "titulo_seo": "Cuántos kilos de kiwis da una planta y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de kiwis por planta y por hectárea según la edad, las plantas macho y el marco del emparrado, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da una planta de kiwi", "produccion kiwi por planta", "kilos de kiwi por hectarea", "plantas de kiwi por hectarea", "kiwi macho y hembra cuantos", "kiwi cuando da fruto"],
        "intro": "Pon cuántas plantas de kiwi tienes en total, qué parte son machos (solo sirven para polinizar), la edad de las hembras y el marco del emparrado. Si sabes lo que dan tus plantas, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de plantas (machos y hembras)", "valor": 500, "paso": 1, "min": 0},
            {"id": "pm", "etiqueta": "Plantas macho (polinizadoras, no dan fruta)", "valor": 11, "paso": "any", "min": 0, "max": 90, "unidad": "%"},
            {"id": "e", "etiqueta": "Edad", "tipo": "opciones", "valor": "50", "opciones": [("3", "3 años (unos 3 kg por planta hembra)"), ("15", "4 a 5 años (unos 15 kg)"), ("35", "6 a 7 años (unos 35 kg)"), ("50", "Adultas, más de 7 años (unos 50 kg)"), ("propio", "Mis propios kilos por planta hembra")]},
            {"id": "kp", "etiqueta": "Kilos por planta hembra", "valor": 50, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"3": None, "15": None, "35": None, "50": None, "propio": "Kilos por planta hembra"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre plantas de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de plantas.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por planta hembra.";
var nh = v.n * (1 - (v.pm >= 0 && v.pm < 100 ? v.pm : 0) / 100), tot = nh * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por planta hembra", kg, "num"], ["Plantas hembra que producen", nh, "int"],
         ["Kiwis aproximados (de unos 100 g)", tot / 0.1, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Plantas por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Solo dan fruta las plantas hembra, así que primero se quitan los machos, que se ponen para polinizar (lo normal es uno por cada 6 a 8 hembras, un 11 a 14 % de las plantas). Después se multiplican las hembras por lo que da cada una según la edad, en emparrado o en T, con riego:</p>
<ul>
<li>A los 3 años: unos 3 kg por planta hembra, las primeras cosechas.</li>
<li>De 4 a 5 años: unos 15 kg.</li>
<li>De 6 a 7 años: unos 35 kg.</li>
<li>Adultas de más de 7 años: unos 50 kg.</li>
</ul>
<code class="formula">hembras = plantas × (1 − % de machos ÷ 100)<br>cosecha = hembras × kg por planta hembra<br>superficie (ha) = plantas × distancia entre filas × distancia entre plantas ÷ 10.000</code>
<p>El número de kiwis se calcula con un peso medio de 100 g por pieza, lo normal en la variedad Hayward.</p>
<h2>Ejemplo</h2>
<p>500 plantas adultas a 5 × 4 m con un 11 % de machos: 445 hembras × 50 = <strong>22.250 kg</strong> de kiwis en 1 hectárea, unos 222.500 kiwis.</p>
<h2>Cómo interpretarlo</h2>
<p>El kiwi necesita mucha agua, suelos sueltos sin encharcamiento y protección del viento, por eso en España se cultiva sobre todo en Galicia, Asturias y Cantabria. Las heladas tardías dañan los brotes y la falta de abejas en la floración da frutos pequeños. Si sabes lo que dan tus plantas, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos da una planta de kiwi?", "Una planta hembra adulta bien cuidada da de 40 a 70 kg al año, unos 400 a 700 kiwis. Los machos no dan fruta."),
            ("¿Cuántos años tarda un kiwi en dar fruto?", "Da las primeras cosechas al tercer año y llega a plena producción hacia los 7 u 8 años."),
            ("¿Cuántos kiwis macho hacen falta?", "Uno por cada 6 a 8 hembras, repartidos por la plantación para que el polen llegue a todas."),
        ],
        "relacionadas": ["marco-plantacion", "riego-arboles-frutales", "helada-proteccion-cultivos", "produccion-aguacate-kilos"],
    },
    {
        "slug": "produccion-caqui-kilos",
        "titulo": "Calculadora de producción de caquis",
        "titulo_seo": "Cuántos kilos de caquis da un árbol y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos y el número de caquis por árbol y por hectárea según la edad de los árboles y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un caqui", "produccion caqui por arbol", "kilos de caqui por hectarea", "caquis por hectarea", "rendimiento persimon rojo brillante", "caqui cuando da fruto"],
        "intro": "Pon cuántos caquis tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 500, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad", "tipo": "opciones", "valor": "70", "opciones": [("10", "3 a 4 años (unos 10 kg por árbol)"), ("30", "5 a 6 años (unos 30 kg)"), ("50", "7 a 9 años (unos 50 kg)"), ("70", "Adultos, más de 9 años (unos 70 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 70, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"10": None, "30": None, "50": None, "70": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"],
         ["Caquis aproximados (de unos 250 g)", tot / 0.25, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de árboles por los kilos que da cada uno, que dependen sobre todo de la edad. Como referencia para caquis en regadío y bien cuidados (como el Rojo Brillante o Persimon de la Ribera del Xúquer):</p>
<ul>
<li>De 3 a 4 años: unos 10 kg por árbol, las primeras cosechas.</li>
<li>De 5 a 6 años: unos 30 kg.</li>
<li>De 7 a 9 años: unos 50 kg.</li>
<li>Adultos de más de 9 años: unos 70 kg.</li>
</ul>
<code class="formula">cosecha = árboles × kg por árbol<br>superficie (ha) = árboles × distancia entre filas × distancia entre árboles ÷ 10.000</code>
<p>El número de caquis se calcula con un peso medio de 250 g por pieza.</p>
<h2>Ejemplo</h2>
<p>500 caquis adultos a 5 × 4 m: 500 × 70 = <strong>35.000 kg</strong> de caquis en 1 hectárea, unos 140.000 caquis.</p>
<h2>Cómo interpretarlo</h2>
<p>El caqui es muy productivo, pero tiende a cargar mucho y a dar fruta pequeña: aclarar los frutos en primavera y podar cada año mejora el tamaño y evita la vecería. Necesita riego regular en verano y sufre con el viento, que roza y mancha la piel. Si sabes lo que dan tus árboles, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos da un caqui?", "Un caqui adulto en regadío da de 50 a 100 kg al año, unas 200 a 400 piezas."),
            ("¿Cuántos años tarda un caqui en dar fruto?", "Da las primeras cosechas al tercer o cuarto año y llega a plena producción hacia los 8 o 10 años."),
            ("¿Cuántos kilos de caqui da una hectárea?", "Una plantación adulta bien llevada da de 25.000 a 45.000 kg por hectárea."),
        ],
        "relacionadas": ["produccion-granado-kilos", "marco-plantacion", "riego-arboles-frutales", "produccion-naranjo-kilos"],
    },
    {
        "slug": "produccion-mandarino-kilos",
        "titulo": "Calculadora de producción de mandarinos",
        "titulo_seo": "Cuántos kilos de mandarinas da un mandarino y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos y el número de mandarinas por árbol y por hectárea según la edad de los mandarinos y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un mandarino", "produccion mandarino por arbol", "kilos de mandarinas por hectarea", "mandarinos por hectarea", "rendimiento clementina", "mandarino cuando da fruto"],
        "intro": "Pon cuántos mandarinos tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 500, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad", "tipo": "opciones", "valor": "60", "opciones": [("8", "3 a 4 años (unos 8 kg por árbol)"), ("25", "5 a 6 años (unos 25 kg)"), ("45", "7 a 9 años (unos 45 kg)"), ("60", "Adultos, más de 9 años (unos 60 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 60, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"8": None, "25": None, "45": None, "60": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"],
         ["Mandarinas aproximadas (de unos 80 g)", tot / 0.08, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de árboles por los kilos que da cada uno, que dependen sobre todo de la edad. Como referencia para mandarinos y clementinos en regadío y bien cuidados:</p>
<ul>
<li>De 3 a 4 años: unos 8 kg por árbol, las primeras cosechas.</li>
<li>De 5 a 6 años: unos 25 kg.</li>
<li>De 7 a 9 años: unos 45 kg.</li>
<li>Adultos de más de 9 años: unos 60 kg.</li>
</ul>
<code class="formula">cosecha = árboles × kg por árbol<br>superficie (ha) = árboles × distancia entre filas × distancia entre árboles ÷ 10.000</code>
<p>El número de mandarinas se calcula con un peso medio de 80 g por pieza, lo normal en una clementina.</p>
<h2>Ejemplo</h2>
<p>500 mandarinos adultos a 5 × 4 m: 500 × 60 = <strong>30.000 kg</strong> de mandarinas en 1 hectárea, unas 375.000 mandarinas.</p>
<h2>Cómo interpretarlo</h2>
<p>Las variedades cambian mucho: las clementinas tempranas suelen dar menos kilos que las híbridas tardías como la Ortanique o la Tango. Algunas variedades alternan años de mucha y poca cosecha, y un mal cuajado en primavera baja los kilos. Si sabes lo que dan tus árboles, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos da un mandarino?", "Un mandarino adulto en regadío da de 50 a 80 kg al año, unas 600 a 1.000 mandarinas."),
            ("¿Cuántos años tarda un mandarino en dar fruto?", "Un árbol injertado da las primeras mandarinas al tercer año y llega a plena producción hacia los 8 o 10 años."),
            ("¿Cuántos kilos de mandarinas da una hectárea?", "Una plantación adulta bien llevada da de 25.000 a 40.000 kg por hectárea."),
        ],
        "relacionadas": ["produccion-naranjo-kilos", "marco-plantacion", "riego-arboles-frutales", "produccion-caqui-kilos"],
    },
    {
        "slug": "produccion-nispero-kilos",
        "titulo": "Calculadora de producción de nísperos",
        "titulo_seo": "Cuántos kilos de nísperos da un árbol y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos y el número de nísperos por árbol y por hectárea según la edad de los árboles y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un nispero", "produccion nispero por arbol", "kilos de nisperos por hectarea", "nisperos por hectarea", "rendimiento nispero algerie", "nispero cuando da fruto"],
        "intro": "Pon cuántos nísperos tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 500, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad", "tipo": "opciones", "valor": "45", "opciones": [("5", "3 a 4 años (unos 5 kg por árbol)"), ("15", "5 a 6 años (unos 15 kg)"), ("30", "7 a 9 años (unos 30 kg)"), ("45", "Adultos, más de 9 años (unos 45 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 45, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"5": None, "15": None, "30": None, "45": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"],
         ["Nísperos aproximados (de unos 50 g)", tot / 0.05, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de árboles por los kilos que da cada uno, que dependen sobre todo de la edad. Como referencia para nísperos japoneses en regadío y bien cuidados (como el Algerie de Callosa d'en Sarrià):</p>
<ul>
<li>De 3 a 4 años: unos 5 kg por árbol, las primeras cosechas.</li>
<li>De 5 a 6 años: unos 15 kg.</li>
<li>De 7 a 9 años: unos 30 kg.</li>
<li>Adultos de más de 9 años: unos 45 kg.</li>
</ul>
<code class="formula">cosecha = árboles × kg por árbol<br>superficie (ha) = árboles × distancia entre filas × distancia entre árboles ÷ 10.000</code>
<p>El número de nísperos se calcula con un peso medio de 50 g por pieza.</p>
<h2>Ejemplo</h2>
<p>500 nísperos adultos a 5 × 4 m: 500 × 45 = <strong>22.500 kg</strong> de nísperos en 1 hectárea, unos 450.000 nísperos.</p>
<h2>Cómo interpretarlo</h2>
<p>El níspero florece en otoño y madura en primavera, así que las heladas del invierno pueden dañar los frutos pequeños. Para conseguir piezas grandes se aclaran los racimos dejando 4 o 5 frutos, y en las zonas productoras se embolsan o se cubren con malla. Si sabes lo que dan tus árboles, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos da un níspero?", "Un níspero adulto en regadío da de 30 a 60 kg al año, unas 600 a 1.200 piezas."),
            ("¿Cuántos años tarda un níspero en dar fruto?", "Un árbol injertado da los primeros frutos al tercer o cuarto año; uno de semilla puede tardar de 6 a 8 años."),
            ("¿Cuántos kilos de nísperos da una hectárea?", "Una plantación adulta bien llevada da de 15.000 a 30.000 kg por hectárea."),
        ],
        "relacionadas": ["produccion-caqui-kilos", "marco-plantacion", "riego-arboles-frutales", "helada-proteccion-cultivos"],
    },
    {
        "slug": "produccion-membrillero-kilos",
        "titulo": "Calculadora de producción de membrilleros",
        "titulo_seo": "Cuántos kilos de membrillos da un membrillero y una hectárea según la edad",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos y el número de membrillos por árbol y por hectárea según la edad de los membrilleros y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da un membrillero", "produccion membrillero por arbol", "kilos de membrillo por hectarea", "membrilleros por hectarea", "rendimiento membrillo", "membrillero cuando da fruto"],
        "intro": "Pon cuántos membrilleros tienes, su edad y el marco de plantación (la distancia entre filas y entre árboles). Si sabes lo que dan tus árboles, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de árboles", "valor": 500, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad", "tipo": "opciones", "valor": "45", "opciones": [("8", "3 a 4 años (unos 8 kg por árbol)"), ("20", "5 a 6 años (unos 20 kg)"), ("35", "7 a 9 años (unos 35 kg)"), ("45", "Adultos, más de 9 años (unos 45 kg)"), ("propio", "Mis propios kilos por árbol")]},
            {"id": "kp", "etiqueta": "Kilos por árbol", "valor": 45, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"8": None, "20": None, "35": None, "45": None, "propio": "Kilos por árbol"}}},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre árboles de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de árboles.";
var kg = v.e === "propio" ? v.kp : Number(v.e);
if (!(kg > 0)) return "Pon los kilos por árbol.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por árbol", kg, "num"],
         ["Membrillos aproximados (de unos 300 g)", tot / 0.3, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Árboles por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de árboles por los kilos que da cada uno, que dependen sobre todo de la edad. Como referencia para membrilleros en regadío y bien cuidados:</p>
<ul>
<li>De 3 a 4 años: unos 8 kg por árbol, las primeras cosechas.</li>
<li>De 5 a 6 años: unos 20 kg.</li>
<li>De 7 a 9 años: unos 35 kg.</li>
<li>Adultos de más de 9 años: unos 45 kg.</li>
</ul>
<code class="formula">cosecha = árboles × kg por árbol<br>superficie (ha) = árboles × distancia entre filas × distancia entre árboles ÷ 10.000</code>
<p>El número de membrillos se calcula con un peso medio de 300 g por pieza.</p>
<h2>Ejemplo</h2>
<p>500 membrilleros adultos a 5 × 4 m: 500 × 45 = <strong>22.500 kg</strong> de membrillos en 1 hectárea, unos 75.000 membrillos.</p>
<h2>Cómo interpretarlo</h2>
<p>El membrillero es rústico y aguanta suelos pesados y frío, pero el moteado y la monilia pueden estropear mucha fruta en los años lluviosos. Para hacer dulce de membrillo se cuenta más o menos el mismo peso de azúcar que de pulpa, y de 1 kg de membrillos salen unos 700 g de pulpa. Si sabes lo que dan tus árboles, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos da un membrillero?", "Un membrillero adulto bien cuidado da de 30 a 60 kg al año, unas 100 a 200 piezas."),
            ("¿Cuántos años tarda un membrillero en dar fruto?", "Da los primeros membrillos al tercer o cuarto año y llega a plena producción hacia los 8 o 10 años."),
            ("¿Cuántos kilos de membrillos da una hectárea?", "Una plantación adulta bien llevada da de 15.000 a 30.000 kg por hectárea."),
        ],
        "relacionadas": ["produccion-manzano-kilos", "marco-plantacion", "riego-arboles-frutales", "produccion-nispero-kilos"],
    },
    {
        "slug": "produccion-higo-chumbo-kilos",
        "titulo": "Calculadora de producción de chumberas",
        "titulo_seo": "Cuántos kilos de higos chumbos da una chumbera y una hectárea",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos y el número de higos chumbos por chumbera y por hectárea según la edad de las plantas, el riego y el marco de plantación.",
        "palabras": ["cuantos higos chumbos da una chumbera", "produccion chumbera por planta", "kilos de higo chumbo por hectarea", "rendimiento nopal tuna", "chumberas por hectarea", "cultivo higo chumbo rentabilidad"],
        "intro": "Pon cuántas chumberas tienes, su edad, si las riegas y el marco de plantación (la distancia entre filas y entre plantas). Si sabes lo que dan tus plantas, elige «Mis propios kilos».",
        "campos": [
            {"id": "n", "etiqueta": "Número de chumberas", "valor": 500, "paso": 1, "min": 0},
            {"id": "e", "etiqueta": "Edad", "tipo": "opciones", "valor": "30", "opciones": [("4", "2 a 3 años (unos 4 kg por planta)"), ("12", "4 a 5 años (unos 12 kg)"), ("22", "6 a 7 años (unos 22 kg)"), ("30", "Adultas, más de 7 años (unos 30 kg)"), ("propio", "Mis propios kilos por planta")]},
            {"id": "kp", "etiqueta": "Kilos por planta", "valor": 30, "paso": "any", "min": 0, "unidad": "kg", "segun": {"e": {"4": None, "12": None, "22": None, "30": None, "propio": "Kilos por planta"}}},
            {"id": "r", "etiqueta": "Riego", "tipo": "opciones", "valor": "1", "opciones": [("1", "Con algún riego de apoyo en verano"), ("0.6", "De secano, sin riego")]},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre plantas de la fila", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de chumberas.";
var kg = v.e === "propio" ? v.kp : Number(v.e) * Number(v.r);
if (!(kg > 0)) return "Pon los kilos por planta.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por planta", kg, "num"],
         ["Higos chumbos aproximados (de unos 120 g)", tot / 0.12, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Plantas por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de chumberas por los kilos que da cada una, que dependen sobre todo de la edad y del agua. Como referencia para chumberas de fruto (<em>Opuntia ficus-indica</em>) en plantación, con algún riego de apoyo en verano:</p>
<ul>
<li>De 2 a 3 años: unos 4 kg por planta, los primeros frutos.</li>
<li>De 4 a 5 años: unos 12 kg.</li>
<li>De 6 a 7 años: unos 22 kg.</li>
<li>Adultas de más de 7 años: unos 30 kg.</li>
</ul>
<p>De secano se cuenta un 40 % menos.</p>
<code class="formula">cosecha = plantas × kg por planta<br>superficie (ha) = plantas × distancia entre filas × distancia entre plantas ÷ 10.000</code>
<p>El número de frutos se calcula con un peso medio de 120 g por higo chumbo.</p>
<h2>Ejemplo</h2>
<p>500 chumberas adultas con riego de apoyo a 5 × 4 m: 500 × 30 = <strong>15.000 kg</strong> de higos chumbos en 1 hectárea, unos 125.000 frutos.</p>
<h2>Cómo interpretarlo</h2>
<p>La chumbera aguanta la sequía y los suelos pobres, pero da más y mejores frutos con algún riego en verano. En las plantaciones comerciales se quita la primera floración para tener una segunda cosecha más tardía, en otoño, que se paga mejor. La cochinilla del carmín ha secado muchas chumberas en el sureste y en Canarias: revisa las palas a menudo. Si sabes lo que dan tus plantas, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos higos chumbos da una chumbera?", "Una chumbera adulta en plantación da de 20 a 40 kg al año, unos 150 a 300 frutos; una silvestre grande puede dar más."),
            ("¿Cuántos años tarda una chumbera en dar fruto?", "Plantada de pala, da los primeros frutos al segundo o tercer año y llega a plena producción hacia el séptimo u octavo."),
            ("¿Cuántos kilos de higo chumbo da una hectárea?", "Una plantación adulta da de 8.000 a 10.000 kg por hectárea de secano y de 15.000 a 25.000 con riego de apoyo."),
        ],
        "relacionadas": ["produccion-higuera-higos-kilos", "marco-plantacion", "produccion-granado-kilos", "riego-arboles-frutales"],
    },
    {
        "slug": "produccion-frambuesa-arandano-kilos",
        "titulo": "Calculadora de producción de frambuesas y arándanos",
        "titulo_seo": "Cuántos kilos de frambuesas o arándanos da una planta y una hectárea",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de frambuesas o arándanos por planta y por hectárea según la edad de las plantas y el marco de plantación, y lo que vale la cosecha.",
        "palabras": ["cuantos kilos da una planta de arandanos", "produccion arandano por planta", "kilos de frambuesa por planta", "arandanos por hectarea kilos", "rendimiento frambuesa por hectarea", "cuantas frambuesas da una planta"],
        "intro": "Elige el cultivo y la edad de las plantas, pon cuántas tienes y el marco de plantación (la distancia entre filas y entre plantas). Si sabes lo que dan tus plantas, elige «Mis propios kilos».",
        "campos": [
            {"id": "e", "etiqueta": "Cultivo y edad", "tipo": "opciones", "valor": "a4",
             "opciones": [("a0.5", "Arándano de 2 años (unos 0,5 kg por planta)"), ("a1.5", "Arándano de 3 años (unos 1,5 kg)"), ("a3", "Arándano de 4 a 5 años (unos 3 kg)"), ("a4", "Arándano adulto, 6 años o más (unos 4 kg)"),
                          ("f0.4", "Frambueso del primer año (unos 0,4 kg por planta)"), ("f1", "Frambueso del segundo año o más (unos 1 kg)"), ("ap", "Arándanos: mis propios kilos por planta"), ("fp", "Frambuesas: mis propios kilos por planta")]},
            {"id": "kp", "etiqueta": "Kilos por planta", "valor": 2, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"e": {"a0.5": None, "a1.5": None, "a3": None, "a4": None, "f0.4": None, "f1": None, "ap": "Kilos por planta", "fp": "Kilos por planta"}}},
            {"id": "n", "etiqueta": "Número de plantas", "valor": 3300, "paso": 1, "min": 0},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre plantas de la fila", "valor": 1, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio en el campo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de plantas.";
var e = String(v.e || ""), cu = e.charAt(0);
if (cu !== "a" && cu !== "f") return "Elige el cultivo y la edad.";
var kg = e.charAt(1) === "p" ? v.kp : Number(e.slice(1));
if (!(kg > 0)) return "Pon los kilos por planta.";
var tot = v.n * kg, peso = cu === "f" ? 0.004 : 0.002;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por planta", kg, "num"],
         ["Tarrinas de 125 g", tot / 0.125, "int"], ["Frutos aproximados", tot / peso, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la plantación (ha)", ha, "num"]);
  r.push(["Plantas por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de plantas por los kilos que da cada una. Como referencia, con riego por goteo y bien cuidadas:</p>
<ul>
<li><strong>Arándano alto</strong>: unos 0,5 kg a los 2 años, 1,5 kg a los 3, 3 kg a los 4 o 5 años y unos 4 kg de adulto, a partir del sexto año. Se planta a unos 3 × 0,8 a 1 m, de 3.300 a 4.000 plantas por hectárea.</li>
<li><strong>Frambueso</strong>: unos 0,4 kg el primer año y 1 kg a partir del segundo. Se planta a unos 2,5 a 3 m entre filas y 0,4 a 0,5 m entre plantas.</li>
</ul>
<code class="formula">cosecha = plantas × kg por planta<br>superficie (ha) = plantas × distancia entre filas × distancia entre plantas ÷ 10.000</code>
<p>El número de frutos se calcula con un peso medio de 2 g por arándano y 4 g por frambuesa.</p>
<h2>Ejemplo</h2>
<p>3.300 arándanos adultos a 3 × 1 m: 3.300 × 4 = <strong>13.200 kg</strong> en casi 1 hectárea, unas 105.600 tarrinas de 125 g.</p>
<h2>Cómo interpretarlo</h2>
<p>El arándano necesita suelo ácido (pH de 4,5 a 5,5), agua de buena calidad y horas de frío según la variedad; en suelos calizos hay que cultivarlo en maceta o con sustrato ácido. El frambueso da más bajo túnel o con malla, y las variedades remontantes dan dos cosechas al año. Las plantaciones comerciales de Huelva bajo túnel superan estas cifras. Si sabes lo que dan tus plantas, usa tus propios kilos.</p>
""",
        "faq": [
            ("¿Cuántos kilos de arándanos da una planta?", "Un arándano alto adulto bien cuidado da de 3 a 6 kg al año; los primeros años, de 0,5 a 1,5 kg."),
            ("¿Cuántos kilos de frambuesas da una planta?", "De 0,5 a 1,5 kg al año a partir del segundo año, según la variedad y si está bajo túnel."),
            ("¿Cuántos kilos de arándanos da una hectárea?", "Una plantación adulta da de 10.000 a 20.000 kg por hectárea."),
        ],
        "relacionadas": ["plantas-fresas-metro-cuadrado", "marco-plantacion", "produccion-kiwi-kilos", "cal-suelo-ph"],
    },
    {
        "slug": "produccion-vid-uva-kilos",
        "titulo": "Calculadora de producción de uva por cepa y hectárea",
        "titulo_seo": "Cuántos kilos de uva da una cepa y una hectárea de viña",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de uva por cepa y por hectárea según el sistema de cultivo, el riego y la edad de la viña, y los litros de vino que salen.",
        "palabras": ["cuantos kilos de uva da una cepa", "produccion de uva por hectarea", "kilos de uva por hectarea secano", "rendimiento viña regadio", "cepas por hectarea", "cuanto vino da una hectarea de viña"],
        "intro": "Elige cómo está formada la viña y si es de secano o de regadío, la edad, cuántas cepas tienes y el marco de plantación. Si sabes lo que dan tus cepas, elige «Mis propios kilos».",
        "campos": [
            {"id": "s", "etiqueta": "Sistema", "tipo": "opciones", "valor": "1.5",
             "opciones": [("1.5", "Vaso de secano (unos 1,5 kg por cepa)"), ("3", "Vaso con riego (unos 3 kg)"), ("2", "Espaldera de secano (unos 2 kg)"), ("4", "Espaldera con riego (unos 4 kg)"), ("10", "Parra o emparrado de casa (unos 10 kg)"), ("propio", "Mis propios kilos por cepa")]},
            {"id": "kp", "etiqueta": "Kilos por cepa", "valor": 3, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"s": {"1.5": None, "3": None, "2": None, "4": None, "10": None, "propio": "Kilos por cepa"}}},
            {"id": "e", "etiqueta": "Edad de la viña", "tipo": "opciones", "valor": "1",
             "opciones": [("0.2", "3 años (primera cosecha, un 20 %)"), ("0.6", "4 años (un 60 %)"), ("1", "De 5 a 30 años (plena producción)"), ("0.7", "Viña vieja, más de 30 años (un 70 %)")]},
            {"id": "n", "etiqueta": "Número de cepas", "valor": 2500, "paso": 1, "min": 0},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre cepas de la fila", "valor": 2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio de la uva (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de cepas.";
var base = v.s === "propio" ? v.kp : Number(v.s);
if (!(base > 0)) return "Pon los kilos por cepa.";
var kg = v.s === "propio" ? base : base * Number(v.e), tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "int"], ["Cosecha total (toneladas)", tot / 1000, "num"], ["Kilos por cepa", kg, "num"],
         ["Litros de vino tinto aproximados", tot * 0.7, "int"], ["Botellas de 75 cl", tot * 0.7 / 0.75, "int"]];
if (v.mf > 0 && v.ma > 0) {
  var ha = v.n * v.mf * v.ma / 10000;
  r.push(["Superficie de la viña (ha)", ha, "num"]);
  r.push(["Cepas por hectárea", 10000 / (v.mf * v.ma), "int"]);
  r.push(["Producción por hectárea (kg/ha)", tot / ha, "int"]);
  if (v.pr > 0) r.push(["Valor por hectárea", tot / ha * v.pr, "eur0"]);
}
if (v.pr > 0) r.push(["Valor de la cosecha", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de cepas por los kilos que da cada una. Como referencia para viñas de vinificación en plena producción:</p>
<ul>
<li>Vaso de secano: unos 1,5 kg por cepa, con marcos amplios de unas 2.500 cepas por hectárea.</li>
<li>Vaso con riego: unos 3 kg.</li>
<li>Espaldera de secano: unos 2 kg; con riego, unos 4 kg. Se suelen plantar de 2.500 a 3.500 cepas por hectárea.</li>
<li>Parra o emparrado de casa, muy desarrollada: unos 10 kg.</li>
</ul>
<p>Una viña joven da la primera cosecha al tercer año y llega a plena producción hacia el quinto; las viñas de más de 30 años dan menos uva, pero de más calidad.</p>
<code class="formula">cosecha = cepas × kg por cepa × factor de edad<br>litros de vino tinto ≈ kg de uva × 0,7</code>
<h2>Ejemplo</h2>
<p>2.500 cepas en vaso de secano a 2 × 2 m: 2.500 × 1,5 = <strong>3.750 kg</strong> de uva en 1 hectárea, unos 2.625 litros de vino tinto, 3.500 botellas.</p>
<h2>Cómo interpretarlo</h2>
<p>La lluvia del año, las heladas de primavera, el granizo y enfermedades como el mildiu o el oídio hacen variar mucho la cosecha de un año a otro. Si la viña está en una denominación de origen, su reglamento fija un máximo de kilos por hectárea que se pueden amparar, y en muchas se poda para no pasarlo. Para el vino blanco salen algo menos de litros por kilo (mira la calculadora de litros de vino por kilos de uva).</p>
""",
        "faq": [
            ("¿Cuántos kilos de uva da una cepa?", "De 1 a 2 kg en vaso de secano, de 3 a 5 kg en espaldera con riego y mucho más una parra de casa bien desarrollada."),
            ("¿Cuántos kilos de uva da una hectárea?", "De 3.000 a 6.000 kg en secano y de 10.000 a 15.000 kg en regadío, según la zona y la variedad."),
            ("¿Cuánto vino sale de una hectárea de viña?", "Con 5.000 kg de uva salen unos 3.500 litros de tinto, unas 4.700 botellas."),
        ],
        "relacionadas": ["litros-vino-kilos-uva", "marco-plantacion", "produccion-olivo-kilos-arbol", "produccion-almendro-kilos"],
    },
    {
        "slug": "produccion-tomatera-kilos",
        "titulo": "Calculadora de producción de tomates por planta y metro cuadrado",
        "titulo_seo": "Cuántos kilos de tomates da una tomatera y un metro cuadrado de huerto",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima los kilos de tomates por planta, por metro cuadrado y en total según el tipo de tomate, si va al aire libre, en invernadero o en maceta.",
        "palabras": ["cuantos kilos de tomates da una planta", "produccion tomatera", "kilos de tomate por metro cuadrado", "cuantas tomateras por persona", "produccion tomate invernadero", "tomates cherry por planta"],
        "intro": "Elige el tipo de tomate y dónde lo cultivas, cuántas plantas pones y el marco de plantación. Si sabes lo que dan tus tomateras, elige «Mis propios kilos».",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de tomate", "tipo": "opciones", "valor": "gr",
             "opciones": [("gr", "Grande de ensalada o de colgar con tutor"), ("pe", "Pera o de salsa"), ("ch", "Cherry"), ("ra", "Rastrero o de mata baja, sin tutor"), ("propio", "Mis propios kilos por planta")]},
            {"id": "kp", "etiqueta": "Kilos por planta", "valor": 4, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"t": {"gr": None, "pe": None, "ch": None, "ra": None, "propio": "Kilos por planta"}}},
            {"id": "c", "etiqueta": "Dónde se cultiva", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Huerto al aire libre"), ("2", "Invernadero, ciclo largo"), ("0.5", "Maceta o jardinera en el balcón")],
             "segun": {"t": {"propio": None}}},
            {"id": "n", "etiqueta": "Número de plantas", "valor": 10, "paso": 1, "min": 0},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 1, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre plantas de la fila", "valor": 0.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio del tomate en la tienda (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de plantas.";
var base = {gr: 4, pe: 3.5, ch: 2.5, ra: 2}[v.t];
var kg = v.t === "propio" ? v.kp : base * Number(v.c);
if (!(kg > 0)) return "Pon los kilos por planta.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "num"], ["Kilos por planta", kg, "num"], ["Tomates medianos de 150 g aproximados", tot / 0.15, "int"],
         ["Kilos a la semana en las 10 semanas de cosecha", tot / 10, "num"]];
if (v.mf > 0 && v.ma > 0) {
  var m2 = v.n * v.mf * v.ma;
  r.push(["Superficie que ocupan (m²)", m2, "num"]);
  r.push(["Plantas por metro cuadrado", 1 / (v.mf * v.ma), "num"]);
  r.push(["Producción por metro cuadrado (kg/m²)", tot / m2, "num"]);
}
if (v.pr > 0) r.push(["Lo que te ahorras en la tienda", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de plantas por los kilos que da cada una. Como referencia, una tomatera sana en un huerto al aire libre, con riego y bien abonada, da en una temporada:</p>
<ul>
<li>Tomate grande de ensalada o de colgar, entutorado: unos 4 kg.</li>
<li>Tomate pera o de salsa: unos 3,5 kg.</li>
<li>Tomate cherry: unos 2,5 kg (en muchos tomates pequeños).</li>
<li>Variedades rastreras o de mata baja, sin tutor: unos 2 kg.</li>
</ul>
<p>En invernadero, con ciclo largo de varios meses y más plantas por metro cuadrado, cada planta puede dar el doble; en maceta, más o menos la mitad, según el tamaño del tiesto (mejor de 20 litros o más).</p>
<code class="formula">cosecha = plantas × kg por planta × factor de cultivo<br>kg/m² = cosecha ÷ (plantas × distancia entre filas × distancia entre plantas)</code>
<h2>Ejemplo</h2>
<p>10 tomateras grandes en el huerto, a 1 × 0,5 m: 10 × 4 = <strong>40 kg de tomates</strong> en 5 m², 8 kg por metro cuadrado: unos 4 kg por semana durante las 10 semanas de cosecha.</p>
<h2>Cómo interpretarlo</h2>
<p>La cosecha real depende mucho del sol, el riego regular, el abonado y las plagas y enfermedades, como el mildiu o la tuta. Regar a menudo y poco a poco evita que los tomates se agrieten, y quitar los chupones en las variedades de tutor da tomates más grandes. Para una familia de cuatro que come tomate fresco a diario en verano suelen bastar de 8 a 12 plantas; si quieres hacer conserva o salsa, pon más de pera.</p>
""",
        "faq": [
            ("¿Cuántos kilos de tomates da una tomatera?", "De 3 a 5 kg por temporada una planta de tomate grande en el huerto, y el doble o más en invernadero con ciclo largo."),
            ("¿Cuántas tomateras se ponen por metro cuadrado?", "En el huerto, de 2 a 3 plantas por metro cuadrado, a unos 40 a 60 cm entre plantas y 1 m entre filas."),
            ("¿Cuántas tomateras hacen falta por persona?", "Para consumo en fresco, de 2 a 3 plantas por persona; para hacer conserva, de 4 a 6."),
        ],
        "relacionadas": ["produccion-huerto", "marco-plantacion", "riego-jardin-litros", "calorias-jardineria-huerto"],
    },
    {
        "slug": "tiempo-cortar-cesped",
        "titulo": "¿Cuánto se tarda en cortar el césped?",
        "titulo_seo": "Cuánto tiempo se tarda en segar el césped según los metros y el cortacésped",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuánto tardas en cortar el césped según los metros cuadrados, el ancho de corte del cortacésped, tu paso y el tiempo de vaciar la bolsa y maniobrar.",
        "palabras": ["cuanto se tarda en cortar el cesped", "tiempo segar cesped", "ancho de corte cortacesped", "metros cuadrados por hora cortacesped", "cortacesped para 1000 m2", "rendimiento cortacesped"],
        "intro": "Pon la superficie de césped, el ancho de corte de tu cortacésped (viene en el nombre del modelo o en la ficha, en cm), a qué velocidad andas y cuánto se solapa cada pasada con la anterior.",
        "campos": [
            {"id": "a", "etiqueta": "Superficie de césped", "valor": 500, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "an", "etiqueta": "Ancho de corte", "valor": 46, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "vel", "etiqueta": "Velocidad al cortar", "valor": 3.5, "paso": "any", "min": 0, "unidad": "km/h",
             "ayuda": "Andando con un cortacésped de empuje, de 3 a 4 km/h; con un tractor cortacésped, de 5 a 8 km/h."},
            {"id": "so", "etiqueta": "Solape entre pasadas", "valor": 10, "paso": "any", "min": 0, "max": 90, "unidad": "%"},
            {"id": "ef", "etiqueta": "Tiempo útil cortando (sin vaciar la bolsa ni girar)", "valor": 70, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.a > 0)) return "Pon la superficie de césped.";
if (!(v.an > 0)) return "Pon el ancho de corte en centímetros.";
if (!(v.vel > 0)) return "Pon la velocidad al cortar.";
if (!(v.so >= 0 && v.so < 100)) return "El solape tiene que estar entre 0 y 90 %.";
if (!(v.ef > 0 && v.ef <= 100)) return "El tiempo útil tiene que estar entre 1 y 100 %.";
var anE = v.an / 100 * (1 - v.so / 100), rend = anE * v.vel * 1000, horas = v.a / rend / (v.ef / 100);
var mins = Math.round(horas * 60);
return [["Tiempo total", Math.floor(mins / 60) + " h " + (mins % 60) + " min", "texto"], ["Tiempo total (horas)", horas, "horas"],
        ["Superficie por hora cortando (m²/h)", rend, "int"], ["Superficie por hora con paradas (m²/h)", rend * v.ef / 100, "int"],
        ["Distancia que recorres (km)", v.a / anE / 1000, "num"], ["Ancho útil de cada pasada (cm)", anE * 100, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En cada pasada, el cortacésped corta una franja igual a su ancho de corte menos lo que se solapa con la pasada anterior. Multiplicando ese ancho útil por la velocidad a la que avanzas sale la superficie que cortas por hora. Después se divide entre el porcentaje de tiempo que estás realmente cortando, porque una parte se va en girar, en vaciar la bolsa y en repasar los bordes.</p>
<code class="formula">m² por hora = ancho de corte (m) × (1 − solape) × velocidad (km/h) × 1.000<br>horas = superficie ÷ m² por hora ÷ tiempo útil</code>
<h2>Ejemplo</h2>
<p>500 m² con un cortacésped de 46 cm, andando a 3,5 km/h y con un 10 % de solape: el ancho útil es 41,4 cm y cortas 0,414 × 3.500 = 1.449 m² por hora. Con un 70 % de tiempo útil, tardas 500 ÷ 1.449 ÷ 0,7 = 0,49 horas, <strong>unos 30 minutos</strong>, y andas unos 1,2 km.</p>
<h2>Cómo interpretarlo</h2>
<p>Un jardín con muchos árboles, parterres o curvas tiene menos tiempo útil (del 50 al 60 %), y uno rectangular y despejado, más (del 75 al 85 %). Si la hierba está alta o mojada hay que ir más despacio y vaciar la bolsa más a menudo. Los cortacéspedes con función mulching no tienen que vaciar bolsa, lo que ahorra bastante tiempo en superficies grandes.</p>
""",
        "faq": [
            ("¿Cuánto se tarda en cortar 1.000 m² de césped?", "Con un cortacésped de empuje de 46 cm, alrededor de 1 hora. Con un tractor cortacésped de 100 cm, unos 15-20 minutos."),
            ("¿Qué ancho de corte necesito para mi jardín?", "Como orientación, de 32 a 40 cm para menos de 300 m², de 42 a 46 cm hasta unos 800 m², de 48 a 53 cm hasta unos 1.500 m², y para más superficie suele compensar un tractor cortacésped o un robot."),
        ],
        "relacionadas": ["semillas-cesped", "riego-cesped-minutos-aspersor", "potencia-motosierra-cortacesped", "abono-cesped-dosis"],
    },
    {
        "slug": "horas-tractor-labrar-hectarea",
        "titulo": "¿Cuántas horas de tractor hacen falta para labrar una finca?",
        "titulo_seo": "Horas de tractor por hectárea según el ancho del apero y la velocidad",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula las hectáreas por hora y las horas de tractor para labrar, gradear, sembrar o tratar una finca según el ancho del apero, la velocidad y el gasóleo.",
        "palabras": ["horas de tractor por hectarea", "capacidad de trabajo tractor", "hectareas por hora", "cuanto se tarda en labrar una hectarea", "rendimiento apero ancho velocidad", "consumo gasoil por hectarea"],
        "intro": "Pon la superficie de la finca, el ancho de trabajo del apero, la velocidad a la que trabajas y el porcentaje de tiempo útil (sin contar giros en las cabeceras, llenados ni paradas). Si pones el consumo del tractor, también sale el gasóleo.",
        "campos": [
            {"id": "s", "etiqueta": "Superficie", "valor": 10, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "an", "etiqueta": "Ancho de trabajo del apero", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "vel", "etiqueta": "Velocidad de trabajo", "valor": 6, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "ef", "etiqueta": "Eficiencia (tiempo útil)", "valor": 80, "paso": "any", "min": 1, "max": 100, "unidad": "%",
             "ayuda": "Suele estar entre el 65 y el 90 %: menos en parcelas pequeñas o irregulares y con aperos que hay que llenar."},
            {"id": "c", "etiqueta": "Consumo de gasóleo del tractor (opcional)", "valor": 12, "paso": "any", "min": 0, "unidad": "L/h"},
            {"id": "p", "etiqueta": "Precio del gasóleo (opcional)", "valor": 1.1, "paso": "any", "min": 0, "unidad": "€/L"},
        ],
        "calculo": r"""
if (!(v.s > 0)) return "Pon la superficie en hectáreas.";
if (!(v.an > 0)) return "Pon el ancho de trabajo del apero en metros.";
if (!(v.vel > 0)) return "Pon la velocidad de trabajo.";
if (!(v.ef > 0 && v.ef <= 100)) return "La eficiencia tiene que estar entre 1 y 100 %.";
var teo = v.an * v.vel / 10, ef = teo * v.ef / 100, h = v.s / ef;
var r = [["Horas de trabajo", h, "horas"], ["Hectáreas por hora (efectivas)", ef, "num"], ["Hectáreas por hora (teóricas, sin paradas)", teo, "num"], ["Horas por hectárea", 1 / ef, "horas"]];
if (v.c > 0) { r.push(["Gasóleo total (L)", h * v.c, "num"]); r.push(["Gasóleo por hectárea (L/ha)", v.c / ef, "num"]); if (v.p > 0) { r.push(["Coste del gasóleo", h * v.c * v.p, "eur"]); r.push(["Coste del gasóleo por hectárea", v.c / ef * v.p, "eur"]); } }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La capacidad de trabajo de un tractor con un apero es la superficie que cubre en una hora. La teórica es el ancho de trabajo por la velocidad; la efectiva descuenta el tiempo que se pierde girando en las cabeceras, solapando pasadas, llenando la sembradora o la cuba y en pequeñas paradas:</p>
<code class="formula">ha por hora = ancho (m) × velocidad (km/h) × eficiencia ÷ 10<br>horas = superficie (ha) ÷ ha por hora</code>
<p>Se divide entre 10 porque 1 m × 1 km = 1.000 m² = 0,1 ha. La eficiencia en el campo suele estar entre el 65 y el 90 % según el tipo de apero y la forma y el tamaño de la parcela.</p>
<h2>Ejemplo</h2>
<p>Un cultivador de 3 m a 6 km/h con una eficiencia del 80 %: 3 × 6 × 0,8 ÷ 10 = 1,44 ha por hora. Para 10 ha hacen falta 10 ÷ 1,44 = <strong>6,9 horas</strong>. Si el tractor gasta 12 litros a la hora, son unos 83 litros, 8,3 litros por hectárea.</p>
<h2>Cómo interpretarlo</h2>
<p>Las velocidades de trabajo son muy distintas según la labor: un arado de vertedera o un subsolador van despacio (de 4 a 7 km/h), una grada de discos o un cultivador algo más rápido, y una pulverizadora o una abonadora mucho más (de 8 a 15 km/h). El consumo de gasóleo también sube mucho con las labores profundas; para saber el del tuyo, llena el depósito antes y después de una jornada y divide entre las horas.</p>
""",
        "faq": [
            ("¿Cuánto se tarda en labrar una hectárea?", "Con un apero de 3 m a 6 km/h y un 80 % de eficiencia, unos 42 minutos. Con un arado de vertedera de 3 cuerpos (1,2 m) a 6 km/h, casi 2 horas."),
            ("¿Cuánto gasóleo gasta un tractor por hectárea?", "Depende mucho de la labor: las labores ligeras, como abonar o tratar, gastan pocos litros por hectárea, y las profundas, como arar o subsolar, bastantes más. Divide el consumo por hora entre las hectáreas por hora."),
        ],
        "relacionadas": ["hectareas-metros", "rendimiento-cosecha-hectarea", "densidad-siembra-cultivos", "purin-dosis-hectarea"],
    },
    {
        "slug": "litros-estanque-jardin",
        "titulo": "Calculadora de litros de un estanque de jardín",
        "titulo_seo": "Cuántos litros tiene un estanque de jardín y qué lámina impermeable necesita",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los litros de agua de un estanque de jardín rectangular, redondo u ovalado y las medidas de la lámina impermeable (EPDM o PVC) que hay que comprar.",
        "palabras": ["litros estanque jardin", "cuantos litros tiene mi estanque", "volumen estanque", "medidas lamina estanque", "lamina epdm estanque calcular", "estanque peces litros"],
        "intro": "Elige la forma del estanque y pon el largo, el ancho (o el diámetro) y la profundidad media: si tiene escalones o el fondo es inclinado, usa una media aproximada. Pon también cuánto quieres que sobresalga la lámina por el borde para fijarla.",
        "campos": [
            {"id": "f", "etiqueta": "Forma", "tipo": "opciones", "valor": "rect",
             "opciones": [("rect", "Rectangular"), ("ovalo", "Ovalada"), ("circ", "Redonda")]},
            {"id": "l", "etiqueta": "Largo", "valor": 3, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"f": {"circ": "Diámetro"}}},
            {"id": "a", "etiqueta": "Ancho", "valor": 2, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"f": {"circ": None}}},
            {"id": "p", "etiqueta": "Profundidad media", "valor": 0.8, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "b", "etiqueta": "Margen de lámina en el borde, a cada lado", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
if (!(v.l > 0)) return v.f == "circ" ? "Pon el diámetro del estanque." : "Pon el largo del estanque.";
var a = v.f == "circ" ? v.l : v.a;
if (!(a > 0)) return "Pon el ancho del estanque.";
if (!(v.p > 0)) return "Pon la profundidad media.";
var s = v.f == "rect" ? v.l * a : Math.PI / 4 * v.l * a;
var m3 = s * v.p, b = (v.b > 0 ? v.b : 0) / 100;
var ll = v.l + 2 * v.p + 2 * b, la = a + 2 * v.p + 2 * b;
return [["Litros de agua", m3 * 1000, "num"], ["Volumen (m³)", m3, "num"], ["Superficie del agua (m²)", s, "num"], ["Largo de la lámina (m)", ll, "num"], ["Ancho de la lámina (m)", la, "num"], ["Lámina necesaria (m²)", ll * la, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El volumen es la superficie del agua por la profundidad media. Una forma ovalada se calcula como una elipse y una redonda como un círculo:</p>
<code class="formula">rectangular: largo × ancho × profundidad<br>ovalada o redonda: π ÷ 4 × largo × ancho × profundidad<br>litros = m³ × 1.000</code>
<p>La lámina tiene que cubrir el fondo y subir por las paredes, así que a cada medida se le suma dos veces la profundidad máxima y el margen que queda enterrado o bajo las piedras del borde:</p>
<code class="formula">largo de lámina = largo + 2 × profundidad + 2 × margen</code>
<h2>Ejemplo</h2>
<p>Un estanque rectangular de 3 × 2 m y 0,8 m de profundidad media tiene 3 × 2 × 0,8 = 4,8 m³, <strong>4.800 litros</strong>. Con 30 cm de margen, la lámina debe medir 5,2 × 4,2 m, unos 21,8 m².</p>
<h2>Cómo interpretarlo</h2>
<p>Con los litros puedes elegir la bomba y el filtro (suelen recomendarse para mover todo el volumen cada una o dos horas si hay peces) y calcular la dosis de los tratamientos para el agua. Si el fondo tiene escalones o zonas más hondas, en la lámina usa la profundidad máxima y no la media, y compra un poco de más: es mejor recortar que quedarse corto.</p>
""",
        "faq": [
            ("¿Cómo sé cuántos litros tiene mi estanque?", "Multiplica la superficie por la profundidad media en metros y por 1.000. Otra forma es leer el contador del agua antes y después de llenarlo."),
            ("¿Qué tamaño de lámina necesito para mi estanque?", "Largo y ancho más dos veces la profundidad máxima y unos 30 cm de margen por cada lado para fijarla al borde."),
            ("¿Cuánta profundidad necesita un estanque con peces?", "Como orientación, al menos 60 a 80 cm en alguna zona para que los peces resistan el calor del verano y las heladas del invierno."),
        ],
        "relacionadas": ["estanque-bomba-caudal", "litros-piscina", "deposito-agua-lluvia", "metros-cubicos-litros"],
    },
    {
        "slug": "numero-aspersores-jardin",
        "titulo": "Calculadora de cuántos aspersores necesito",
        "titulo_seo": "Cuántos aspersores necesito para regar el jardín y en cuántos sectores dividirlo",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos aspersores hacen falta para regar un césped rectangular según su alcance, cuántos van en esquinas y bordes, el caudal y los sectores de riego.",
        "palabras": ["cuantos aspersores necesito", "distancia entre aspersores", "calcular aspersores jardin", "aspersores cesped cuantos poner", "sectores de riego aspersores", "aspersores cabeza a cabeza"],
        "intro": "Pon el largo y el ancho de la zona de césped, el alcance (radio) de los aspersores que vas a usar y el caudal de uno girando el círculo completo, que viene en la ficha. Si sabes cuántos litros por minuto da tu toma de agua, la calculadora te dice en cuántos sectores dividir el riego.",
        "campos": [
            {"id": "l", "etiqueta": "Largo de la zona", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho de la zona", "valor": 8, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "r", "etiqueta": "Alcance (radio) del aspersor", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "q", "etiqueta": "Caudal de un aspersor a 360°", "valor": 10, "paso": "any", "min": 0, "unidad": "L/min"},
            {"id": "qd", "etiqueta": "Caudal disponible en la toma de agua (opcional)", "valor": 30, "paso": "any", "min": 0, "unidad": "L/min"},
        ],
        "calculo": r"""
if (!(v.l > 0) || !(v.a > 0)) return "Pon el largo y el ancho de la zona.";
if (!(v.r > 0)) return "Pon el alcance del aspersor.";
var nl = Math.ceil(v.l / v.r - 1e-9) + 1, na = Math.ceil(v.a / v.r - 1e-9) + 1;
var tot = nl * na, esq = 4, bor = 2 * (nl - 2) + 2 * (na - 2), inn = (nl - 2) * (na - 2);
var eq = esq / 4 + bor / 2 + inn;
var r = [["Aspersores en total", tot, "int"], ["En las esquinas (giro de 90°)", esq, "int"], ["En los bordes (giro de 180°)", bor, "int"], ["En el interior (giro de 360°)", inn, "int"], ["Separación a lo largo (m)", v.l / (nl - 1), "num"], ["Separación a lo ancho (m)", v.a / (na - 1), "num"]];
if (v.q > 0) {
  r.push(["Caudal total si riegan a la vez (L/min)", eq * v.q, "num"]);
  if (v.qd > 0) r.push(["Sectores de riego necesarios", Math.ceil(eq * v.q / v.qd - 1e-9), "int"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para que el riego sea uniforme, los aspersores se colocan «cabeza a cabeza»: cada uno llega hasta el siguiente, así que la separación no puede ser mayor que el alcance. En un rectángulo se ponen en cuadrícula, con uno en cada esquina:</p>
<code class="formula">aspersores a lo largo = redondeo hacia arriba (largo ÷ alcance) + 1<br>total = aspersores a lo largo × aspersores a lo ancho</code>
<p>Los de las esquinas riegan un cuarto de círculo, los de los bordes medio y los del interior el círculo completo. Con aspersores de precipitación compensada, el caudal es proporcional al ángulo que riegan: un aspersor a 90° gasta la cuarta parte que uno a 360°.</p>
<h2>Ejemplo</h2>
<p>Un césped de 10 × 8 m con aspersores de 4 m de alcance necesita 4 × 3 = <strong>12 aspersores</strong>: 4 en las esquinas, 6 en los bordes y 2 en el interior. Equivalen a 6 círculos completos, 60 L/min con 10 L/min cada uno. Si la toma da 30 L/min, hay que dividir el riego en 2 sectores.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el viento sopla a menudo, reduce la separación a un 50 o 60 % del alcance. El caudal y el alcance dependen de la presión: compruébalos en la tabla del fabricante para la presión de tu instalación. No mezcles en el mismo sector aspersores y difusores, ni zonas de sol y de sombra, porque necesitan tiempos de riego distintos.</p>
""",
        "faq": [
            ("¿A qué distancia se ponen los aspersores?", "A una distancia igual a su alcance (riego cabeza a cabeza), para que cada aspersor moje hasta el siguiente y no queden zonas secas."),
            ("¿Cuántos aspersores puedo poner en un sector?", "Los que sumen menos caudal que el que da la toma de agua a la presión de trabajo. Mide el caudal llenando un cubo de volumen conocido y cronometrando."),
            ("¿Por qué los aspersores de las esquinas gastan menos?", "Porque solo riegan un cuarto de círculo. Si las boquillas están bien elegidas, echan la cuarta parte de agua y la lluvia es igual en todo el césped."),
        ],
        "relacionadas": ["riego-cesped-minutos-aspersor", "pluviometria-aspersion", "riego-jardin-litros", "presion-riego-deposito-elevado"],
    },
    {
        "slug": "presion-riego-deposito-elevado",
        "titulo": "Calculadora de presión del agua según la altura del depósito",
        "titulo_seo": "Presión del agua por gravedad según la altura del depósito: bar para el riego",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula la presión en bar que da un depósito de agua elevado según su altura, o qué altura necesitas para regar por gravedad con goteo.",
        "palabras": ["presion deposito elevado", "cuantos bar da un deposito a 5 metros", "riego por gravedad presion", "altura deposito para goteo", "metros columna de agua a bar", "presion por altura de agua"],
        "intro": "Pon la diferencia de altura entre el nivel del agua del depósito y el punto donde la usas (el gotero o el grifo), o elige calcular la altura que necesitas para una presión. El resultado es la presión estática, con el agua parada.",
        "campos": [
            {"id": "que", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "presion",
             "opciones": [("presion", "La presión que da el depósito"), ("altura", "La altura que necesito")]},
            {"id": "h", "etiqueta": "Altura del agua sobre el punto de uso", "valor": 5, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"que": {"altura": None}}},
            {"id": "p", "etiqueta": "Presión que necesito", "valor": 1, "paso": "any", "min": 0, "unidad": "bar",
             "segun": {"que": {"presion": None}}},
        ],
        "calculo": r"""
var k = 1000 * 9.81 / 100000;
if (v.que == "altura") {
  if (!(v.p > 0)) return "Pon la presión que necesitas en bar.";
  var h = v.p / k;
  return [["Altura necesaria (m)", h, "num"], ["Presión (bar)", v.p, "num"], ["Presión (kPa)", v.p * 100, "num"]];
}
if (!(v.h > 0)) return "Pon la altura del agua en metros.";
var b = v.h * k;
return [["Presión (bar)", b, "num"], ["Presión (kPa)", b * 100, "num"], ["Presión (psi)", b * 14.5038, "num"], ["Metros de columna de agua", v.h, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El peso del agua que hay por encima de un punto crea una presión que solo depende de la altura, no de la forma ni del tamaño del depósito:</p>
<code class="formula">presión (Pa) = densidad × g × altura = 1.000 × 9,81 × h<br>presión (bar) ≈ 0,0981 × h, unos 0,1 bar por cada metro</code>
<p>Se mide la altura desde la superficie del agua dentro del depósito, así que la presión baja a medida que se vacía.</p>
<h2>Ejemplo</h2>
<p>Un depósito con el agua a 5 m por encima de los goteros da 5 × 0,0981 = <strong>0,49 bar</strong>. Para tener 1 bar hacen falta unos 10,2 m de altura.</p>
<h2>Cómo interpretarlo</h2>
<p>Es la presión estática: cuando el agua circula se pierde algo de presión por el rozamiento en tuberías, filtros y codos, más cuanto más largas y estrechas son. Muchos goteros autocompensantes necesitan como mínimo entre 0,5 y 1 bar para funcionar bien (mira la ficha del tuyo); con menos presión, usa goteros normales o cintas de exudación pensadas para baja presión, o una pequeña bomba.</p>
""",
        "faq": [
            ("¿Cuántos bar da un depósito a 2 metros de altura?", "Unos 0,2 bar: cada metro de altura de agua da aproximadamente 0,1 bar."),
            ("¿Influye el tamaño del depósito en la presión?", "No. La presión depende solo de la altura del agua; el tamaño decide cuánto tiempo puedes regar."),
            ("¿Se puede regar por goteo con un depósito elevado?", "Sí, si la altura da la presión que piden los goteros. Con 1 a 2 m conviene usar goteros o cintas de baja presión."),
        ],
        "relacionadas": ["presion-hidrostatica", "caudal-bomba-riego-altura", "goteo-tiempo-riego", "deposito-agua-lluvia"],
    },
    {
        "slug": "semillas-pradera-mezcla",
        "titulo": "Calculadora de semillas para una pradera con mezcla de especies",
        "titulo_seo": "Kilos de semilla de cada especie para sembrar una pradera o un prado",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de cada semilla necesitas para sembrar una pradera o un prado con una mezcla de especies, según la superficie y la dosis.",
        "palabras": ["semillas pradera mezcla", "kilos semilla pradera hectarea", "dosis siembra pradera", "mezcla raigras trebol", "sembrar prado cuanta semilla", "semilla pasto por hectarea"],
        "intro": "Pon la superficie, la dosis total de semilla por hectárea y qué porcentaje de la mezcla es cada especie (en peso). Te decimos los kilos de cada una y el total con un margen para pérdidas.",
        "campos": [
            {"id": "s", "etiqueta": "Superficie a sembrar", "valor": 2, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la superficie", "tipo": "opciones", "valor": "ha", "opciones": [("ha", "Hectáreas"), ("m2", "Metros cuadrados"), ("fan", "Fanegas (6.440 m²)")]},
            {"id": "dosis", "etiqueta": "Dosis total de semilla", "valor": 30, "paso": "any", "min": 0, "unidad": "kg/ha", "ayuda": "La que indica el saco o el técnico para la mezcla entera."},
            {"id": "p1", "etiqueta": "Porcentaje de la especie principal (por ejemplo, raigrás)", "valor": 60, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "p2", "etiqueta": "Porcentaje de la segunda especie (por ejemplo, dactilo o festuca)", "valor": 30, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "p3", "etiqueta": "Porcentaje de la tercera especie (por ejemplo, trébol)", "valor": 10, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "extra", "etiqueta": "Semilla de más por pérdidas", "valor": 10, "paso": "any", "min": 0, "max": 100, "unidad": "%", "ayuda": "Para pájaros, mala germinación o tierra poco preparada."},
        ],
        "calculo": r"""
if (!(v.s > 0)) return "Pon la superficie a sembrar.";
if (!(v.dosis > 0)) return "Pon la dosis de semilla por hectárea.";
var p1 = v.p1 > 0 ? v.p1 : 0, p2 = v.p2 > 0 ? v.p2 : 0, p3 = v.p3 > 0 ? v.p3 : 0, suma = p1 + p2 + p3;
if (suma > 100.001) return "Los porcentajes suman " + suma + " %: no pueden pasar del 100 %.";
var ha = v.u === "m2" ? v.s / 10000 : (v.u === "fan" ? v.s * 0.644 : v.s);
var tot = ha * v.dosis * (1 + (v.extra > 0 ? v.extra : 0) / 100), p4 = 100 - suma;
var r = [["Semilla total", tot, "num"], ["Kilos de la especie principal", tot * p1 / 100, "num"], ["Kilos de la segunda especie", tot * p2 / 100, "num"], ["Kilos de la tercera especie", tot * p3 / 100, "num"]];
if (p4 > 0.001) r.push(["Kilos del resto de la mezcla (" + Math.round(p4 * 10) / 10 + " %)", tot * p4 / 100, "num"]);
r.push(["Gramos por metro cuadrado", tot * 1000 / (ha * 10000), "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula la semilla total de la mezcla y luego se reparte según el porcentaje en peso de cada especie:</p>
<code class="formula">semilla total (kg) = hectáreas × dosis (kg/ha) × (1 + margen)<br>kilos de una especie = semilla total × su porcentaje</code>
<p>Una hectárea son 10.000 m². Si los porcentajes no llegan al 100 %, lo que falta se muestra como «resto de la mezcla».</p>
<h2>Ejemplo</h2>
<p>Para 2 ha a 30 kg/ha con un 10 % de margen hacen falta 2 × 30 × 1,10 = <strong>66 kg</strong>. Con una mezcla de 60 % de raigrás, 30 % de dactilo y 10 % de trébol son 39,6 kg, 19,8 kg y 6,6 kg. Salen 3,3 g por metro cuadrado.</p>
<h2>Cómo interpretarlo</h2>
<p>La dosis depende de las especies, del tamaño de la semilla y del uso (siega o pastoreo): las semillas pequeñas, como el trébol, se siembran a pocos kilos por hectárea, y las gramíneas, a bastantes más. Usa siempre la dosis que indica el proveedor o el técnico de tu zona; esta calculadora solo hace el reparto. Si siembras a voleo, en lugar de con sembradora, suele hacer falta más margen.</p>
""",
        "faq": [
            ("¿Los porcentajes de la mezcla son en peso o en número de semillas?", "En las etiquetas de las mezclas comerciales suelen ir en peso, y así los usa la calculadora. Una semilla de trébol pesa mucho menos que una de raigrás, así que un 10 % en peso son muchas semillas."),
            ("¿Qué margen de semilla pongo?", "Con la tierra bien preparada y sembradora, un 5 o 10 % basta. A voleo, en terreno irregular o con muchos pájaros, mejor un 15 o 20 %."),
            ("¿Cómo mezclo las semillas?", "Mezcla bien las especies antes de sembrar, o siembra por separado las de tamaño muy distinto, porque las pequeñas se van al fondo de la tolva."),
        ],
        "relacionadas": ["semillas-cesped", "densidad-siembra-cultivos", "germinacion-semillas-siembra", "abono-cesped-dosis"],
    },
    {
        "slug": "cesped-artificial-rollos-arena",
        "titulo": "Calculadora de césped artificial: rollos, juntas y arena",
        "titulo_seo": "Cuántos metros de césped artificial, banda de unión y arena de sílice necesito",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los metros de césped artificial que hay que comprar según el ancho del rollo, los metros de banda de unión y los sacos de arena de relleno.",
        "palabras": ["cuanto cesped artificial necesito", "cesped artificial rollos medidas", "arena silice cesped artificial kilos", "banda de union cesped artificial", "cesped artificial 2 o 4 metros", "calcular cesped artificial"],
        "intro": "Mide el largo y el ancho de la zona (si es irregular, la del rectángulo que la contiene). El césped se vende en rollos de 2 o 4 metros de ancho y cortado al largo que pidas. La calculadora prueba las dos orientaciones y elige la que desperdicia menos.",
        "campos": [
            {"id": "l", "etiqueta": "Largo de la zona", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho de la zona", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "r", "etiqueta": "Ancho del rollo", "tipo": "opciones", "valor": "4", "opciones": [("4", "4 metros"), ("2", "2 metros")]},
            {"id": "k", "etiqueta": "Arena de relleno que pide el fabricante", "valor": 6, "paso": "any", "min": 0, "unidad": "kg/m²"},
            {"id": "s", "etiqueta": "Peso del saco de arena", "valor": 25, "paso": "any", "min": 1, "unidad": "kg"},
        ],
        "calculo": r"""
var l = +v.l, a = +v.a, r = +v.r || 4, k = +v.k || 0, s = +v.s || 25, m = 0.1;
if (!(l > 0) || !(a > 0)) return "Escribe el largo y el ancho de la zona.";
if (k < 0) return "La arena por m² no puede ser negativa.";
var op = function (L, A) { var n = Math.ceil(A / r - 1e-9); return { n: n, L: L, A: A, m2: n * r * (L + m) }; };
var o1 = op(l, a), o2 = op(a, l), o = o2.m2 < o1.m2 ? o2 : o1, sup = l * a;
return [["Césped que hay que comprar (m²)", o.m2, "num"], ["Tiras de " + r + " m de ancho", o.n + " tiras de " + (o.L + m).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m de largo", "texto"],
        ["Superficie de la zona (m²)", sup, "num"], ["Sobrante (m²)", o.m2 - sup, "num"], ["Banda de unión (m)", (o.n - 1) * o.L, "num"],
        ["Arena de relleno (kg)", sup * k, "num"], ["Sacos de arena", Math.ceil(sup * k / s - 1e-9), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El césped se coloca en tiras del ancho del rollo, todas con el pelo en la misma dirección. Se necesitan tantas tiras como quepan en el ancho de la zona, redondeando hacia arriba, y cada una se corta 10 cm más larga para poder ajustarla a los bordes:</p>
<code class="formula">tiras = ancho de la zona ÷ ancho del rollo (hacia arriba)<br>m² a comprar = tiras × ancho del rollo × (largo + 0,10 m)<br>banda de unión = (tiras − 1) × largo · arena = superficie × kg/m²</code>
<p>Se prueban las dos orientaciones (tiras a lo largo o a lo ancho) y se elige la que necesita menos césped.</p>
<h2>Ejemplo</h2>
<p>Una zona de 6 × 5 m con rollo de 4 m: con las tiras a lo largo hacen falta 2 tiras de 6,10 m, que son 48,8 m²; a lo ancho, también 2 tiras, pero de 5,10 m, que son <strong>40,8 m²</strong>. Se elige esa: queda 1 junta de 5 m de banda de unión, y con 6 kg/m² de arena, 180 kg, es decir, 8 sacos de 25 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>La arena que lleva cada césped depende de la altura del pelo y del modelo; mira la ficha técnica (en céspedes decorativos suele estar entre 4 y 10 kg/m², y en los deportivos es mucho más). En zonas irregulares compra para el rectángulo que la contiene y recorta. Para pegar las juntas necesitarás también adhesivo de poliuretano para la banda; el fabricante indica cuánto rinde cada bote.</p>
""",
        "faq": [
            ("¿Qué ancho de rollo me conviene?", "El que deje menos sobrante. El de 4 m tiene menos juntas, pero en zonas estrechas el de 2 m puede desperdiciar menos."),
            ("¿Hace falta arena en el césped artificial?", "En la mayoría de modelos sí: lo mantiene en su sitio, ayuda a que el pelo quede de pie y lo protege del sol. Algunos céspedes decorativos se ponen sin relleno."),
            ("¿Las tiras tienen que ir en la misma dirección?", "Sí. Si el pelo de dos tiras va en sentidos distintos, la junta se nota mucho."),
        ],
        "relacionadas": ["tepe-cesped-rollos", "semillas-cesped", "tierra-nivelar-terreno"],
    },
    {
        "slug": "tiempo-llenar-deposito-manguera",
        "titulo": "Cuánto tarda en llenarse un depósito con una manguera",
        "titulo_seo": "Tiempo para llenar un depósito, una piscina o un bidón con una manguera según el caudal",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuánto tarda en llenarse un depósito, una piscina o un bidón con una manguera, midiendo el caudal con un cubo o con los litros por minuto.",
        "palabras": ["cuanto tarda en llenarse una piscina con manguera", "tiempo llenar deposito agua", "caudal manguera litros por minuto", "llenar bidon 1000 litros tiempo", "medir caudal con un cubo", "tiempo de llenado deposito"],
        "intro": "Para saber el caudal de tu manguera, cronometra cuánto tarda en llenar un cubo o una garrafa de capacidad conocida. Si ya sabes los litros por minuto, elige esa opción.",
        "campos": [
            {"id": "vol", "etiqueta": "Capacidad que hay que llenar", "valor": 1000, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la capacidad", "tipo": "opciones", "valor": "l", "opciones": [("l", "Litros"), ("m3", "Metros cúbicos (m³)")]},
            {"id": "modo", "etiqueta": "Cómo sabes el caudal", "tipo": "opciones", "valor": "cubo", "opciones": [("cubo", "He cronometrado un cubo o una garrafa"), ("lpm", "Sé los litros por minuto")]},
            {"id": "c", "etiqueta": "Litros del cubo", "valor": 10, "paso": "any", "min": 0, "segun": {"modo": {"cubo": "Litros del cubo", "lpm": "Caudal en litros por minuto"}}},
            {"id": "t", "etiqueta": "Segundos que tarda en llenarse el cubo", "valor": 40, "paso": "any", "min": 0, "segun": {"modo": {"cubo": "Segundos que tarda en llenarse el cubo", "lpm": None}}},
        ],
        "calculo": r"""
var vol = (+v.vol || 0) * (v.u === "m3" ? 1000 : 1), c = +v.c, t = +v.t, q;
if (!(vol > 0)) return "Escribe la capacidad que quieres llenar.";
if (v.modo === "lpm") q = c; else { if (!(t > 0)) return "Escribe los segundos que tarda en llenarse el cubo."; q = c / t * 60; }
if (!(q > 0)) return "El caudal tiene que ser mayor que cero.";
var min = vol / q, h = Math.floor(min / 60), mm = Math.round(min - h * 60);
if (mm === 60) { h++; mm = 0; }
return [["Tiempo de llenado", (h ? h + " h " : "") + mm + " min", "texto"], ["En horas", min / 60, "num"], ["Caudal (litros por minuto)", q, "num"], ["Caudal (m³ por hora)", q * 60 / 1000, "num"], ["Litros en una hora", q * 60, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El caudal es la cantidad de agua que sale por minuto. Si un cubo de 10 litros tarda 40 segundos en llenarse, salen 10 ÷ 40 × 60 = 15 litros por minuto. El tiempo de llenado es la capacidad dividida entre ese caudal:</p>
<code class="formula">caudal (L/min) = litros del cubo ÷ segundos × 60<br>tiempo (min) = capacidad en litros ÷ caudal</code>
<h2>Ejemplo</h2>
<p>Un depósito de 1.000 litros con una manguera de 15 L/min tarda 1.000 ÷ 15 ≈ 67 minutos, es decir, <strong>1 h 7 min</strong>. Una piscina de 30 m³ (30.000 litros) con el mismo caudal tardaría unas 33 horas.</p>
<h2>Cómo interpretarlo</h2>
<p>Una manguera doméstica de 1/2" o 5/8" con buena presión suele dar entre 10 y 25 litros por minuto, pero baja si la manguera es muy larga, si abres otros grifos a la vez o si llenas un depósito más alto que el grifo. Mide el caudal con el grifo abierto igual que lo tendrás al llenar. Si llenas una piscina grande, pregunta antes a tu ayuntamiento o compañía de aguas: en algunos sitios hay restricciones o se puede pedir una cisterna.</p>
""",
        "faq": [
            ("¿Cuántos litros por minuto da una manguera?", "Una manguera de jardín normal da entre 10 y 25 litros por minuto según la presión, el diámetro y el largo. Lo mejor es medirlo con un cubo."),
            ("¿Cuánto se tarda en llenar un depósito de 1.000 litros?", "Con 15 litros por minuto, algo más de una hora. Con 10 litros por minuto, 1 h 40 min."),
            ("¿Cómo mido el caudal sin cubo graduado?", "Usa una garrafa de 5 u 8 litros o un cubo de fregar de 10 litros, cronometra desde que abres el grifo hasta que se llena y repite un par de veces."),
        ],
        "relacionadas": ["deposito-agua-lluvia", "litros-deposito-cilindrico-horizontal", "litros-estanque-jardin", "pozo-agua-litros"],
    },
    {
        "slug": "coste-agua-riego-jardin",
        "titulo": "Cuánto cuesta regar el jardín o el huerto",
        "titulo_seo": "Coste del agua de riego del jardín o el huerto al mes y en toda la temporada",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos metros cúbicos de agua gastas regando el jardín o el huerto y cuánto cuestan al mes y en toda la temporada según el precio del m³.",
        "palabras": ["cuanto cuesta regar el jardin", "coste agua riego", "gasto agua jardin al mes", "precio regar cesped", "cuanta agua gasto regando", "coste riego huerto"],
        "intro": "Pon la superficie que riegas y los litros por metro cuadrado de cada riego, o los litros de cada riego si ya los sabes. El precio del m³ sale de tu factura del agua: divide el importe que depende del consumo entre los m³ facturados.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué sabes", "tipo": "opciones", "valor": "sup", "opciones": [("sup", "La superficie y los litros por m²"), ("lit", "Los litros de cada riego")]},
            {"id": "s", "etiqueta": "Superficie que riegas", "valor": 100, "paso": "any", "min": 0, "unidad": "m²", "segun": {"modo": {"sup": "Superficie que riegas (m²)", "lit": "Litros de cada riego"}}},
            {"id": "lm", "etiqueta": "Litros por m² en cada riego", "valor": 5, "paso": "any", "min": 0, "segun": {"modo": {"sup": "Litros por m² en cada riego", "lit": None}}},
            {"id": "f", "etiqueta": "Riegos por semana", "valor": 4, "paso": "any", "min": 0},
            {"id": "m", "etiqueta": "Meses de riego al año", "valor": 6, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio del agua", "valor": 2, "paso": "any", "min": 0, "unidad": "€/m³"},
        ],
        "calculo": r"""
var s = +v.s, f = +v.f, m = +v.m, p = +v.p, L;
if (!(s > 0)) return v.modo === "lit" ? "Escribe los litros de cada riego." : "Escribe la superficie que riegas.";
L = v.modo === "lit" ? s : s * (+v.lm || 0);
if (!(L > 0)) return "Escribe los litros por m² de cada riego.";
if (!(f > 0) || !(m > 0)) return "Pon los riegos por semana y los meses de riego.";
if (!(p >= 0)) return "Escribe el precio del agua.";
var sem = L * f, mes = sem * 52 / 12 / 1000, tem = mes * m;
return [["Coste al mes", mes * p, "eur"], ["Coste de la temporada", tem * p, "eur"], ["Litros por riego", L, "num"], ["Litros por semana", sem, "num"], ["Agua al mes (m³)", mes, "num"], ["Agua en la temporada (m³)", tem, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se saca el agua de cada riego y después se multiplica por los riegos de un mes. Un mes tiene de media 52 ÷ 12 ≈ 4,33 semanas, y 1 m³ son 1.000 litros:</p>
<code class="formula">litros por riego = superficie × litros por m²<br>m³ al mes = litros por riego × riegos por semana × 4,33 ÷ 1.000<br>coste = m³ × precio del m³</code>
<h2>Ejemplo</h2>
<p>Un césped de 100 m² regado con 5 L/m² cuatro veces por semana gasta 2.000 litros a la semana, unos <strong>8,7 m³ al mes</strong>. A 2 €/m³ son unos 17 € al mes, y en una temporada de 6 meses, unos 104 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El precio del agua cambia mucho de un municipio a otro y casi siempre va por tramos: cuanto más gastas en el periodo, más caro es el m³, así que el riego puede hacer que pases a un tramo más caro. Mira tu factura para saber los precios de cada tramo. El alcantarillado y la depuración también suelen cobrarse por m³, aunque el agua de riego no vaya al desagüe. Para gastar menos, riega a primera hora o al anochecer, usa goteo en el huerto y aprovecha el agua de lluvia.</p>
""",
        "faq": [
            ("¿Cuánta agua necesita un césped?", "En verano, en zonas cálidas, entre 4 y 7 litros por m² al día. Mejor riegos más espaciados y abundantes que poca agua cada día."),
            ("¿Dónde veo el precio del m³ de agua?", "En la factura del agua: suele haber una cuota fija y un precio por m³ para cada tramo de consumo, más el alcantarillado y la depuración."),
            ("¿Sale más barato regar con agua de pozo?", "Normalmente sí, aunque hay que contar la electricidad de la bomba y tener el pozo legalizado en la confederación hidrográfica."),
        ],
        "relacionadas": ["riego-jardin-litros", "consumo-agua-casa", "riego-cesped-minutos-aspersor", "deposito-agua-lluvia"],
    },
    {
        "slug": "plantas-tapizantes-por-m2",
        "titulo": "Cuántas plantas caben en un parterre",
        "titulo_seo": "Cuántas plantas tapizantes, vivaces o de flor por m² según la distancia de plantación",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas plantas tapizantes, vivaces o arbustos bajos necesitas para cubrir un parterre según la distancia entre plantas, en cuadrícula o al tresbolillo.",
        "palabras": ["cuantas plantas por metro cuadrado", "plantas tapizantes por m2", "distancia de plantacion vivaces", "cuantas plantas para un parterre", "plantar al tresbolillo cuantas", "plantas de flor por m2"],
        "intro": "Pon la superficie del parterre y la distancia a la que se plantan (la indica la etiqueta o el vivero). Al tresbolillo, en triángulo, caben algo más de plantas y el parterre se cubre antes.",
        "campos": [
            {"id": "a", "etiqueta": "Superficie del parterre", "valor": 10, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "d", "etiqueta": "Distancia entre plantas", "valor": 30, "paso": "any", "min": 1, "unidad": "cm"},
            {"id": "t", "etiqueta": "Cómo las vas a plantar", "tipo": "opciones", "valor": "tb", "opciones": [("tb", "Al tresbolillo (en triángulo)"), ("cu", "En cuadrícula (filas y columnas)")]},
            {"id": "x", "etiqueta": "Margen para reponer marras", "valor": 5, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var a = +v.a, d = (+v.d || 0) / 100, x = +v.x || 0;
if (!(a > 0)) return "Escribe la superficie del parterre.";
if (!(d > 0)) return "Escribe la distancia entre plantas.";
var porm2 = 1 / (d * d * (v.t === "cu" ? 1 : 0.8660254)), n = porm2 * a;
return [["Plantas necesarias", Math.ceil(n * (1 + x / 100) - 1e-9), "int"], ["Plantas por m²", porm2, "num"], ["Plantas sin margen", Math.ceil(n - 1e-9), "int"], ["Superficie que ocupa cada planta (m²)", 1 / porm2, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En cuadrícula, cada planta ocupa un cuadrado de lado igual a la distancia de plantación. Al tresbolillo, las filas se desplazan media distancia y cada planta ocupa un rombo algo más pequeño, de 0,866 veces el cuadrado:</p>
<code class="formula">cuadrícula: plantas por m² = 1 ÷ d² · tresbolillo: plantas por m² = 1 ÷ (d² × 0,866)<br>(d en metros)</code>
<h2>Ejemplo</h2>
<p>A 30 cm en cuadrícula caben 1 ÷ 0,09 ≈ 11,1 plantas por m²; al tresbolillo, unas 12,8. Para un parterre de 10 m² al tresbolillo hacen falta 129 plantas, y con un 5 % de margen, <strong>135</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Como orientación, las tapizantes rastreras se plantan a 20-30 cm, las vivaces medianas a 30-50 cm y los arbustos bajos a 60-100 cm; usa la distancia que indique la etiqueta de tu planta. Si plantas más juntas, el parterre se cierra antes pero tendrás que aclarar en unos años. El margen sirve para reponer las plantas que no agarren. Pon un acolchado entre las plantas mientras crecen para frenar las malas hierbas.</p>
""",
        "faq": [
            ("¿Cuántas plantas tapizantes por metro cuadrado?", "Entre 9 y 16, según la especie: unas 11 a 30 cm de distancia en cuadrícula y unas 13 al tresbolillo."),
            ("¿Qué es plantar al tresbolillo?", "Plantar en filas desplazadas, de modo que cada planta queda frente al hueco de la fila de al lado y forma triángulos. Cubre mejor el suelo."),
            ("¿Qué distancia pongo si la etiqueta da un ancho?", "Si la etiqueta dice que la planta mide 40 cm de ancho de adulta, plántala a unos 40 cm para que se toquen al crecer."),
        ],
        "relacionadas": ["marco-plantacion", "plantas-seto-metro", "acolchado-mulching-volumen", "tierra-macetas-litros"],
    },
{
        "slug": "macetas-tierra-sacos-balcon",
        "titulo": "Cuántos sacos de sustrato necesito para las jardineras del balcón",
        "titulo_seo": "Sacos de sustrato para llenar varias jardineras del balcón o la terraza",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los litros de sustrato y los sacos que necesitas para llenar varias jardineras rectangulares del balcón, con la capa de drenaje de arlita.",
        "palabras": ["cuantos sacos de sustrato necesito", "sustrato para jardineras", "litros tierra jardinera balcon", "cuanta tierra para jardineras", "sacos de tierra terraza", "arlita drenaje jardinera"],
        "intro": "Pon cuántas jardineras iguales tienes y sus medidas por dentro. Si pones arlita o grava en el fondo, indica el grosor de la capa: esa parte no se llena de sustrato.",
        "campos": [
            {"id": "n", "etiqueta": "Número de jardineras iguales", "valor": 4, "paso": 1, "min": 1},
            {"id": "l", "etiqueta": "Largo de cada jardinera (por dentro)", "valor": 80, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "a", "etiqueta": "Ancho (por dentro)", "valor": 20, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h", "etiqueta": "Alto (por dentro)", "valor": 18, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "d", "etiqueta": "Capa de drenaje en el fondo", "valor": 3, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "b", "etiqueta": "Borde que dejas sin llenar", "valor": 2, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "s", "etiqueta": "Litros de cada saco de sustrato", "valor": 50, "paso": "any", "min": 1, "unidad": "L"},
            {"id": "c", "etiqueta": "Margen por asentamiento", "valor": 10, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var n = Math.round(+v.n), l = +v.l, a = +v.a, h = +v.h, d = +v.d || 0, b = +v.b || 0, s = +v.s, c = +v.c || 0;
if (!(n >= 1)) return "Pon cuántas jardineras tienes.";
if (!(l > 0 && a > 0 && h > 0)) return "Pon el largo, el ancho y el alto de las jardineras.";
if (!(s > 0)) return "Pon los litros que trae cada saco.";
var hs = h - d - b;
if (!(hs > 0)) return "La capa de drenaje y el borde no pueden ocupar toda la altura.";
var lit1 = l * a * hs / 1000, tot = lit1 * n, conm = tot * (1 + c / 100), dren = l * a * d / 1000 * n;
var res = [["Sacos de sustrato", Math.ceil(conm / s - 1e-9), "int"], ["Litros de sustrato (con margen)", conm, "num"], ["Litros por jardinera", lit1, "num"], ["Litros de sustrato sin margen", tot, "num"]];
if (d > 0) res.push(["Litros de arlita o grava para el drenaje", dren, "num"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada jardinera rectangular es un prisma: se multiplica el largo por el ancho y por la altura que se llena de sustrato, que es el alto total menos la capa de drenaje y el borde que se deja libre para regar. Como 1.000 cm³ son 1 litro:</p>
<code class="formula">litros por jardinera = largo × ancho × (alto − drenaje − borde) ÷ 1.000<br>sacos = litros × jardineras × (1 + margen) ÷ litros del saco</code>
<p>El margen cubre el asentamiento: el sustrato del saco viene suelto y al regarlo se compacta, así que hace falta algo más de lo que da el volumen.</p>
<h2>Ejemplo</h2>
<p>Cuatro jardineras de 80 × 20 × 18 cm, con 3 cm de arlita y 2 cm de borde, llevan 80 × 20 × 13 ÷ 1.000 = 20,8 litros cada una, 83,2 litros en total. Con un 10 % de margen son 91,5 litros: <strong>2 sacos de 50 litros</strong>. Para el drenaje necesitas unos 19 litros de arlita.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la jardinera es más estrecha abajo que arriba, mide el ancho a media altura para no pasarte. Las jardineras que tienen agujeros en el fondo y un plato debajo no necesitan capa de drenaje; muchos jardineros hoy prefieren llenarlas solo de sustrato. Lo que sobre del saco se guarda bien cerrado y sirve para trasplantes.</p>
""",
        "faq": [
            ("¿Cuántos litros lleva una jardinera de 60 cm?", "Una jardinera estándar de 60 × 20 × 18 cm lleva unos 15 a 18 litros de sustrato, según el borde y el drenaje que dejes."),
            ("¿Hace falta poner arlita en el fondo?", "No es imprescindible si la jardinera tiene buenos agujeros de drenaje. Sí ayuda en jardineras sin agujeros o en balcones donde llueve mucho."),
            ("¿Por qué me falta sustrato si he comprado los litros exactos?", "Porque el sustrato del saco está esponjado y al regarlo baja. Por eso conviene comprar entre un 10 % y un 20 % más."),
        ],
        "relacionadas": ["tierra-macetas-litros", "mezcla-sustrato-semilleros", "riego-macetas-frecuencia", "tierra-bancal-elevado"],
    },
    {
        "slug": "semillas-huerto-sobres",
        "titulo": "Cuántas semillas o sobres comprar para el huerto",
        "titulo_seo": "Cuántos sobres o gramos de semillas comprar para sembrar el huerto según el marco",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas semillas, gramos y sobres necesitas para sembrar una superficie del huerto según la distancia entre líneas y plantas y la germinación.",
        "palabras": ["cuantas semillas necesito huerto", "cuantos sobres de semillas comprar", "gramos de semillas por metro cuadrado", "semillas por gramo lechuga", "siembra huerto cantidad semillas", "cuantas semillas por golpe"],
        "intro": "Pon la superficie que vas a sembrar, el marco (distancia entre líneas y entre plantas), cuántas semillas echas en cada golpe y lo que trae el sobre. La germinación suele venir en el sobre; si no, usa un 80 %.",
        "campos": [
            {"id": "s", "etiqueta": "Superficie que vas a sembrar", "valor": 10, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "dl", "etiqueta": "Distancia entre líneas", "valor": 30, "paso": "any", "min": 1, "unidad": "cm"},
            {"id": "dp", "etiqueta": "Distancia entre plantas en la línea", "valor": 25, "paso": "any", "min": 1, "unidad": "cm"},
            {"id": "g", "etiqueta": "Semillas por golpe", "valor": 3, "paso": 1, "min": 1},
            {"id": "ge", "etiqueta": "Germinación", "valor": 80, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "t", "etiqueta": "El sobre indica", "tipo": "opciones", "valor": "g", "opciones": [("g", "Gramos"), ("n", "Número de semillas")]},
            {"id": "c", "etiqueta": "Gramos que trae el sobre", "valor": 5, "paso": "any", "min": 0, "segun": {"t": {"g": "Gramos que trae el sobre", "n": "Semillas que trae el sobre"}}},
            {"id": "spg", "etiqueta": "Semillas por gramo", "valor": 800, "paso": "any", "min": 0, "segun": {"t": {"g": "Semillas por gramo", "n": None}}},
        ],
        "calculo": r"""
var s = +v.s, dl = +v.dl / 100, dp = +v.dp / 100, g = Math.round(+v.g), ge = +v.ge / 100, c = +v.c, spg = +v.spg;
if (!(s > 0)) return "Pon la superficie que vas a sembrar.";
if (!(dl > 0 && dp > 0)) return "Pon la distancia entre líneas y entre plantas.";
if (!(g >= 1)) return "Pon cuántas semillas echas en cada golpe.";
if (!(ge > 0 && ge <= 1)) return "Pon la germinación entre 1 y 100 %.";
if (!(c > 0)) return "Pon lo que trae el sobre.";
if (v.t === "g" && !(spg > 0)) return "Pon cuántas semillas hay en un gramo.";
var golpes = Math.floor(s / (dl * dp) + 1e-9), sem = Math.ceil(golpes * g / ge - 1e-9);
var porSobre = v.t === "g" ? c * spg : c;
var res = [["Sobres que necesitas", Math.ceil(sem / porSobre - 1e-9), "int"], ["Plantas (golpes de siembra)", golpes, "int"], ["Semillas necesarias", sem, "int"]];
if (v.t === "g") res.push(["Gramos de semilla", sem / spg, "num"]);
res.push(["Semillas por m²", sem / s, "num"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se cuentan los golpes de siembra (los sitios donde irá cada planta) dividiendo la superficie entre lo que ocupa cada planta. Después se multiplican por las semillas de cada golpe y se divide entre la germinación, porque no todas nacen:</p>
<code class="formula">golpes = superficie ÷ (distancia entre líneas × distancia entre plantas)<br>semillas = golpes × semillas por golpe ÷ germinación<br>sobres = semillas ÷ semillas del sobre</code>
<h2>Ejemplo</h2>
<p>Para 10 m² de lechugas a 30 × 25 cm hay 10 ÷ 0,075 = 133 golpes. Con 3 semillas por golpe y un 80 % de germinación necesitas 499 semillas. Si el sobre trae 5 gramos y la lechuga tiene unas 800 semillas por gramo, te basta con <strong>1 sobre</strong> (0,6 gramos), y te sobra para varias siembras escalonadas.</p>
<h2>Semillas por gramo de algunas hortalizas</h2>
<p>Son valores aproximados, que cambian con la variedad: lechuga y zanahoria, unas 800; cebolla, unas 250; tomate, unas 300; pimiento, unas 150; espinaca, unas 90; rábano, unas 100; pepino, unas 35; calabacín, unas 7; guisante, unas 4; judía, unas 3. En las semillas grandes (judías, guisantes, habas, calabazas) suele ser más práctico contar semillas que gramos.</p>
<p>Si siembras en semillero para trasplantar, pon 1 o 2 semillas por alvéolo y cuenta las plantas que quieres; si siembras a chorrillo, como la zanahoria o el rábano, se suele echar mucho más y aclarar después.</p>
""",
        "faq": [
            ("¿Cuántas semillas pongo en cada golpe?", "De 2 a 4 en siembra directa, y después se deja la planta más fuerte. En semillero, 1 o 2 por alvéolo."),
            ("¿Dónde veo la germinación?", "Muchos sobres indican el porcentaje mínimo de germinación. Si no lo indica o las semillas son de años anteriores, usa un 70 u 80 %."),
            ("¿Cuánto duran las semillas guardadas?", "Depende de la especie: las de tomate o pepino aguantan varios años en un lugar fresco y seco, y las de cebolla o puerro pierden germinación al año o a los dos años."),
        ],
        "relacionadas": ["marco-plantacion", "germinacion-semillas-siembra", "densidad-siembra-cultivos", "calendario-siembra-cosecha"],
    },
    {
        "slug": "malla-antihierbas-rollos",
        "titulo": "Cuántos rollos de malla antihierbas necesito",
        "titulo_seo": "Malla antihierbas: rollos, metros y piquetas para cubrir una zona del jardín",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos rollos de malla o tela antihierbas, cuántas tiras y cuántas piquetas necesitas para cubrir una zona del jardín o del huerto, con el solape.",
        "palabras": ["malla antihierbas cuantos rollos", "malla antihierbas metros", "tela antihierbas calcular", "piquetas malla antihierbas", "geotextil jardin cantidad", "solape malla antihierbas"],
        "intro": "Pon el largo y el ancho de la zona que quieres cubrir y las medidas del rollo que vas a comprar. Las tiras se ponen a lo largo, con un solape entre ellas.",
        "campos": [
            {"id": "l", "etiqueta": "Largo de la zona", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho de la zona", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "w", "etiqueta": "Ancho del rollo", "valor": 1.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "r", "etiqueta": "Largo del rollo", "valor": 25, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "s", "etiqueta": "Solape entre tiras", "valor": 10, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "sep", "etiqueta": "Separación entre piquetas", "valor": 1, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var L = +v.l, A = +v.a, w = +v.w, R = +v.r, s = (+v.s || 0) / 100, sep = +v.sep;
if (!(L > 0 && A > 0)) return "Pon el largo y el ancho de la zona.";
if (!(w > 0 && R > 0)) return "Pon el ancho y el largo del rollo.";
if (!(s < w)) return "El solape tiene que ser menor que el ancho del rollo.";
if (!(sep > 0)) return "Pon la separación entre piquetas.";
var n = A <= w ? 1 : Math.ceil((A - s) / (w - s)), m = n * L;
var porRollo = Math.floor(R / L), rollos = porRollo >= 1 ? Math.ceil(n / porRollo) : Math.ceil(m / R);
var piq = Math.ceil(2 * (L + A) / sep) + (n - 1) * Math.ceil(L / sep);
return [["Rollos", rollos, "int"], ["Tiras", n, "int"], ["Metros de malla", m, "num"], ["Superficie a cubrir (m²)", L * A, "num"],
        ["Malla comprada (m²)", rollos * R * w, "num"], ["Piquetas o grapas", piq, "int"],
        ["Tiras enteras que salen de cada rollo", porRollo, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La malla se extiende en tiras a lo largo de la zona. Cada tira nueva tapa el solape de la anterior, así que cada una cubre el ancho del rollo menos el solape:</p>
<code class="formula">tiras = (ancho de la zona − solape) ÷ (ancho del rollo − solape), redondeando hacia arriba<br>rollos = tiras ÷ tiras enteras que salen de un rollo<br>piquetas = perímetro ÷ separación + una fila en cada solape</code>
<p>Se cuentan tiras enteras de cada rollo para que no haya empalmes a lo largo; si la zona es más larga que el rollo, se calcula por metros.</p>
<h2>Ejemplo</h2>
<p>Para una zona de 10 × 6 m con rollos de 1,5 × 25 m y 10 cm de solape: (6 − 0,1) ÷ (1,5 − 0,1) = 4,2, así que hacen falta 5 tiras de 10 m. Cada rollo da 2 tiras enteras: <strong>3 rollos</strong>. Con piquetas cada metro, 32 en el perímetro y 40 en los solapes: 72 piquetas.</p>
<h2>Cómo interpretarlo</h2>
<p>Deja 10 o 20 cm de solape entre tiras (más en terrenos con pendiente o con hierbas muy invasoras como la grama) y entierra o dobla los bordes. Antes de ponerla, quita las hierbas y nivela el terreno. Si la vas a cubrir con grava o corteza, la capa protege la malla del sol y dura muchos más años.</p>
""",
        "faq": [
            ("¿Cuánto solape hay que dejar en la malla antihierbas?", "Entre 10 y 20 cm entre tiras. En zonas con mucha hierba o con pendiente, mejor 20 cm."),
            ("¿Cuántas piquetas lleva la malla antihierbas?", "Una cada metro más o menos en los bordes y a lo largo de cada solape. Con viento o en pendiente, ponlas más juntas."),
            ("¿Qué gramaje de malla elegir?", "Para huerto y jardín se usan mallas de 90 a 130 g/m²; si va a haber paso de personas o va bajo grava, mejor de 130 g/m² o más."),
        ],
        "relacionadas": ["acolchado-mulching-volumen", "grava-arena-m3-toneladas", "cesped-artificial-rollos-arena", "plastico-invernadero-tunel"],
    },
    {
        "slug": "plantas-jardinera-separacion",
        "titulo": "Cuántas plantas caben en una jardinera o un bancal",
        "titulo_seo": "Cuántas plantas caben en una jardinera o bancal según la separación",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas plantas caben en una jardinera o un bancal según la separación, en cuadrícula o al tresbolillo, y la tierra que necesita.",
        "palabras": ["cuantas plantas caben en una jardinera", "separacion entre plantas jardinera", "plantas por bancal", "cuantas lechugas en un bancal", "plantar al tresbolillo", "plantas por metro jardinera"],
        "intro": "Pon el largo y el ancho interior de la jardinera o el bancal, la separación que necesita cada planta (viene en el sobre de semillas o en la etiqueta) y cómo las vas a colocar.",
        "campos": [
            {"id": "l", "etiqueta": "Largo interior", "valor": 200, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "a", "etiqueta": "Ancho interior", "valor": 120, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "s", "etiqueta": "Separación entre plantas", "valor": 25, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "m", "etiqueta": "Cómo se colocan", "tipo": "opciones", "valor": "cua", "opciones": [("cua", "En cuadrícula (filas alineadas)"), ("tre", "Al tresbolillo (filas alternas desplazadas)")]},
            {"id": "h", "etiqueta": "Profundidad de tierra", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
var L = +v.l, A = +v.a, s = +v.s, h = +v.h;
if (!(L > 0 && A > 0)) return "Pon el largo y el ancho de la jardinera.";
if (!(s > 0)) return "Pon la separación entre plantas.";
if (s > L) return "La separación es mayor que el largo: solo cabe 1 planta.";
var n1 = Math.max(1, Math.floor(L / s)), filas, total, n2 = 0;
if (v.m === "tre") {
  filas = A < s ? 1 : Math.floor((A - s) / (0.866 * s)) + 1;
  n2 = Math.floor(L / s - 0.5);
  total = Math.ceil(filas / 2) * n1 + Math.floor(filas / 2) * n2;
} else { filas = Math.max(1, Math.floor(A / s)); total = filas * n1; }
var res = [["Plantas que caben", total, "int"], ["Filas", filas, "int"], ["Plantas por fila", n1, "int"]];
if (v.m === "tre" && filas > 1) res.push(["Plantas en las filas desplazadas", n2, "int"]);
res.push(["Superficie (m²)", L * A / 10000, "num"], ["Plantas por m²", total / (L * A / 10000), "num"]);
if (h > 0) res.push(["Tierra o sustrato (litros)", L * A * h / 1000, "int"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada planta necesita a su alrededor la separación indicada, y entre la última planta y el borde se deja media separación. Así, en cada fila caben:</p>
<code class="formula">plantas por fila = parte entera de (largo ÷ separación)<br>filas en cuadrícula = parte entera de (ancho ÷ separación), como mínimo 1</code>
<p>Al tresbolillo, cada fila se desplaza media separación respecto a la anterior y las filas se acercan: la distancia entre filas es 0,866 × separación, con lo que cada planta queda a la misma distancia de sus vecinas. Las filas desplazadas pueden tener una planta menos. La tierra es largo × ancho × profundidad.</p>
<h2>Ejemplo</h2>
<p>En un bancal de 200 × 120 cm con plantas a 25 cm, en cuadrícula caben 8 plantas por fila y 4 filas: <strong>32 plantas</strong>. Al tresbolillo caben 5 filas (tres de 8 y dos de 7): <strong>38 plantas</strong>. Con 30 cm de tierra hacen falta 720 litros de sustrato. En una jardinera estrecha de 100 × 40 cm a la misma separación solo cabe una fila de 4 plantas, se pongan como se pongan.</p>
<h2>Cómo interpretarlo</h2>
<p>Las separaciones habituales son orientativas: unos 15-20 cm para flores de temporada, rabanitos o cebollas; 25-30 cm para lechugas, fresas y aromáticas; 40-50 cm para pimientos y berenjenas, y 50-60 cm para tomateras. El tresbolillo aprovecha mejor el espacio en bancales grandes; en jardineras estrechas o bancales pequeños puede caber lo mismo o menos, porque las filas desplazadas pierden una planta. Si las plantas quedan muy juntas, compiten por la luz, el agua y los nutrientes y enferman más.</p>
""",
        "faq": [
            ("¿Cuántas lechugas caben en un bancal de 1 × 1 metro?", "A 25 cm de separación, 16 en cuadrícula (4 filas de 4). Al tresbolillo caben 14, porque en un bancal tan pequeño las filas desplazadas pierden una planta: el tresbolillo compensa en bancales más grandes."),
            ("¿Qué es plantar al tresbolillo?", "Colocar las plantas en filas alternas desplazadas media separación, formando triángulos. Así caben más plantas en el mismo espacio y todas quedan a la misma distancia."),
            ("¿Qué profundidad debe tener una jardinera?", "Unos 15-20 cm bastan para flores, lechugas y aromáticas; para tomateras, pimientos o arbustos pequeños conviene que tenga 30-40 cm."),
        ],
        "relacionadas": ["marco-plantacion", "densidad-siembra-cultivos", "tierra-macetas-litros", "tierra-bancal-elevado"],
    },
    {
        "slug": "riego-goteo-goteros-arbol",
        "titulo": "Cuántos goteros poner a un árbol y cuánto tiempo regarlo",
        "titulo_seo": "Goteros por árbol según el tamaño de la copa y el suelo, y tiempo de riego",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos goteros poner a un árbol según su copa y el tipo de suelo, y cuánto tiempo regar para darle los litros que necesita.",
        "palabras": ["cuantos goteros por arbol", "goteros arbol frutal", "riego goteo arboles", "goteros olivo", "cuanto tiempo regar arbol goteo", "caudal por arbol goteo"],
        "intro": "Pon el diámetro de la copa del árbol, el tipo de suelo, el caudal de los goteros y los litros que quieres darle cada día de riego (si no los sabes, calcúlalos con la calculadora de riego de árboles frutales).",
        "campos": [
            {"id": "d", "etiqueta": "Diámetro de la copa", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "su", "etiqueta": "Tipo de suelo", "tipo": "opciones", "valor": "0.64",
             "opciones": [("0.2", "Arenoso (se moja un círculo de unos 50 cm por gotero)"), ("0.64", "Franco (unos 90 cm por gotero)"), ("1.13", "Arcilloso (unos 120 cm por gotero)")]},
            {"id": "pm", "etiqueta": "Parte de la copa que se quiere mojar", "valor": 33, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "q", "etiqueta": "Caudal de cada gotero", "valor": 4, "paso": "any", "min": 0, "unidad": "l/h"},
            {"id": "lit", "etiqueta": "Litros por árbol en cada riego", "valor": 30, "paso": "any", "min": 0, "unidad": "l"},
        ],
        "calculo": r"""
var d = +v.d, am = parseFloat(v.su), pm = +v.pm, q = +v.q, lit = +v.lit;
if (!(d > 0)) return "Pon el diámetro de la copa.";
if (!(pm > 0 && pm <= 100)) return "La parte de la copa a mojar tiene que estar entre 1 y 100 %.";
if (!(q > 0)) return "Pon el caudal de los goteros.";
var copa = Math.PI * d * d / 4, n = Math.max(2, Math.ceil(copa * pm / 100 / am)), caudal = n * q;
var res = [["Goteros por árbol", n, "int"], ["Caudal por árbol (l/h)", caudal, "num"],
           ["Superficie de la copa (m²)", copa, "num"], ["Superficie mojada (m²)", Math.min(copa, n * am), "num"]];
if (lit > 0) res.push(["Tiempo de riego (horas)", lit / caudal, "horas"], ["Tiempo de riego (minutos)", lit / caudal * 60, "int"]);
res.push(["Colocación", n <= 4 ? "En un anillo alrededor del tronco, a 50-100 cm de él" : "En un anillo o en dos tuberías a cada lado del tronco, hacia el borde de la copa", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En riego por goteo no hace falta mojar toda la superficie bajo la copa: para árboles se recomienda mojar al menos un tercio, y más en zonas muy secas. Cada gotero moja un círculo de suelo que depende sobre todo de la textura: pequeño en suelos arenosos, donde el agua baja recta, y más ancho en suelos arcillosos. Con un gotero de unos 4 l/h se toman como orientativos 0,2 m² en suelo arenoso, 0,64 m² en franco y 1,13 m² en arcilloso.</p>
<code class="formula">superficie de la copa = π × diámetro² ÷ 4<br>goteros = superficie de la copa × % a mojar ÷ superficie mojada por gotero (redondeando hacia arriba, mínimo 2)<br>tiempo de riego = litros ÷ (goteros × caudal de cada gotero)</code>
<h2>Ejemplo</h2>
<p>Un árbol con una copa de 3 m de diámetro tiene 7,07 m² de copa. Para mojar un 33 % en suelo franco hacen falta 7,07 × 0,33 ÷ 0,64 = 3,6, es decir, <strong>4 goteros</strong>. Con goteros de 4 l/h el árbol recibe 16 l/h, y para darle 30 litros hay que regar <strong>1 hora y 53 minutos</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Las superficies mojadas son orientativas y cambian con el caudal del gotero y con el suelo de cada finca: la mejor comprobación es regar y cavar a las pocas horas para ver hasta dónde ha llegado la humedad. Los goteros deben ir alejados del tronco, porque las raíces que absorben están hacia el borde de la copa. A medida que el árbol crece, añade goteros para que la zona mojada crezca con él.</p>
""",
        "faq": [
            ("¿Cuántos goteros necesita un olivo?", "Depende de la copa y del suelo. Un olivo adulto con 4 m de copa en suelo franco necesita unos 7 goteros de 4 l/h para mojar un tercio de la copa; en muchos olivares se ponen 4-6 goteros por árbol con riego deficitario."),
            ("¿Es mejor poner más goteros o goteros de más caudal?", "Más goteros reparten mejor el agua y mojan más raíces. Un gotero de mucho caudal en suelo arenoso solo moja en profundidad y se pierde agua."),
            ("¿Cuánto tiempo hay que regar un árbol por goteo?", "Los litros que necesita divididos entre el caudal total de sus goteros. Por ejemplo, 30 litros con 4 goteros de 4 l/h son casi 2 horas."),
        ],
        "relacionadas": ["riego-arboles-frutales", "goteo-tiempo-riego", "necesidades-riego-eto", "diametro-tuberia-riego"],
    },
    {
        "slug": "huerto-metros-familia",
        "titulo": "Cuántos metros de huerto necesito para mi familia",
        "titulo_seo": "Cuántos metros cuadrados de huerto hacen falta para una familia",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos metros cuadrados de huerto necesitas para cubrir la verdura que come tu familia, según las personas, el consumo y la producción por m².",
        "palabras": ["cuantos metros de huerto para una familia", "huerto autosuficiente metros", "tamaño huerto familiar", "metros cuadrados huerto por persona", "huerto para 4 personas", "cuanto produce un metro cuadrado de huerto"],
        "intro": "Pon cuántas personas sois, cuánta verdura y hortaliza coméis a la semana por persona, qué parte quieres que salga del huerto y cómo de productivo será.",
        "campos": [
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "kg", "etiqueta": "Verdura y hortaliza por persona a la semana", "valor": 1.5, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "pc", "etiqueta": "Parte que quieres sacar del huerto", "valor": 50, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "r", "etiqueta": "Producción del huerto", "tipo": "opciones", "valor": "4",
             "opciones": [("2", "Baja: primer año o pocos cuidados (2 kg/m² al año)"), ("4", "Media: huerto bien llevado (4 kg/m² al año)"), ("6", "Alta: varias cosechas al año y mucho cuidado (6 kg/m² al año)")]},
            {"id": "pas", "etiqueta": "Espacio extra para pasillos y caminos", "valor": 25, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var p = Math.round(+v.p), kg = +v.kg, pc = +v.pc / 100, r = parseFloat(v.r), pas = +v.pas / 100;
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(kg > 0)) return "Pon la verdura que coméis por persona a la semana.";
if (!(pc > 0 && pc <= 1)) return "La parte del huerto tiene que estar entre 1 y 100 %.";
if (!(pas >= 0)) return "El espacio de pasillos no puede ser negativo.";
var anual = p * kg * 52 * pc, cult = anual / r, tot = cult * (1 + pas);
return [["Superficie total de huerto (m²)", tot, "int"], ["Superficie de cultivo (m²)", cult, "int"],
        ["Verdura que tiene que dar al año (kg)", anual, "int"], ["Metros de huerto por persona", tot / p, "num"],
        ["Equivale a bancales de 1,2 × 3 m", Math.ceil(cult / 3.6), "int"], ["Verdura a la semana para toda la casa (kg)", anual / 52, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calcula la verdura que tiene que dar el huerto en un año y se divide entre lo que produce cada metro cuadrado. Después se añade el espacio de pasillos y caminos para poder moverse entre los cultivos:</p>
<code class="formula">verdura al año = personas × kg por semana × 52 × parte del huerto<br>superficie de cultivo = verdura al año ÷ producción por m²<br>superficie total = superficie de cultivo × (1 + pasillos)</code>
<p>La producción por metro cuadrado es una media de todo el huerto a lo largo del año: los tomates, calabacines o pepinos dan mucho más, y las cebollas, ajos, habas o coles, menos. Por eso se usa un valor medio de 2 a 6 kg/m² al año según los cuidados y las cosechas que se encadenen.</p>
<h2>Ejemplo</h2>
<p>Una familia de 4 personas que come 1,5 kg de verdura por persona a la semana necesita 312 kg al año. Si quiere sacar la mitad del huerto (156 kg) con una producción media de 4 kg/m², necesita <strong>39 m² de cultivo</strong> y, con un 25 % de pasillos, unos <strong>49 m²</strong> en total: unos 11 bancales de 1,2 × 3 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación orientativa: en zonas con inviernos suaves se puede cultivar casi todo el año y producir más; en zonas frías la temporada es corta. Para cubrir de verdad todo lo que coméis, cuenta también con que algunas cosechas se concentran en pocas semanas y habrá que conservarlas (en bote, congeladas o secas). Si empiezas, mejor un huerto pequeño bien cuidado que uno grande que no puedas atender.</p>
""",
        "faq": [
            ("¿Cuántos metros de huerto necesita una familia de 4?", "Para cubrir la mitad de la verdura, unos 50 m² con una producción media; para cubrirla casi toda, unos 100 m², y más si incluís patatas, que ocupan mucho."),
            ("¿Cuánto produce un metro cuadrado de huerto?", "De media, entre 2 y 6 kg de verdura al año según el clima, los cuidados y cuántas cosechas se encadenen; un metro de tomateras bien llevadas puede dar 5-10 kg en una sola temporada."),
            ("¿Cuánto tiempo hay que dedicar a un huerto de 50 m²?", "Como orientación, unas 3 a 5 horas a la semana en primavera y verano, entre riego, siembra, escardas y cosecha, y bastante menos en invierno."),
        ],
        "relacionadas": ["produccion-huerto", "densidad-siembra-cultivos", "plantas-jardinera-separacion", "rotacion-cultivos-huerto"],
    },
    {
        "slug": "rotacion-cultivos-huerto",
        "titulo": "Plan de rotación de cultivos del huerto por bancales",
        "titulo_seo": "Rotación de cultivos en el huerto: qué plantar en cada bancal cada año",
        "categoria": "jardin-y-campo",
        "descripcion": "Crea un plan de rotación de cultivos para tu huerto: qué grupo (fruto, hoja, raíz o legumbre) plantar en cada bancal cada año, en una rotación de 4 años.",
        "palabras": ["rotacion de cultivos huerto", "rotacion de cultivos 4 años", "que plantar despues de tomates", "plan rotacion bancales", "rotacion cultivos fruto hoja raiz legumbre", "asociacion y rotacion huerto"],
        "intro": "Pon cuántos bancales o zonas tiene tu huerto y el año en que empiezas. Te dice qué grupo de cultivos poner en cada uno cada año para que ninguno repita familia en el mismo sitio hasta pasados 4 años.",
        "campos": [
            {"id": "b", "etiqueta": "Número de bancales o zonas", "valor": 4, "paso": 1, "min": 1, "max": 12},
            {"id": "y", "etiqueta": "Año en que empiezas", "valor": 2027, "paso": 1, "min": 2000, "max": 2100},
            {"id": "n", "etiqueta": "Años a planificar", "valor": 4, "paso": 1, "min": 1, "max": 8},
            {"id": "i", "etiqueta": "Qué hay ahora en el bancal 1", "tipo": "opciones", "valor": "0",
             "opciones": [("0", "Nada o no lo sé (empieza por fruto)"), ("1", "Fruto: tomates, pimientos, calabacines…"), ("2", "Hoja: lechugas, coles, acelgas…"), ("3", "Raíz y bulbo: zanahorias, cebollas, ajos…"), ("4", "Legumbres: habas, guisantes, judías…")]},
        ],
        "calculo": r"""
var b = Math.round(+v.b), y0 = Math.round(+v.y), n = Math.round(+v.n), ini = parseInt(v.i, 10) || 0;
if (!(b >= 1 && b <= 12)) return "Pon entre 1 y 12 bancales.";
if (!(n >= 1 && n <= 8)) return "Planifica entre 1 y 8 años.";
if (!(y0 >= 2000)) return "Pon el año en que empiezas.";
var g = ["Fruto (con estiércol o compost)", "Hoja", "Raíz y bulbo", "Legumbres"], gc = ["Fruto", "Hoja", "Raíz", "Legumbres"];
var res = [];
for (var a = 0; a < n; a++) {
  var t = [];
  for (var k = 0; k < b; k++) t.push("B" + (k + 1) + ": " + gc[(ini + a + k) % 4]);
  res.push(["Año " + (y0 + a), t.join(" · "), "texto"]);
}
res.push(["Grupo del bancal 1 el primer año", g[ini % 4], "texto"]);
if (b < 4) res.push(["Aviso", "Con menos de 4 bancales no caben los 4 grupos cada año: cada grupo volverá a su sitio cada 4 años, pero no tendrás los cuatro grupos a la vez.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La rotación de cultivos consiste en no repetir la misma familia de plantas en el mismo sitio año tras año. Se agrupan los cultivos en cuatro grupos según lo que piden al suelo y cada año cada bancal pasa al grupo siguiente:</p>
<code class="formula">Fruto → Hoja → Raíz y bulbo → Legumbres → Fruto…</code>
<ul>
<li><strong>Fruto</strong> (tomate, pimiento, berenjena, calabacín, pepino, melón): son los más exigentes; se ponen tras abonar con estiércol o compost.</li>
<li><strong>Hoja</strong> (lechuga, col, acelga, espinaca, brócoli): aprovechan el abono que queda.</li>
<li><strong>Raíz y bulbo</strong> (zanahoria, remolacha, rábano, cebolla, ajo, puerro): piden poco y no les gusta el abono fresco.</li>
<li><strong>Legumbres</strong> (habas, guisantes, judías, garbanzos): fijan nitrógeno del aire y dejan el suelo preparado para volver a empezar.</li>
</ul>
<p>Los bancales empiezan desfasados, así que si tienes 4 o más, cada año hay de todo en el huerto.</p>
<h2>Ejemplo</h2>
<p>Con 4 bancales empezando en 2027: en 2027, B1 fruto, B2 hoja, B3 raíz y B4 legumbres. En 2028, B1 hoja, B2 raíz, B3 legumbres y B4 fruto, y así hasta volver al principio en 2031.</p>
<h2>Cómo interpretarlo</h2>
<p>La rotación ayuda a que no se agoten siempre los mismos nutrientes y a que no se acumulen las plagas y enfermedades propias de cada familia. Las patatas van con el grupo de fruto (son de la misma familia que el tomate) y no deben ir detrás de él. Las plantas que duran varios años, como fresas, espárragos o aromáticas, conviene ponerlas en una zona aparte fuera de la rotación.</p>
""",
        "faq": [
            ("¿Qué plantar después de los tomates?", "Cultivos de hoja como lechugas, coles o acelgas, que aprovechan el abono que queda. Evita poner patatas, pimientos o berenjenas, que son de la misma familia."),
            ("¿Cada cuánto se rota el huerto?", "Cada año (o cada temporada principal). Con una rotación de 4 grupos, un mismo grupo vuelve al mismo bancal cada 4 años."),
            ("¿Dónde van las patatas en la rotación?", "Con los cultivos de fruto, porque son solanáceas como el tomate, aunque se cosechen bajo tierra."),
        ],
        "relacionadas": ["huerto-metros-familia", "calendario-siembra-cosecha", "densidad-siembra-cultivos", "estiercol-dosis"],
    },
{
        "slug": "tutores-tomateras-canas",
        "titulo": "Cañas y cuerda para entutorar las tomateras",
        "titulo_seo": "Cuántas cañas y metros de cuerda necesito para entutorar tomateras (calculadora)",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula las cañas, estacas o postes y los metros de cuerda para entutorar las tomateras: una caña por planta, cañas cruzadas en A o hilo colgado.",
        "palabras": ["entutorar tomates", "cañas para tomateras", "cuantas cañas necesito tomates", "tutores tomateras", "cuerda para entutorar", "entutorado de tomates con cañas", "tomateras en A cañas cruzadas"],
        "intro": "Pon cuántas tomateras vas a plantar, la separación entre ellas en la fila, hasta qué altura quieres que suban y cómo las vas a entutorar.",
        "campos": [
            {"id": "n", "etiqueta": "Número de tomateras", "valor": 20, "paso": 1, "min": 1},
            {"id": "sep", "etiqueta": "Separación entre plantas en la fila", "valor": 50, "paso": 1, "min": 10, "unidad": "cm"},
            {"id": "h", "etiqueta": "Altura del entutorado (sobre el suelo)", "valor": 1.8, "paso": 0.1, "min": 0.5, "unidad": "m"},
            {"id": "m", "etiqueta": "Sistema de entutorado", "tipo": "opciones", "valor": "a", "opciones": [("ind", "Una caña o estaca por planta"), ("a", "Cañas cruzadas en A (doble fila)"), ("col", "Hilo colgado de un alambre o cuerda guía")]},
        ],
        "calculo": r"""
var n = Math.round(+v.n), sep = +v.sep / 100, h = +v.h;
if (!(n >= 1 && sep > 0 && h > 0)) return "Pon las plantas, la separación y la altura.";
var atad = Math.ceil(h / 0.3 - 1e-9), largoCana = h + 0.4, r = [];
if (v.m === "ind") {
  var cu = n * atad * 0.4 * 1.1;
  r = [["Cañas o estacas", n, "int"], ["Largo de cada caña (m)", largoCana, "num"], ["Ataduras por planta", atad, "int"], ["Cuerda o rafia (m, con un 10 % de margen)", Math.ceil(cu), "int"], ["Largo de la fila (m)", n * sep, "num"]];
} else if (v.m === "a") {
  var porFila = Math.ceil(n / 2), L = porFila * sep, hor = Math.ceil(L / 2) + 1;
  var cu2 = (n * atad * 0.4 + porFila * 0.6 + hor * 1) * 1.1;
  r = [["Cañas verticales (una por planta)", n, "int"], ["Cañas horizontales para el caballete", hor, "int"], ["Total de cañas", n + hor, "int"],
       ["Largo de cada caña vertical (m)", largoCana, "num"], ["Cuerda o rafia (m, con un 10 % de margen)", Math.ceil(cu2), "int"], ["Largo de cada fila (m)", L, "num"]];
} else {
  var L3 = n * sep, postes = Math.ceil(L3 / 3) + 1, hilos = n * (h + 0.6), guia = L3 + 1;
  r = [["Postes o estacas fuertes (uno cada 3 m)", postes, "int"], ["Largo de cada poste (m)", h + 0.5, "num"], ["Hilo para colgar las plantas (m)", Math.ceil(hilos * 1.1), "int"],
       ["Alambre o cuerda guía de arriba (m)", Math.ceil(guia), "int"], ["Largo de la fila (m)", L3, "num"]];
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las tomateras de crecimiento indeterminado necesitan un tutor que las sujete hasta 1,5 o 2 metros. La calculadora cuenta los materiales de los tres sistemas más usados en los huertos:</p>
<ul>
<li><strong>Una caña por planta</strong>: cada caña se clava unos 40 cm y la planta se ata a ella cada 30 cm, con unos 40 cm de cuerda por atadura.</li>
<li><strong>Cañas cruzadas en A</strong>: se plantan dos filas y las cañas de cada pareja se cruzan arriba. Una fila de cañas horizontales sobre los cruces (de unos 2 m, solapadas) da rigidez al caballete.</li>
<li><strong>Hilo colgado</strong>: se tiende un alambre o una cuerda fuerte sobre la fila, sujeto con postes cada 3 m, y de él cuelga un hilo por planta que se enrolla en el tallo.</li>
</ul>
<code class="formula">ataduras por planta = altura ÷ 0,3 (redondeado hacia arriba)<br>cuerda ≈ plantas × ataduras × 0,4 m + 10 %</code>
<h2>Ejemplo</h2>
<p>Con 20 tomateras a 50 cm y 1,8 m de altura en A, hay dos filas de 10 plantas y 5 m. Hacen falta 20 cañas verticales de 2,2 m y 4 horizontales: <strong>24 cañas</strong>. Cada planta lleva 6 ataduras, así que la cuerda sale por (20 × 6 × 0,4 + 10 × 0,6 + 4) × 1,1 = 64 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Son cantidades orientativas: compra alguna caña de más por si se rompe. Usa rafia, cuerda de algodón o cinta de jardín, nunca alambre directo sobre el tallo, y no aprietes las ataduras: el tallo engorda. Las variedades determinadas (de mata baja) suelen bastar con una estaca corta o una jaula.</p>
""",
        "faq": [
            ("¿Qué largo deben tener las cañas para tomates?", "Para que la planta suba 1,8 m hacen falta cañas de unos 2,2 a 2,5 m, porque hay que clavarlas unos 40 cm en la tierra."),
            ("¿Cada cuánto se atan las tomateras?", "Cada 25 o 30 cm de crecimiento, debajo de una hoja o un racimo, con una atadura floja en forma de ocho."),
            ("¿Qué entutorado es mejor para tomates?", "En un huerto pequeño, el de cañas en A es muy estable frente al viento. El de hilo colgado es el más barato y rápido para muchas plantas, sobre todo en invernadero."),
        ],
        "relacionadas": ["produccion-tomatera-kilos", "marco-plantacion", "huerto-metros-familia", "plantas-jardinera-separacion"],
    },
    {
        "slug": "recebo-arena-cesped",
        "titulo": "Arena para recebar el césped: kilos y sacos",
        "titulo_seo": "Cuánta arena necesito para recebar el césped: kilos, m³ y sacos (calculadora)",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los metros cúbicos, kilos y sacos de arena para recebar el césped según los metros cuadrados y el grosor de la capa.",
        "palabras": ["recebo cesped arena", "cuanta arena para recebar cesped", "recebar cesped", "arena para cesped kilos", "sacos de arena para cesped", "top dressing cesped", "recebo de arena m2"],
        "intro": "Pon la superficie del césped, el grosor de la capa de arena que vas a echar y el tamaño de los sacos. Para un recebo normal se echan de 3 a 5 mm.",
        "campos": [
            {"id": "a", "etiqueta": "Superficie del césped", "valor": 100, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "e", "etiqueta": "Grosor de la capa", "valor": 4, "paso": 0.5, "min": 0.5, "unidad": "mm"},
            {"id": "d", "etiqueta": "Tipo de arena", "tipo": "opciones", "valor": "1550", "opciones": [("1550", "Arena silícea lavada y seca (1.550 kg/m³)"), ("1700", "Arena de río algo húmeda (1.700 kg/m³)"), ("1300", "Mezcla de arena y turba o compost (1.300 kg/m³)")]},
            {"id": "s", "etiqueta": "Peso de cada saco", "valor": 25, "paso": 1, "min": 1, "unidad": "kg"},
        ],
        "calculo": r"""
var a = +v.a, e = +v.e, d = +v.d, s = +v.s;
if (!(a > 0 && e > 0 && s > 0)) return "Pon la superficie, el grosor y el peso del saco.";
var m3 = a * e / 1000, kg = m3 * d;
return [["Arena necesaria (kg)", kg, "num"], ["Volumen (m³)", m3, "num"], ["Sacos", Math.ceil(kg / s), "int"],
        ["Big bags de 1 tonelada", kg / 1000, "num"], ["Kilos por metro cuadrado", kg / a, "num"], ["Litros por metro cuadrado", e, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El recebo es una capa fina de arena (o de arena con materia orgánica) que se extiende sobre el césped, normalmente después de airearlo o escarificarlo. Mejora el drenaje, nivela pequeños hoyos y ayuda a que la hierba se espese. La cantidad es el volumen de la capa por su densidad:</p>
<code class="formula">volumen (m³) = superficie (m²) × grosor (mm) ÷ 1.000<br>kilos = volumen × densidad de la arena</code>
<p>Cada milímetro de grosor equivale a 1 litro de arena por metro cuadrado. La arena silícea lavada y seca pesa unos 1.500-1.600 kg/m³; húmeda pesa más, y las mezclas con turba o compost, menos.</p>
<h2>Ejemplo</h2>
<p>Para 100 m² con una capa de 4 mm hacen falta 100 × 4 ÷ 1.000 = 0,4 m³. Con arena silícea seca son 0,4 × 1.550 = <strong>620 kg</strong>, es decir, 25 sacos de 25 kg (6,2 kg por m²).</p>
<h2>Cómo interpretarlo</h2>
<p>No eches más de 5-6 mm de una vez: la hierba tiene que seguir viéndose entre la arena para no ahogarse. Si quieres nivelar hoyos más profundos, hazlo en varias pasadas separadas unas semanas. Usa arena lavada sin cal ni arcilla, extiéndela con un rastrillo o una escoba y riega después para que baje hasta el suelo.</p>
""",
        "faq": [
            ("¿Cuánta arena hace falta para recebar un césped de 100 m²?", "Con una capa de 3 a 5 mm, entre 465 y 775 kg de arena silícea seca, es decir, de 19 a 31 sacos de 25 kg."),
            ("¿Qué arena se usa para recebar el césped?", "Arena silícea lavada, de grano medio (entre 0,2 y 1 mm), sin cal ni arcilla. La arena de playa no sirve por la sal."),
            ("¿Cuándo se hace el recebo?", "En primavera u otoño, justo después de airear o escarificar, cuando el césped está creciendo y se recupera rápido."),
        ],
        "relacionadas": ["semillas-cesped", "abono-cesped-dosis", "tepe-cesped-rollos", "cesped-artificial-rollos-arena"],
    },
    {
        "slug": "evapotranspiracion-riego-hargreaves",
        "titulo": "Evapotranspiración con Hargreaves y necesidades de riego",
        "titulo_seo": "Calcular la ETo con Hargreaves y los litros de riego del cultivo (ETc = ETo × Kc)",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula la evapotranspiración de referencia (ETo) con la fórmula de Hargreaves a partir de las temperaturas y la latitud, y los litros de riego del cultivo.",
        "palabras": ["evapotranspiracion hargreaves", "formula de hargreaves", "calcular eto", "eto con temperaturas", "necesidades de riego cultivo", "etc eto kc", "hargreaves samani"],
        "intro": "Si no tienes cerca una estación agroclimática, puedes estimar la ETo solo con la temperatura máxima y mínima media del mes y la latitud de tu finca. Luego pon el coeficiente del cultivo (Kc) y la superficie para saber cuánta agua necesita.",
        "campos": [
            {"id": "lat", "etiqueta": "Latitud de la finca", "valor": 40, "paso": "any", "min": -66, "max": 66, "unidad": "grados (sur en negativo)"},
            {"id": "mes", "etiqueta": "Mes", "tipo": "opciones", "valor": "7", "opciones": [("1", "Enero"), ("2", "Febrero"), ("3", "Marzo"), ("4", "Abril"), ("5", "Mayo"), ("6", "Junio"), ("7", "Julio"), ("8", "Agosto"), ("9", "Septiembre"), ("10", "Octubre"), ("11", "Noviembre"), ("12", "Diciembre")]},
            {"id": "tx", "etiqueta": "Temperatura máxima media", "valor": 33, "paso": "any", "unidad": "°C"},
            {"id": "tn", "etiqueta": "Temperatura mínima media", "valor": 18, "paso": "any", "unidad": "°C"},
            {"id": "kc", "etiqueta": "Coeficiente del cultivo (Kc)", "valor": 1.05, "paso": "any", "min": 0},
            {"id": "a", "etiqueta": "Superficie regada", "valor": 100, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "ef", "etiqueta": "Eficiencia del riego", "tipo": "opciones", "valor": "0.9", "opciones": [("0.9", "Goteo (90 %)"), ("0.75", "Aspersión (75 %)"), ("0.6", "A manta o por surcos (60 %)")]},
        ],
        "calculo": r"""
var lat = +v.lat, mes = +v.mes, tx = +v.tx, tn = +v.tn, kc = +v.kc, a = +v.a, ef = +v.ef;
if (!(Math.abs(lat) <= 66)) return "Pon una latitud entre -66 y 66 grados.";
if (!(tx > tn)) return "La temperatura máxima tiene que ser mayor que la mínima.";
if (!(kc >= 0 && a > 0)) return "Pon el Kc y la superficie.";
var dias = [31,28,31,30,31,30,31,31,30,31,30,31];
var J = 15; for (var i = 0; i < mes - 1; i++) J += dias[i];
var phi = lat * Math.PI / 180;
var dr = 1 + 0.033 * Math.cos(2 * Math.PI * J / 365);
var d = 0.409 * Math.sin(2 * Math.PI * J / 365 - 1.39);
var x = -Math.tan(phi) * Math.tan(d); x = Math.max(-1, Math.min(1, x));
var ws = Math.acos(x);
var Ra = 24 * 60 / Math.PI * 0.082 * dr * (ws * Math.sin(phi) * Math.sin(d) + Math.cos(phi) * Math.cos(d) * Math.sin(ws));
var tm = (tx + tn) / 2;
var eto = Math.max(0, 0.0023 * (tm + 17.8) * Math.sqrt(tx - tn) * 0.408 * Ra);
var etc = eto * kc, bruto = etc / ef, nd = dias[mes - 1];
return [["ETo de referencia (mm al día)", eto, "num"], ["ETc del cultivo (mm al día)", etc, "num"],
        ["Riego necesario (litros por m² al día)", bruto, "num"], ["Riego de la superficie al día (litros)", bruto * a, "num"],
        ["Riego de la superficie en el mes (litros)", bruto * a * nd, "num"], ["Radiación extraterrestre Ra (MJ/m² al día)", Ra, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La fórmula de Hargreaves-Samani es el método que recomienda la FAO (manual de riego y drenaje n.º 56) para estimar la evapotranspiración de referencia cuando solo se tienen temperaturas. Usa la radiación que llega a lo alto de la atmósfera (Ra), que depende de la latitud y del día del año, y la diferencia entre la máxima y la mínima, que indica lo despejado que está el cielo:</p>
<code class="formula">ETo = 0,0023 × (Tmedia + 17,8) × √(Tmáx − Tmín) × 0,408 × Ra<br>ETc = ETo × Kc<br>riego = ETc ÷ eficiencia del sistema</code>
<p>Ra se calcula con las fórmulas de la FAO para el día 15 de cada mes. Un milímetro de evapotranspiración equivale a un litro por metro cuadrado.</p>
<h2>Ejemplo</h2>
<p>A 40° de latitud en julio, con 33 °C de máxima y 18 °C de mínima, Ra es de unos 40,8 MJ/m² y la ETo sale de 0,0023 × 43,3 × √15 × 0,408 × 40,8 = <strong>6,4 mm al día</strong>. Un cultivo con Kc 1,05 gasta 6,7 mm; regado por goteo (90 %) hay que aportar unos 7,5 litros por m² al día, unos 750 litros diarios en 100 m².</p>
<h2>Cómo interpretarlo</h2>
<p>Hargreaves es una estimación: tiende a dar algo más de la cuenta en zonas húmedas y algo menos en zonas muy ventosas. Si tu comunidad tiene una red agroclimática (SIAR y similares), usa su ETo. Resta la lluvia útil del periodo y ajusta el Kc a la fase del cultivo: es más bajo al principio y al final del ciclo.</p>
""",
        "faq": [
            ("¿Qué es la ETo?", "Es el agua que evapora y transpira un césped de referencia bien regado. Cada cultivo gasta esa cantidad multiplicada por su coeficiente Kc."),
            ("¿Cuándo usar Hargreaves en lugar de Penman-Monteith?", "Cuando solo tienes temperaturas. Penman-Monteith es más preciso, pero necesita también la humedad, el viento y la radiación."),
            ("¿Qué Kc tienen los cultivos más comunes?", "En plena producción, el tomate y el maíz rondan 1,05-1,2, el olivo 0,5-0,7, los cítricos 0,65-0,7 y el césped 0,8-0,95. Al principio del ciclo el Kc es más bajo."),
        ],
        "relacionadas": ["necesidades-riego-eto", "goteo-tiempo-riego", "riego-jardin-litros", "grados-dia-cultivo"],
    },
    {
        "slug": "calibrar-pulverizador-tractor",
        "titulo": "Calibrar un pulverizador o atomizador: caudal por boquilla",
        "titulo_seo": "Calibrar pulverizador o atomizador: litros por minuto de cada boquilla según los l/ha",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el caudal de cada boquilla de un pulverizador de barras o un atomizador según los litros por hectárea, la velocidad del tractor y el ancho de trabajo.",
        "palabras": ["calibrar pulverizador", "caudal boquilla pulverizador", "calibrar atomizador", "litros por hectarea pulverizador", "formula caudal boquilla", "velocidad tractor tratamiento", "litros minuto boquilla"],
        "intro": "Pon los litros de caldo por hectárea que quieres echar, la velocidad de avance y el ancho de trabajo (el largo de la barra o, en un atomizador, la separación entre calles). Te dice qué caudal debe dar cada boquilla.",
        "campos": [
            {"id": "q", "etiqueta": "Volumen de caldo", "valor": 300, "paso": "any", "min": 0, "unidad": "l/ha"},
            {"id": "vel", "etiqueta": "Velocidad de avance", "valor": 6, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "an", "etiqueta": "Ancho de trabajo", "valor": 12, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "n", "etiqueta": "Número de boquillas abiertas", "valor": 24, "paso": 1, "min": 1},
            {"id": "dep", "etiqueta": "Capacidad del depósito", "valor": 1000, "paso": "any", "min": 0, "unidad": "l"},
        ],
        "calculo": r"""
var q = +v.q, vel = +v.vel, an = +v.an, n = +v.n, dep = +v.dep;
if (!(q > 0 && vel > 0 && an > 0 && n >= 1)) return "Pon el volumen, la velocidad, el ancho y las boquillas.";
var total = q * vel * an / 600, hah = vel * an / 10;
var r = [["Caudal de cada boquilla (l/min)", total / n, "num"], ["Caudal total del equipo (l/min)", total, "num"],
         ["Hectáreas tratadas por hora", hah, "num"]];
if (dep > 0) { r.push(["Hectáreas por depósito", dep / q, "num"]); r.push(["Minutos para vaciar el depósito", dep / total, "num"]); }
r.push(["Litros que debe dar cada boquilla en 1 minuto de prueba", total / n, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El caudal que sale por todas las boquillas tiene que ser igual a los litros por hectárea por la superficie que se recorre cada minuto. Con la velocidad en km/h y el ancho en metros, queda la fórmula clásica de calibración:</p>
<code class="formula">caudal total (l/min) = l/ha × km/h × ancho (m) ÷ 600<br>caudal por boquilla = caudal total ÷ n.º de boquillas<br>hectáreas por hora = km/h × ancho ÷ 10</code>
<p>En un pulverizador de barras el ancho es el largo de la barra (o la separación entre boquillas por el número de boquillas). En un atomizador de frutales o viña es la distancia entre filas, porque cada pasada trata una calle.</p>
<h2>Ejemplo</h2>
<p>Para echar 300 l/ha a 6 km/h con una barra de 12 m hacen falta 300 × 6 × 12 ÷ 600 = <strong>36 l/min</strong> en total. Con 24 boquillas, cada una debe dar 1,5 l/min. Se tratan 7,2 ha por hora y un depósito de 1.000 l da para 3,3 ha.</p>
<h2>Cómo comprobarlo en el campo</h2>
<p>Con el equipo parado a la presión de trabajo, pon un recipiente graduado bajo varias boquillas durante un minuto. Si una da más de un 10 % por encima o por debajo de lo previsto, cámbiala. Mide también la velocidad real: cronometra cuánto tardas en recorrer 100 m (velocidad en km/h = 360 ÷ segundos). La dosis de producto por hectárea la marca la etiqueta del fitosanitario.</p>
""",
        "faq": [
            ("¿Cómo se calcula el caudal de una boquilla?", "Multiplica los litros por hectárea por la velocidad (km/h) y por la separación entre boquillas (m) y divide entre 600."),
            ("¿Qué hago si el caudal no coincide?", "Cambia la presión dentro del rango de la boquilla, la velocidad de avance o el tamaño de las boquillas. Al cuadruplicar la presión el caudal solo se duplica."),
            ("¿Cada cuánto hay que calibrar el pulverizador?", "Al empezar cada campaña y siempre que cambies las boquillas o el volumen de caldo. Además, los equipos deben pasar la inspección periódica obligatoria."),
        ],
        "relacionadas": ["dosis-fitosanitario", "horas-tractor-labrar-hectarea", "fertirrigacion-dosis-abono"],
    },
    {
        "slug": "luz-diaria-plantas-dli",
        "titulo": "Integral de luz diaria (DLI) para plantas",
        "titulo_seo": "Calculadora de DLI: integral de luz diaria según los µmol de la lámpara y las horas",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula la integral de luz diaria (DLI, mol/m² al día) de un cultivo de interior según el PPFD de la lámpara y las horas de luz, y las horas que necesitas.",
        "palabras": ["dli plantas", "integral de luz diaria", "calcular dli", "ppfd a dli", "mol m2 dia", "horas de luz cultivo interior", "lampara led cultivo ppfd"],
        "intro": "Pon el PPFD que recibe la planta (µmol/m²/s, lo da el fabricante de la lámpara o un medidor) y las horas que está encendida. Elige el tipo de planta para ver si llega a lo que necesita.",
        "campos": [
            {"id": "p", "etiqueta": "PPFD sobre las plantas", "valor": 300, "paso": "any", "min": 0, "unidad": "µmol/m²/s"},
            {"id": "h", "etiqueta": "Horas de luz al día", "valor": 16, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "t", "etiqueta": "Tipo de planta", "tipo": "opciones", "valor": "12-17", "opciones": [("3-6", "Plantas de interior de poca luz (3-6)"), ("6-12", "Plantas de interior de luz media y plantones (6-12)"), ("12-17", "Hortalizas de hoja y aromáticas (12-17)"), ("17-25", "Fresas y flores de temporada (17-25)"), ("20-30", "Tomates, pimientos y pepinos (20-30)")]},
        ],
        "calculo": r"""
var p = +v.p, h = +v.h;
if (!(p > 0 && h > 0 && h <= 24)) return "Pon el PPFD y unas horas de luz entre 0 y 24.";
var dli = p * h * 0.0036, r = v.t.split("-"), lo = +r[0], hi = +r[1];
var est = dli < lo ? "Se queda corta de luz" : (dli > hi ? "Más luz de la necesaria" : "Dentro del rango recomendado");
return [["DLI (mol/m² al día)", dli, "num"], ["Valoración", est, "texto"],
        ["Horas necesarias con esta lámpara para el mínimo", Math.min(24, lo / (p * 0.0036)), "horas"],
        ["PPFD necesario con estas horas para el mínimo", lo / (h * 0.0036), "num"],
        ["PPFD necesario con estas horas para el máximo", hi / (h * 0.0036), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El PPFD es la luz útil para la fotosíntesis que llega cada segundo a un metro cuadrado. La integral de luz diaria (DLI) suma toda esa luz a lo largo del día, y es la cifra que mejor indica si una planta crecerá bien:</p>
<code class="formula">DLI (mol/m²/día) = PPFD (µmol/m²/s) × horas × 3.600 ÷ 1.000.000 = PPFD × horas × 0,0036</code>
<h2>Ejemplo</h2>
<p>Una lámpara que da 300 µmol/m²/s durante 16 horas aporta 300 × 16 × 0,0036 = <strong>17,3 mol/m² al día</strong>: suficiente para lechugas y aromáticas, pero escaso para tomates, que piden de 20 a 30. Con esas horas, los tomates necesitarían al menos 347 µmol/m²/s.</p>
<h2>Cómo interpretarlo</h2>
<p>Los rangos son orientativos y proceden de la literatura de horticultura protegida. El PPFD baja mucho al alejar la lámpara o en los bordes de la superficie, así que mídelo a la altura de las hojas. Como referencia, el sol de verano a mediodía da unos 2.000 µmol/m²/s y un día despejado de verano llega a 50-60 mol/m², mientras que junto a una ventana de interior suelen recibirse menos de 5.</p>
""",
        "faq": [
            ("¿Qué DLI necesitan las lechugas?", "Entre 12 y 17 mol/m² al día. Por debajo crecen despacio; muy por encima pueden subirse a flor antes."),
            ("¿Es mejor más horas o más potencia?", "Para la misma DLI, más horas con menos intensidad suele ser más eficiente, pero algunas plantas florecen según las horas de luz (fotoperiodo), así que respétalo."),
            ("¿Cómo sé el PPFD de mi lámpara?", "Los fabricantes serios publican un mapa de PPFD a distintas alturas. También se puede medir con un sensor de PAR."),
        ],
        "relacionadas": ["invernadero-calefaccion", "sombreo-malla-invernadero", "germinacion-semillas-siembra"],
    },
    {
        "slug": "calibrar-abonadora",
        "titulo": "Calibrar una abonadora: dosis real en kg/ha",
        "titulo_seo": "Calibrar la abonadora centrífuga: kg por hectárea con una prueba en el campo",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula la dosis real de tu abonadora en kilos por hectárea con una prueba en el campo y cuánto debes ajustarla para llegar a la dosis que quieres.",
        "palabras": ["calibrar abonadora", "calibrar abonadora centrifuga", "dosis abonadora kg ha", "regular abonadora", "kilos por hectarea abonadora", "prueba abonadora"],
        "intro": "Pesa el abono que echa la abonadora al recorrer una distancia conocida (por ejemplo, recogiéndolo en una bolsa o pesando la tolva antes y después). Pon los kilos, los metros recorridos y el ancho de trabajo.",
        "campos": [
            {"id": "kg", "etiqueta": "Abono que ha salido en la prueba", "valor": 12, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "d", "etiqueta": "Distancia recorrida", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho de trabajo", "valor": 12, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "obj", "etiqueta": "Dosis que quieres echar", "valor": 250, "paso": "any", "min": 0, "unidad": "kg/ha"},
            {"id": "t", "etiqueta": "Capacidad de la tolva", "valor": 800, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
var kg = +v.kg, d = +v.d, a = +v.a, obj = +v.obj, t = +v.t;
if (!(kg > 0 && d > 0 && a > 0)) return "Pon los kilos, la distancia y el ancho de trabajo.";
var m2 = d * a, dosis = kg * 10000 / m2;
var r = [["Dosis real (kg/ha)", dosis, "num"], ["Superficie de la prueba (m²)", m2, "num"]];
if (obj > 0) {
  r.push(["Diferencia con la dosis deseada", (dosis - obj) / obj * 100, "pct"]);
  r.push(["Kilos que deberían salir en la prueba", obj * m2 / 10000, "num"]);
  r.push(["Ajuste", dosis > obj * 1.05 ? "Cierra la trampilla o ve más rápido" : (dosis < obj * 0.95 ? "Abre la trampilla o ve más despacio" : "Bien calibrada (±5 %)"), "texto"]);
}
if (t > 0) r.push(["Hectáreas por tolva con la dosis real", t / dosis, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La dosis es el abono que cae dividido entre la superficie sobre la que se reparte. En la prueba, esa superficie es la distancia recorrida por el ancho de trabajo (la distancia entre pasadas, no el alcance total del abanico):</p>
<code class="formula">dosis (kg/ha) = kilos de la prueba × 10.000 ÷ (distancia (m) × ancho (m))</code>
<h2>Ejemplo</h2>
<p>Si en 100 m con un ancho de 12 m (1.200 m²) salen 12 kg, la dosis real es 12 × 10.000 ÷ 1.200 = <strong>100 kg/ha</strong>. Para echar 250 kg/ha deberían haber salido 30 kg: hay que abrir más la trampilla y repetir la prueba.</p>
<h2>Cómo hacer la prueba</h2>
<p>Hazla con el mismo abono que vas a echar (cada producto fluye distinto), a la velocidad y las revoluciones de la toma de fuerza de trabajo, y con la tolva al menos a media carga. Las tablas del fabricante son un buen punto de partida, pero la humedad y el granulado cambian mucho el caudal. Repite hasta quedar a menos de un 5 % de la dosis deseada.</p>
""",
        "faq": [
            ("¿Qué ancho de trabajo pongo?", "La separación entre pasadas, que suele ser menor que el alcance del abanico para que se solapen los bordes y el reparto sea uniforme."),
            ("¿Cambia la dosis si voy más rápido?", "Sí. Con la trampilla fija, la dosis baja en proporción a la velocidad: al doble de velocidad, la mitad de kilos por hectárea."),
            ("¿Cada cuánto hay que calibrar la abonadora?", "Cada vez que cambies de abono o de dosis, y al menos una vez por campaña."),
        ],
        "relacionadas": ["abono-npk", "calibrar-pulverizador-tractor", "estiercol-dosis", "horas-tractor-labrar-hectarea"],
    },
    {
        "slug": "riego-a-manta-tiempo",
        "titulo": "Tiempo de riego a manta o por surcos",
        "titulo_seo": "Cuántas horas regar a manta o por surcos según la superficie, los litros por segundo y la lámina de agua",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas horas tarda un riego a manta o por surcos según la superficie, la lámina de agua que quieres dar y el caudal que llega, en litros por segundo.",
        "palabras": ["riego a manta tiempo", "riego por inundacion horas", "riego por surcos caudal", "litros por segundo riego", "cuanto tarda regar una parcela", "lamina de riego m3 hectarea", "tanda de riego horas"],
        "intro": "Pon la superficie de la parcela, la lámina de agua que quieres aplicar (en milímetros: 1 mm = 1 litro por m²) y el caudal de la acequia o el hidrante. La eficiencia tiene en cuenta el agua que se pierde por escorrentía y filtración profunda.",
        "campos": [
            {"id": "s", "etiqueta": "Superficie de la parcela", "valor": 5000, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "l", "etiqueta": "Lámina de agua útil que quieres dar", "valor": 60, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "q", "etiqueta": "Caudal disponible", "valor": 20, "paso": "any", "min": 0, "unidad": "l/s"},
            {"id": "ef", "etiqueta": "Eficiencia del riego", "valor": 60, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var s = +v.s, l = +v.l, q = +v.q, ef = +v.ef;
if (!(s > 0 && l > 0 && q > 0)) return "Pon la superficie, la lámina y el caudal.";
if (!(ef > 0 && ef <= 100)) return "La eficiencia tiene que estar entre 1 y 100 %.";
var util = s * l / 1000, bruto = util / (ef / 100), h = bruto * 1000 / (q * 3600);
var hh = Math.floor(h), mm = Math.round((h - hh) * 60);
if (mm === 60) { hh++; mm = 0; }
return [["Tiempo de riego", hh + " h " + mm + " min", "texto"], ["Tiempo de riego (horas)", h, "num"],
        ["Agua que hay que soltar (m³)", bruto, "num"], ["Agua que aprovecha el cultivo (m³)", util, "num"],
        ["Agua por hectárea (m³/ha)", bruto / s * 10000, "num"], ["Superficie regada por hora (m²)", s / h, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El volumen que necesita la parcela es la superficie por la lámina de agua. Como en el riego por superficie una parte del agua se pierde, se divide entre la eficiencia. El tiempo es ese volumen dividido entre el caudal:</p>
<code class="formula">agua útil (m³) = superficie (m²) × lámina (mm) ÷ 1.000<br>agua a soltar = agua útil ÷ eficiencia<br>horas = agua a soltar (m³) × 1.000 ÷ (caudal (l/s) × 3.600)</code>
<h2>Ejemplo</h2>
<p>Para dar 60 mm útiles a 5.000 m² hacen falta 300 m³. Con una eficiencia del 60 % hay que soltar 500 m³. Con 20 l/s (72 m³ por hora) el riego dura 500 ÷ 72 = <strong>6,9 horas, unas 6 h 57 min</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>La eficiencia del riego a manta suele estar entre el 50 y el 70 %, y la de surcos bien nivelados puede llegar al 70-75 %. Una lámina de 50-80 mm es típica para un riego de superficie; dar más de lo que el suelo puede retener solo lava abono hacia abajo. Si riegas por turnos de una comunidad de regantes, compara el tiempo con la tanda que te asignan.</p>
""",
        "faq": [
            ("¿Cuántos metros cúbicos son un riego a manta por hectárea?", "Con una lámina útil de 60 mm y una eficiencia del 60 %, unos 1.000 m³ por hectárea en cada riego."),
            ("¿Qué es la lámina de riego?", "La altura de agua que se aplica sobre el terreno. Un milímetro equivale a un litro por metro cuadrado o a 10 m³ por hectárea."),
            ("¿Cómo sé el caudal de mi acequia?", "Se puede estimar con un aforador o midiendo la velocidad de un flotador y la sección del cauce. Las comunidades de regantes suelen dar el caudal de cada toma."),
        ],
        "relacionadas": ["necesidades-riego-eto", "evapotranspiracion-riego-hargreaves", "caudal-bomba-riego-altura", "pendiente-terreno-riego"],
    },
    {
        "slug": "dosis-semilla-cereal-kg-ha",
        "titulo": "Dosis de siembra de cereal en kg/ha",
        "titulo_seo": "Kilos de semilla por hectárea: dosis de siembra de trigo, cebada o avena según las plantas por m² y el peso de mil granos",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de semilla por hectárea para sembrar trigo, cebada, avena u otro cultivo según las plantas por m², el peso de mil granos y la germinación.",
        "palabras": ["dosis de siembra trigo", "kilos de semilla por hectarea", "dosis siembra cebada", "peso mil granos siembra", "calcular dosis de siembra", "semillas por metro cuadrado cereal", "kg semilla ha"],
        "intro": "Pon cuántas plantas quieres por metro cuadrado, el peso de mil granos de tu semilla (viene en la etiqueta del saco certificado o se pesa), su germinación y qué porcentaje de las semillas crees que llegarán a nacer en tu campo.",
        "campos": [
            {"id": "p", "etiqueta": "Plantas que quieres por m²", "valor": 300, "paso": "any", "min": 0},
            {"id": "pmg", "etiqueta": "Peso de mil granos", "valor": 45, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "g", "etiqueta": "Germinación de la semilla", "valor": 95, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "n", "etiqueta": "Nascencia en el campo", "valor": 85, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "ha", "etiqueta": "Superficie a sembrar", "valor": 10, "paso": "any", "min": 0, "unidad": "ha"},
            {"id": "sc", "etiqueta": "Peso de cada saco", "valor": 25, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
var p = +v.p, pmg = +v.pmg, g = +v.g, n = +v.n, ha = +v.ha, sc = +v.sc;
if (!(p > 0 && pmg > 0)) return "Pon las plantas por m² y el peso de mil granos.";
if (!(g > 0 && g <= 100 && n > 0 && n <= 100)) return "La germinación y la nascencia tienen que estar entre 1 y 100 %.";
var sem = p / (g / 100) / (n / 100), kgha = sem * pmg / 100;
var r = [["Dosis de siembra (kg/ha)", kgha, "num"], ["Semillas por m²", sem, "num"], ["Gramos por m²", kgha / 10, "num"]];
if (ha > 0) { r.push(["Semilla total (kg)", kgha * ha, "num"]); if (sc > 0) r.push(["Sacos", Math.ceil(kgha * ha / sc), "int"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para que nazcan las plantas que quieres hay que sembrar más semillas, porque no todas germinan y algunas se pierden en el campo (terrones, sequía, pájaros, plagas). El peso de mil granos (PMG) convierte las semillas en kilos:</p>
<code class="formula">semillas/m² = plantas/m² ÷ (germinación × nascencia)<br>kg/ha = semillas/m² × PMG (g) ÷ 100</code>
<h2>Ejemplo</h2>
<p>Para 300 plantas/m² de trigo con un PMG de 45 g, una germinación del 95 % y una nascencia del 85 % hay que sembrar 300 ÷ (0,95 × 0,85) = 371,5 semillas/m². Son 371,5 × 45 ÷ 100 = <strong>167 kg/ha</strong>, 1.672 kg para 10 hectáreas.</p>
<h2>Cómo interpretarlo</h2>
<p>Como orientación, el trigo y la cebada se siembran en España entre 250 y 450 semillas por m² según la zona, la fecha y si es de secano o regadío; las siembras tardías y los suelos pobres piden más. El PMG cambia mucho entre variedades y lotes (de 35 a 55 g en trigo), así que usar una dosis fija en kilos sin mirarlo puede dejarte con muchas más o muchas menos plantas de las previstas. Para semilla propia, haz una prueba de germinación antes.</p>
""",
        "faq": [
            ("¿Cómo se mide el peso de mil granos?", "Cuenta 4 grupos de 100 semillas, pésalos, haz la media y multiplícala por 10. El de la semilla certificada viene en la etiqueta."),
            ("¿Cuántos kilos de trigo se siembran por hectárea?", "Suelen ser de 140 a 220 kg/ha, pero lo correcto es calcularlo con las plantas que quieres y el peso de mil granos de tu lote."),
            ("¿Qué nascencia pongo?", "Con buena preparación del suelo y humedad, un 85-90 %. En siembra directa, con terrones o con tempero escaso, mejor un 70-80 %."),
        ],
        "relacionadas": ["densidad-siembra-cultivos", "rendimiento-cosecha-hectarea", "calibrar-abonadora", "horas-tractor-labrar-hectarea"],
    },
    {
        "slug": "unidades-fertilizantes-kilos-abono",
        "titulo": "Unidades fertilizantes a kilos de abono",
        "titulo_seo": "Pasar unidades fertilizantes (UF) de N, P y K a kilos de abono por hectárea",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kilos de abono (urea, 15-15-15, nitrato...) por hectárea para aportar las unidades fertilizantes de N, P₂O₅ y K₂O que necesitas.",
        "palabras": ["unidades fertilizantes", "unidades fertilizantes a kilos", "uf nitrogeno hectarea", "kilos de urea por hectarea", "calcular abonado 15 15 15", "unidades de nitrogeno abono", "riqueza abono npk"],
        "intro": "Pon las unidades fertilizantes por hectárea que necesita tu cultivo (1 UF = 1 kg de nutriente), la riqueza del abono (los tres números del saco) y en qué nutriente te quieres basar para la dosis.",
        "campos": [
            {"id": "un", "etiqueta": "Unidades de nitrógeno (N) que necesitas", "valor": 120, "paso": "any", "min": 0, "unidad": "UF/ha"},
            {"id": "up", "etiqueta": "Unidades de fósforo (P₂O₅) que necesitas", "valor": 60, "paso": "any", "min": 0, "unidad": "UF/ha"},
            {"id": "uk", "etiqueta": "Unidades de potasio (K₂O) que necesitas", "valor": 60, "paso": "any", "min": 0, "unidad": "UF/ha"},
            {"id": "rn", "etiqueta": "Riqueza del abono en N", "valor": 15, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "rp", "etiqueta": "Riqueza del abono en P₂O₅", "valor": 15, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "rk", "etiqueta": "Riqueza del abono en K₂O", "valor": 15, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "ref", "etiqueta": "Calcular la dosis según", "tipo": "opciones", "valor": "p", "opciones": [("n", "El nitrógeno"), ("p", "El fósforo"), ("k", "El potasio")]},
            {"id": "ha", "etiqueta": "Superficie", "valor": 5, "paso": "any", "min": 0, "unidad": "ha"},
        ],
        "calculo": r"""
var u = {n: +v.un, p: +v.up, k: +v.uk}, rq = {n: +v.rn, p: +v.rp, k: +v.rk}, ha = +v.ha, ref = v.ref;
if (!(rq[ref] > 0)) return "El abono no tiene ese nutriente: elige otro para calcular la dosis.";
if (!(u[ref] > 0)) return "Pon las unidades que necesitas del nutriente elegido.";
var kg = u[ref] / rq[ref] * 100, nom = {n: "N", p: "P₂O₅", k: "K₂O"};
var r = [["Abono por hectárea (kg)", kg, "num"]];
if (ha > 0) r.push(["Abono para toda la superficie (kg)", kg * ha, "num"]);
["n", "p", "k"].forEach(function (x) {
  var ap = kg * rq[x] / 100;
  r.push(["Aporta de " + nom[x] + " (UF/ha)", ap, "num"]);
  if (x !== ref && u[x] > 0) r.push(["Falta (−) o sobra (+) de " + nom[x] + " (UF/ha)", ap - u[x], "num"]);
});
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una unidad fertilizante (UF) es un kilo de nutriente: de nitrógeno (N), de fósforo expresado como P₂O₅ o de potasio expresado como K₂O. La riqueza del abono, los tres números del saco, dice cuántos kilos de cada uno hay en 100 kg de producto. Por eso:</p>
<code class="formula">kg de abono por ha = UF necesarias ÷ riqueza (%) × 100<br>UF que aporta = kg de abono × riqueza (%) ÷ 100</code>
<h2>Ejemplo</h2>
<p>Para aportar 60 UF de fósforo con un 15-15-15 hacen falta 60 ÷ 15 × 100 = <strong>400 kg/ha</strong>. Esos 400 kg también aportan 60 UF de N y 60 de K₂O, así que si el cultivo necesita 120 UF de N faltan 60, que se pueden dar en cobertera: con urea (46 % N) serían 60 ÷ 46 × 100 = 130 kg/ha.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo habitual es calcular el abono de fondo según el fósforo o el potasio, que se mueven poco en el suelo, y completar el nitrógeno en una o varias coberteras. Las unidades que necesita cada cultivo dependen de la cosecha esperada y de un análisis de suelo. En las zonas vulnerables a la contaminación por nitratos hay límites máximos de nitrógeno por hectárea que fija cada comunidad autónoma.</p>
""",
        "faq": [
            ("¿Qué es una unidad fertilizante?", "Un kilo de nutriente puro: de N, de P₂O₅ o de K₂O. 100 kg de urea al 46 % aportan 46 UF de nitrógeno."),
            ("¿Cuántos kilos de urea son 100 unidades de nitrógeno?", "100 ÷ 46 × 100 = 217 kg de urea."),
            ("¿Por qué el fósforo se expresa como P₂O₅?", "Por costumbre y por la normativa de abonos. Para pasarlo a fósforo puro (P) se multiplica por 0,436, y el K₂O a potasio (K), por 0,83."),
        ],
        "relacionadas": ["abono-npk", "calibrar-abonadora", "fertirrigacion-dosis-abono", "estiercol-dosis"],
    },
    {
        "slug": "postes-espaldera-vina",
        "titulo": "Materiales para una espaldera de viña o frutales",
        "titulo_seo": "Cuántos postes, alambre y tensores necesito para una espaldera de viña o frutales",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los postes de cabecera e intermedios, los metros y kilos de alambre, los tensores y los anclajes de una espaldera de viña, olivar en seto o frutales.",
        "palabras": ["espaldera viña materiales", "postes espaldera", "alambre espaldera viña", "cuantos postes por hectarea viña", "calcular espaldera", "espaldera frutales", "tensores alambre viña"],
        "intro": "Pon cuántas filas tienes, su longitud, cada cuántos metros va un poste y cuántos alambres llevará la espaldera (por ejemplo, uno de formación y dos o tres pares para la vegetación).",
        "campos": [
            {"id": "f", "etiqueta": "Número de filas", "valor": 20, "paso": 1, "min": 1},
            {"id": "l", "etiqueta": "Longitud de cada fila", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "s", "etiqueta": "Separación entre postes", "valor": 6, "paso": "any", "min": 0.5, "unidad": "m"},
            {"id": "al", "etiqueta": "Alambres por fila", "valor": 5, "paso": 1, "min": 1},
            {"id": "d", "etiqueta": "Diámetro del alambre", "tipo": "opciones", "valor": "2.7", "opciones": [("2.2", "2,2 mm"), ("2.5", "2,5 mm"), ("2.7", "2,7 mm"), ("3", "3 mm"), ("3.5", "3,5 mm")]},
        ],
        "calculo": r"""
var f = Math.round(+v.f), l = +v.l, s = +v.s, al = Math.round(+v.al), d = +v.d;
if (!(f >= 1 && l > 0 && s > 0 && al >= 1)) return "Pon las filas, la longitud, la separación y los alambres.";
var tramos = Math.ceil(l / s), inter = Math.max(0, tramos - 1) * f, cab = 2 * f;
var m = f * al * (l + 4) * 1.03, kgm = Math.PI * Math.pow(d / 2000, 2) * 7850;
return [["Postes de cabecera (extremos)", cab, "int"], ["Postes intermedios", inter, "int"], ["Postes en total", cab + inter, "int"],
        ["Alambre (m)", m, "num"], ["Alambre (kg)", m * kgm, "num"], ["Tensores", f * al, "int"],
        ["Anclajes o vientos para las cabeceras", cab, "int"], ["Separación real entre postes (m)", l / tramos, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada fila lleva un poste fuerte en cada extremo (cabecera), atado a un anclaje enterrado, y postes intermedios repartidos a la misma distancia. El alambre recorre la fila entera tantas veces como alambres tenga, con unos 2 m más en cada extremo para atarlo y un 3 % para la tensión y los empalmes:</p>
<code class="formula">postes intermedios por fila = ⌈longitud ÷ separación⌉ − 1<br>alambre (m) = filas × alambres × (longitud + 4) × 1,03<br>kg de alambre = metros × π × (diámetro ÷ 2)² × 7.850 kg/m³</code>
<h2>Ejemplo</h2>
<p>Con 20 filas de 100 m, postes cada 6 m y 5 alambres hacen falta 40 postes de cabecera y 16 intermedios por fila (320 en total), es decir, 360 postes. El alambre son 20 × 5 × 104 × 1,03 = 10.712 m; de 2,7 mm de diámetro pesa unos 45 g por metro, <strong>unos 481 kg</strong>. Se necesitan 100 tensores y 40 anclajes.</p>
<h2>Cómo interpretarlo</h2>
<p>En viña los postes intermedios suelen ir cada 5 a 7 m (una cada 4-6 cepas). Los alambres de carga, que sostienen el peso de la cosecha, conviene que sean más gruesos (2,7-3 mm) y los de vegetación pueden ser más finos. El peso de alambre es el teórico del acero; los rollos comerciales de alambre galvanizado o de alta resistencia pueden dar algo más o menos metros por kilo, así que compruébalo en la etiqueta.</p>
""",
        "faq": [
            ("¿Cada cuántos metros se ponen los postes de una espaldera?", "En viña, entre 5 y 7 m. Con mucho viento o cargas pesadas, mejor más juntos."),
            ("¿Cuántos postes hacen falta por hectárea de viña?", "Con calles de 2,5 m y postes cada 6 m, unos 700-750 postes por hectárea, contando las cabeceras."),
            ("¿Qué alambre se usa para la espaldera?", "Alambre galvanizado o de aleación zinc-aluminio de 2,2 a 3 mm, o alambre de alta resistencia, que se estira menos y necesita menos tensado."),
        ],
        "relacionadas": ["cepas-vina-hectarea", "marco-plantacion", "vallado-finca", "tutores-tomateras-canas"],
    },
    {
        "slug": "volumen-caldo-copa-trv",
        "titulo": "Volumen de caldo por hectárea según la copa (método TRV)",
        "titulo_seo": "Calculadora TRV: litros de caldo por hectárea en frutales, olivar o viña según el volumen de copa",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula el volumen de copa por hectárea (TRV) de frutales, olivar o viña y los litros de caldo que hay que echar en un tratamiento.",
        "palabras": ["trv volumen de copa", "tree row volume", "litros de caldo por hectarea", "volumen de aplicacion frutales", "cuanto caldo por hectarea olivo", "litros por hectarea atomizador", "volumen de vegetacion"],
        "intro": "Mide la altura y la anchura de la parte con hojas de la copa y la distancia entre filas. Elige la dosis de caldo por cada 1.000 m³ de copa según el cultivo y lo frondoso que esté.",
        "campos": [
            {"id": "h", "etiqueta": "Altura de la copa con hojas", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Anchura de la copa", "valor": 2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "d", "etiqueta": "Distancia entre filas", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "i", "etiqueta": "Litros de caldo por cada 1.000 m³ de copa", "valor": 60, "paso": "any", "min": 0, "unidad": "l",
             "ayuda": "Orientación: frutales de hueso y pepita, 50-90 l; cítricos, 90-120 l; viña en espaldera o parral, 40-80 l. Usa la parte baja con poca hoja y la alta con mucha."},
            {"id": "dep", "etiqueta": "Capacidad del depósito del atomizador (opcional)", "valor": 1500, "paso": "any", "min": 0, "unidad": "l"},
        ],
        "calculo": r"""
var h = +v.h, a = +v.a, d = +v.d, i = +v.i, dep = +v.dep || 0;
if (!(h > 0 && a > 0 && d > 0)) return "Pon la altura y la anchura de la copa y la distancia entre filas.";
if (a > d) return "La anchura de la copa no puede ser mayor que la distancia entre filas.";
if (!(i > 0)) return "Pon los litros por cada 1.000 m³ de copa.";
var trv = h * a * 10000 / d, l = trv * i / 1000;
var r = [["Litros de caldo por hectárea", l, "int"], ["Volumen de copa (TRV, m³/ha)", trv, "int"]];
if (dep > 0) r.push(["Hectáreas que tratas con un depósito", dep / l, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El método TRV (<em>tree row volume</em>, volumen de la fila de árboles) ajusta el caldo de un tratamiento al tamaño real de la vegetación en lugar de usar siempre los mismos litros por hectárea. Se trata la fila como un bloque continuo de hojas:</p>
<code class="formula">TRV (m³/ha) = altura de la copa × anchura de la copa × 10.000 ÷ distancia entre filas<br>litros por hectárea = TRV × dosis por 1.000 m³ ÷ 1.000</code>
<p>Las dosis de orientación que usan los técnicos de fruticultura van de unos 50 a 90 litros por cada 1.000 m³ de copa en frutales de hueso y pepita, de 90 a 120 en cítricos y de 40 a 80 en viña.</p>
<h2>Ejemplo</h2>
<p>Con una copa de 3 m de alto y 2 m de ancho en filas separadas 5 m, el TRV es 3 × 2 × 10.000 ÷ 5 = <strong>12.000 m³/ha</strong>. A 60 litros por 1.000 m³ salen <strong>720 litros de caldo por hectárea</strong>, y un depósito de 1.500 l da para unas 2,1 ha.</p>
<h2>Cómo interpretarlo</h2>
<p>En árboles aislados en marco real (como un olivar tradicional), las copas no forman una fila continua y el TRV exagera la vegetación: mide la anchura de la copa a lo largo de la fila y reduce la dosis. Sigue siempre la etiqueta del producto fitosanitario: si da la dosis por hectárea, no la cambies; si la da en concentración (por cada 100 litros), el volumen de caldo decide cuánto producto echas. Después calibra el atomizador para que eche esos litros por hectárea.</p>
""",
        "faq": [
            ("¿Qué es el TRV?", "El volumen de vegetación por hectárea de una plantación en filas: altura por anchura de la copa por 10.000, dividido entre la distancia entre filas."),
            ("¿Cuántos litros de caldo por hectárea echo en frutales?", "Depende de la copa. Con el TRV y una dosis de 50-90 litros por 1.000 m³ de copa, una plantación media sale entre 400 y 1.000 l/ha."),
            ("¿Sirve para olivar?", "Sí, aunque en olivar tradicional con árboles separados conviene corregir a la baja porque los árboles no forman una fila continua."),
        ],
        "relacionadas": ["calibrar-pulverizador-tractor", "dosis-fitosanitario", "marco-plantacion"],
    },
    {
        "slug": "horas-frio-frutales",
        "titulo": "Horas frío acumuladas por un frutal",
        "titulo_seo": "Calculadora de horas frío para frutales con la fórmula de Crossa-Raynaud",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima las horas frío (bajo 7 °C) que acumula un frutal en invierno con las temperaturas máximas y mínimas medias y la fórmula de Crossa-Raynaud.",
        "palabras": ["horas frio", "calcular horas frio", "horas frio frutales", "formula crossa raynaud", "horas por debajo de 7 grados", "necesidades de frio frutales", "acumulacion de frio"],
        "intro": "Pon la temperatura máxima media y la mínima media de un periodo (por ejemplo, un mes de invierno) y los días que tiene. Repite para cada mes y suma los resultados.",
        "campos": [
            {"id": "tmax", "etiqueta": "Temperatura máxima media", "valor": 12, "paso": "any", "unidad": "°C"},
            {"id": "tmin", "etiqueta": "Temperatura mínima media", "valor": 2, "paso": "any", "unidad": "°C"},
            {"id": "dias", "etiqueta": "Días del periodo", "valor": 31, "paso": 1, "min": 1},
            {"id": "met", "etiqueta": "Fórmula", "tipo": "opciones", "valor": "24",
             "opciones": [("24", "Crossa-Raynaud original"), ("36", "Corregida para clima mediterráneo (× 1,5)")]},
        ],
        "calculo": r"""
var M = +v.tmax, m = +v.tmin, n = Math.round(v.dias), k = +v.met;
if (!(n >= 1)) return "Pon los días del periodo.";
if (!(M > m)) return "La máxima media tiene que ser mayor que la mínima media.";
var hd;
if (m >= 7) hd = 0; else if (M <= 7) hd = 24; else hd = Math.min(24, k * (7 - m) / (M - m));
return [["Horas frío en el periodo", hd * n, "int"], ["Horas frío por día", hd, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Muchos frutales, como el manzano, el cerezo o el melocotonero, necesitan acumular frío en invierno para salir del reposo y florecer bien. La medida clásica son las horas frío: horas por debajo de 7 °C. Si no tienes un registro hora a hora, la fórmula de Crossa-Raynaud las estima con las temperaturas máxima y mínima, suponiendo que la temperatura sube y baja en línea recta durante el día:</p>
<code class="formula">horas frío por día = 24 × (7 − Tmín) ÷ (Tmáx − Tmín)</code>
<p>Si la mínima no baja de 7 °C, el día no suma horas frío, y si la máxima no pasa de 7 °C, suma las 24 horas. Como la fórmula original suele quedarse corta frente a los termógrafos, en clima mediterráneo se usa a menudo una versión corregida que multiplica por 1,5 (36 en lugar de 24), según el análisis climático del Cabildo de Tenerife (Agrocabildo).</p>
<h2>Ejemplo</h2>
<p>En un mes de 31 días con 12 °C de máxima media y 2 °C de mínima media: 24 × (7 − 2) ÷ (12 − 2) = 12 horas frío al día, <strong>372 horas frío en el mes</strong>. Con la fórmula corregida serían 558.</p>
<h2>Cómo interpretarlo</h2>
<p>Suma las horas de los meses fríos (normalmente de noviembre a febrero) y compáralas con lo que necesita tu variedad, que lo indica el vivero: hay variedades de bajo requerimiento y otras que necesitan más de 1.000 horas. Es una estimación: con las temperaturas de cada día en lugar de medias mensuales el resultado es más preciso. Otros modelos, como el de Utah, cuentan también que el calor del día resta frío.</p>
""",
        "faq": [
            ("¿Qué son las horas frío?", "Las horas que un frutal pasa por debajo de 7 °C durante el reposo invernal. Cada variedad necesita un mínimo para florecer bien."),
            ("¿Qué pasa si un frutal no acumula suficientes horas frío?", "Brota tarde y de forma irregular, florece mal y produce menos fruta."),
            ("¿Puedo usar los datos de una estación meteorológica?", "Sí. Usa las temperaturas máximas y mínimas medias de cada mes, o mejor las de cada día, de una estación cercana."),
        ],
        "relacionadas": ["grados-dia-cultivo", "helada-proteccion-cultivos", "calendario-siembra-cosecha"],
    },
    {
        "slug": "produccion-pimiento-kilos",
        "titulo": "Cuántos kilos de pimientos da una planta",
        "titulo_seo": "Producción de pimientos: kilos por planta, por metro cuadrado y en todo el huerto",
        "categoria": "jardin-y-campo",
        "descripcion": "Estima cuántos kilos de pimientos da una planta y todo tu huerto según el tipo (morrón, italiano o de Padrón) y si va al aire libre, en invernadero o en maceta.",
        "palabras": ["cuantos kilos de pimientos da una planta", "produccion pimiento por planta", "kilos de pimiento por metro cuadrado", "cuantos pimientos da una mata", "produccion pimiento invernadero", "pimientos de padron por planta"],
        "intro": "Elige el tipo de pimiento y dónde lo cultivas, cuántas plantas pones y el marco de plantación. Si ya sabes lo que dan tus plantas, elige «Mis propios kilos».",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de pimiento", "tipo": "opciones", "valor": "gr",
             "opciones": [("gr", "Grande o morrón (California, Lamuyo)"), ("it", "Italiano o de freír"), ("pq", "Pequeño (Padrón, guindilla, picante)"), ("propio", "Mis propios kilos por planta")]},
            {"id": "kp", "etiqueta": "Kilos por planta", "valor": 2, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"t": {"gr": None, "it": None, "pq": None}}},
            {"id": "c", "etiqueta": "Dónde se cultiva", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Huerto al aire libre"), ("2", "Invernadero, ciclo largo"), ("0.5", "Maceta o jardinera en el balcón")],
             "segun": {"t": {"propio": None}}},
            {"id": "n", "etiqueta": "Número de plantas", "valor": 10, "paso": 1, "min": 0},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 0.7, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ma", "etiqueta": "Distancia entre plantas de la fila", "valor": 0.4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Precio del pimiento en la tienda (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/kg"},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "Pon el número de plantas.";
var base = {gr: 2, it: 1.5, pq: 1}[v.t], peso = {gr: 0.2, it: 0.08, pq: 0.012, propio: 0}[v.t];
var kg = v.t === "propio" ? +v.kp : base * Number(v.c);
if (!(kg > 0)) return "Pon los kilos por planta.";
var tot = v.n * kg;
var r = [["Cosecha total (kg)", tot, "num"], ["Kilos por planta", kg, "num"]];
if (peso) r.push(["Pimientos aproximados", tot / peso, "int"]);
r.push(["Kilos a la semana en las 12 semanas de cosecha", tot / 12, "num"]);
if (v.mf > 0 && v.ma > 0) {
  var m2 = v.n * v.mf * v.ma;
  r.push(["Superficie que ocupan (m²)", m2, "num"], ["Plantas por metro cuadrado", 1 / (v.mf * v.ma), "num"], ["Producción por metro cuadrado (kg/m²)", tot / m2, "num"]);
}
if (v.pr > 0) r.push(["Lo que te ahorras en la tienda", tot * v.pr, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cosecha es el número de plantas por los kilos que da cada una. Como referencia orientativa, una planta de pimiento sana en un huerto al aire libre, con riego regular y bien abonada, da en una temporada:</p>
<ul>
<li>Pimiento grande o morrón (California, Lamuyo): unos 2 kg, en piezas de unos 200 g.</li>
<li>Pimiento italiano o de freír: unos 1,5 kg, en piezas de unos 80 g.</li>
<li>Pimiento pequeño (Padrón, guindilla): alrededor de 1 kg, pero en muchísimas piezas.</li>
</ul>
<p>En invernadero con ciclo largo la planta produce durante más meses y se cuenta el doble; en maceta, la mitad.</p>
<code class="formula">cosecha = plantas × kilos por planta<br>superficie = plantas × distancia entre filas × distancia entre plantas</code>
<h2>Ejemplo</h2>
<p>Diez plantas de pimiento morrón al aire libre dan unos <strong>20 kg</strong>, alrededor de 100 pimientos. Con un marco de 0,7 × 0,4 m ocupan 2,8 m² (3,6 plantas por m²), así que salen unos 7,1 kg por metro cuadrado.</p>
<h2>Cómo interpretarlo</h2>
<p>Son valores medios: la variedad, el clima, el riego y las plagas cambian mucho la cosecha. El pimiento necesita calor (por debajo de 15 °C casi no cuaja) y riego constante; si coges los pimientos en verde, la planta produce más que si los dejas madurar en rojo. Apunta lo que te dan tus plantas y usa «Mis propios kilos» en las siguientes temporadas.</p>
""",
        "faq": [
            ("¿Cuántas plantas de pimiento pongo para una familia?", "Para una familia de cuatro que come pimiento a menudo en verano, entre 6 y 10 plantas de pimiento grande o italiano suelen bastar, más 2 o 3 de Padrón si os gustan."),
            ("¿Qué marco de plantación uso?", "Lo habitual es dejar entre 60 y 80 cm entre filas y entre 35 y 50 cm entre plantas. Las variedades grandes necesitan más espacio y suelen ir entutoradas."),
            ("¿Cuánto dura la cosecha?", "En el huerto al aire libre, de mediados de verano hasta las primeras heladas o el frío de otoño: unas 10 a 14 semanas."),
        ],
        "relacionadas": ["produccion-tomatera-kilos", "huerto-metros-familia", "produccion-huerto", "plantas-por-metro-cuadrado"],
    },
    {
        "slug": "produccion-calabacin-kilos",
        "titulo": "Cuántos calabacines da una planta y cuántas plantar",
        "titulo_seo": "Producción de calabacín: kilos por planta y cuántas plantas poner para una familia",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de calabacines dan tus plantas y cuántas matas hacen falta para tu familia según lo que coméis cada semana.",
        "palabras": ["cuantos calabacines da una planta", "produccion calabacin por planta", "cuantas plantas de calabacin para una familia", "kilos de calabacin por mata", "calabacin huerto produccion", "cuantos calabacines plantar"],
        "intro": "Pon cuántas plantas tienes o piensas poner, dónde las cultivas y cuántos calabacines coméis en casa. La calculadora te dice la cosecha y cuántas plantas os hacen falta de verdad.",
        "campos": [
            {"id": "c", "etiqueta": "Dónde se cultiva", "tipo": "opciones", "valor": "4",
             "opciones": [("4", "Huerto al aire libre"), ("2", "Maceta grande (40 litros o más)"), ("propio", "Mis propios kilos por planta")]},
            {"id": "kp", "etiqueta": "Kilos por planta", "valor": 4, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"c": {"4": None, "2": None}}},
            {"id": "n", "etiqueta": "Número de plantas", "valor": 3, "paso": 1, "min": 0},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Calabacín que come cada persona a la semana", "valor": 0.25, "unidad": "kg", "paso": "any", "min": 0, "ayuda": "Un calabacín mediano pesa unos 250 g."},
            {"id": "s", "etiqueta": "Semanas de cosecha", "valor": 10, "unidad": "semanas", "paso": 1, "min": 1},
        ],
        "calculo": r"""
var kg = v.c === "propio" ? +v.kp : Number(v.c), n = +v.n, p = +v.p, cs = +v.cs, s = +v.s;
if (!(kg > 0)) return "Pon los kilos por planta.";
if (!(s >= 1)) return "Pon las semanas de cosecha.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
var nec = p * cs * s, pl = nec > 0 ? Math.ceil(nec / kg) : 0, tot = n * kg;
var r = [["Plantas que os hacen falta", pl, "int"], ["Calabacín que coméis en la temporada (kg)", nec, "num"]];
if (n > 0) {
  r.push(["Cosecha con tus plantas (kg)", tot, "num"], ["Calabacines medianos aproximados", tot / 0.25, "int"], ["Kilos a la semana", tot / s, "num"]);
  r.push([tot >= nec ? "Os sobrarán (kg)" : "Os faltarán (kg)", Math.abs(tot - nec), "num"]);
}
r.push(["Superficie para las plantas necesarias (m², a 1 × 1 m)", pl, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El calabacín es de las hortalizas más productivas del huerto: una mata sana al aire libre, bien regada y abonada, da como orientación unos 4 kg de calabacines medianos a lo largo del verano (en maceta grande, alrededor de la mitad). La cuenta es:</p>
<code class="formula">lo que coméis = personas × kg por persona y semana × semanas de cosecha<br>plantas necesarias = lo que coméis ÷ kilos por planta (redondeando hacia arriba)<br>cosecha = plantas × kilos por planta</code>
<p>Cada planta ocupa alrededor de 1 m², porque sus hojas se abren mucho.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 250 g de calabacín por persona y semana (un calabacín mediano) necesita 10 kg en 10 semanas de cosecha: con 4 kg por planta, <strong>3 plantas</strong> bastan. Con esas 3 plantas, la cosecha es de unos 12 kg, unos 48 calabacines, y os sobran unos 2 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>El error más común es plantar demasiados: en pleno verano una sola mata puede dar varios calabacines por semana. Cógelos cuando miden 15-20 cm: así la planta sigue produciendo y no se hacen enormes y fibrosos. Si se cuajan pocos frutos y se pudren pequeños, suele ser falta de polinización.</p>
""",
        "faq": [
            ("¿Cuántas plantas de calabacín pongo para dos personas?", "Con una o dos matas suele bastar. Si os gusta mucho o queréis hacer cremas y conservas, pon tres."),
            ("¿Cada cuánto se cogen los calabacines?", "En plena temporada, cada dos o tres días. Crecen muy rápido y si se te pasa una semana pueden pesar más de un kilo."),
            ("¿Se puede cultivar en maceta?", "Sí, en una maceta de 40 litros o más, con riego frecuente. Las variedades compactas o de mata baja van mejor."),
        ],
        "relacionadas": ["produccion-tomatera-kilos", "produccion-pimiento-kilos", "huerto-metros-familia", "produccion-huerto"],
    },
    {
        "slug": "lechugas-por-metro-cuadrado",
        "titulo": "Cuántas lechugas caben por metro cuadrado y cada cuánto sembrar",
        "titulo_seo": "Lechugas por metro cuadrado: marco de plantación y siembras escalonadas para tener todo el año",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas lechugas caben en tu huerto según el tipo y el marco, y cuántas sembrar en cada tanda para tener lechugas cada semana.",
        "palabras": ["cuantas lechugas por metro cuadrado", "marco plantacion lechuga", "distancia entre lechugas", "siembra escalonada lechugas", "cada cuanto sembrar lechugas", "lechugas todo el año huerto"],
        "intro": "Elige el tipo de lechuga (o pon tu marco), la superficie que tienes y cuántas lechugas coméis por semana. Verás cuántas caben y cuántas plantar en cada tanda.",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de lechuga", "tipo": "opciones", "valor": "30",
             "opciones": [("30", "Romana, iceberg o batavia (30 × 30 cm)"), ("25", "Hoja de roble, lollo o similares (25 × 25 cm)"), ("20", "Cogollos o minilechugas (20 × 20 cm)"), ("propio", "Mi propio marco de plantación")]},
            {"id": "mf", "etiqueta": "Distancia entre filas", "valor": 30, "unidad": "cm", "min": 0, "paso": "any", "segun": {"t": {"30": None, "25": None, "20": None}}},
            {"id": "ma", "etiqueta": "Distancia entre plantas de la fila", "valor": 30, "unidad": "cm", "min": 0, "paso": "any", "segun": {"t": {"30": None, "25": None, "20": None}}},
            {"id": "sup", "etiqueta": "Superficie para lechugas", "valor": 4, "unidad": "m²", "min": 0, "paso": "any"},
            {"id": "cons", "etiqueta": "Lechugas que coméis a la semana", "valor": 3, "min": 0, "paso": "any"},
            {"id": "int", "etiqueta": "Cada cuánto quieres plantar una tanda", "valor": 2, "unidad": "semanas", "min": 1, "paso": 1},
            {"id": "cic", "etiqueta": "Semanas desde que la plantas hasta que la coges", "valor": 8, "unidad": "semanas", "min": 1, "paso": 1, "ayuda": "Desde el trasplante, unas 6-8 semanas en primavera y verano y 10-12 en invierno."},
        ],
        "calculo": r"""
var a = v.t === "propio" ? +v.mf : Number(v.t), b = v.t === "propio" ? +v.ma : Number(v.t);
if (!(a > 0 && b > 0)) return "Pon las dos distancias del marco.";
var dens = 10000 / (a * b), sup = +v.sup, c = +v.cons, it = Math.round(+v.int), cic = Math.round(+v.cic);
if (!(it >= 1 && cic >= 1)) return "Pon las semanas de cada tanda y del cultivo.";
var r = [["Lechugas por metro cuadrado", dens, "num"]];
if (sup > 0) r.push(["Lechugas que caben a la vez", Math.floor(sup * dens), "int"]);
if (c > 0) {
  var tanda = Math.ceil(c * it * 1.1), suelo = c * cic, nec = suelo / dens;
  r.push(["Plantas en cada tanda (con un 10 % de margen)", tanda, "int"], ["Tandas al año", Math.floor(52 / it), "int"],
    ["Lechugas en la tierra a la vez", Math.ceil(suelo), "int"], ["Superficie que necesitas", nec, "num"]);
  if (sup > 0) r.push(["¿Te cabe?", sup >= nec ? "Sí, te sobran " + (sup - nec).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " m²" : "No: te faltan " + (nec - sup).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " m²", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada lechuga ocupa un rectángulo igual a la distancia entre filas por la distancia entre plantas. Para tener lechugas todas las semanas se planta una tanda cada pocas semanas, de modo que siempre haya unas creciendo mientras se cogen otras:</p>
<code class="formula">lechugas por m² = 10.000 ÷ (distancia entre filas en cm × distancia entre plantas en cm)<br>plantas por tanda = lechugas por semana × semanas entre tandas (+10 % de margen)<br>lechugas en la tierra = lechugas por semana × semanas de cultivo<br>superficie = lechugas en la tierra ÷ lechugas por m²</code>
<h2>Ejemplo</h2>
<p>Con lechugas romanas a 30 × 30 cm caben <strong>11 por metro cuadrado</strong>, 44 en 4 m². Si coméis 3 a la semana y plantáis cada 2 semanas, cada tanda es de 7 plantas. Con 8 semanas de cultivo tendréis unas 24 lechugas en la tierra a la vez, que ocupan 2,2 m²: os sobra sitio.</p>
<h2>Cómo interpretarlo</h2>
<p>Las distancias son orientativas: las variedades grandes necesitan más espacio y las de cortar hoja pueden ir mucho más juntas. En verano la lechuga se sube a flor (se espiga) con el calor, así que conviene elegir variedades resistentes y sembrar a la sombra; en invierno crece más despacio, y hay que alargar las semanas de cultivo. El margen del 10 % cubre las plantas que se pierden por babosas, pájaros o fallos de trasplante.</p>
""",
        "faq": [
            ("¿A qué distancia se plantan las lechugas?", "Las romanas, iceberg y batavias, a unos 30 cm en todas direcciones; las de hoja suelta, a unos 25 cm; y los cogollos, a unos 20 cm."),
            ("¿Cada cuánto siembro lechugas para tener todo el año?", "Lo más práctico es plantar una tanda pequeña cada 2 o 3 semanas. En el semillero, siembra unas semanas antes de cada trasplante."),
            ("¿Puedo poner lechugas al tresbolillo?", "Sí. Con las plantas al tresbolillo (en triángulo) caben alrededor de un 15 % más en la misma superficie con la misma distancia entre plantas."),
        ],
        "relacionadas": ["plantas-por-metro-cuadrado", "huerto-metros-familia", "semillas-huerto-sobres", "rotacion-cultivos-huerto"],
    },
    {
        "slug": "produccion-pepino-kilos",
        "titulo": "Cuántos pepinos da una planta y cuántas plantar",
        "titulo_seo": "Producción de pepino: kilos por planta y cuántas plantas poner para una familia",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de pepinos dan tus plantas y cuántas matas hacen falta para tu familia según lo que coméis cada semana.",
        "palabras": ["cuantos pepinos da una planta", "produccion pepino por planta", "cuantas plantas de pepino para una familia", "kilos de pepino por mata", "pepino huerto produccion", "cuantos pepinos plantar"],
        "intro": "Pon cuántas plantas tienes o piensas poner, cómo las cultivas y cuántos pepinos coméis en casa. Verás la cosecha y cuántas plantas os hacen falta.",
        "campos": [
            {"id": "c", "etiqueta": "Cómo se cultiva", "tipo": "opciones", "valor": "3",
             "opciones": [("3", "Huerto al aire libre, entutorado"), ("1.5", "Maceta grande (30 litros o más)"), ("propio", "Mis propios kilos por planta")]},
            {"id": "kp", "etiqueta": "Kilos por planta", "valor": 3, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"c": {"3": None, "1.5": None}}},
            {"id": "n", "etiqueta": "Número de plantas", "valor": 4, "paso": 1, "min": 0},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Pepino que come cada persona a la semana", "valor": 0.2, "unidad": "kg", "paso": "any", "min": 0, "ayuda": "Un pepino mediano pesa unos 300 g."},
            {"id": "s", "etiqueta": "Semanas de cosecha", "valor": 8, "unidad": "semanas", "paso": 1, "min": 1},
        ],
        "calculo": r"""
var kg = v.c === "propio" ? +v.kp : Number(v.c), n = +v.n, p = +v.p, cs = +v.cs, s = +v.s;
if (!(kg > 0)) return "Pon los kilos por planta.";
if (!(s >= 1)) return "Pon las semanas de cosecha.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
var nec = p * cs * s, pl = nec > 0 ? Math.ceil(nec / kg) : 0, tot = n * kg;
var r = [["Plantas que os hacen falta", pl, "int"], ["Pepino que coméis en la temporada (kg)", nec, "num"]];
if (n > 0) {
  r.push(["Cosecha con tus plantas (kg)", tot, "num"], ["Pepinos medianos aproximados", tot / 0.3, "int"], ["Kilos a la semana", tot / s, "num"]);
  r.push([tot >= nec ? "Os sobrarán (kg)" : "Os faltarán (kg)", Math.abs(tot - nec), "num"]);
}
r.push(["Superficie para las plantas necesarias (m², a 0,5 m² por planta)", pl * 0.5, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una planta de pepino sana, entutorada al aire libre y con riego regular da como orientación unos 3 kg de pepinos a lo largo del verano (en maceta, alrededor de la mitad; en invernadero profesional, bastante más). La cuenta es:</p>
<code class="formula">lo que coméis = personas × kg por persona y semana × semanas de cosecha<br>plantas necesarias = lo que coméis ÷ kilos por planta (redondeando hacia arriba)<br>cosecha = plantas × kilos por planta</code>
<p>Entutorado en vertical, cada planta ocupa alrededor de medio metro cuadrado (filas a 1 m y plantas a 50 cm).</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 200 g de pepino por persona y semana necesita 6,4 kg en 8 semanas de cosecha: con 3 kg por planta, hacen falta <strong>3 plantas</strong>. Con 4 plantas, la cosecha es de unos 12 kg, unos 40 pepinos medianos, y os sobran unos 5,6 kg para encurtidos o gazpacho.</p>
<h2>Cómo interpretarlo</h2>
<p>El pepino necesita calor, sol y agua constante: si le falta riego, los frutos amargan y se deforman. Cógelos antes de que amarilleen, porque si dejas que maduren las semillas la planta deja de producir. Las variedades pequeñas para encurtir dan más frutos, pero de menos peso.</p>
""",
        "faq": [
            ("¿Cuántas plantas de pepino pongo para dos personas?", "Con dos plantas suele bastar para tomar pepino fresco todo el verano. Si queréis hacer encurtidos, pon tres o cuatro."),
            ("¿Cada cuánto se recogen los pepinos?", "En plena temporada, cada dos o tres días. Un pepino que se pasa unos días en la planta engorda, amarillea y frena la producción."),
            ("¿Hay que entutorar el pepino?", "No es obligatorio, pero entutorado ocupa menos sitio, se airea mejor y los frutos salen más rectos y limpios."),
        ],
        "relacionadas": ["produccion-calabacin-kilos", "produccion-tomatera-kilos", "huerto-metros-familia", "produccion-huerto"],
    },
    {
        "slug": "produccion-judias-verdes-kilos",
        "titulo": "Cuántas judías verdes da un metro de fila",
        "titulo_seo": "Producción de judías verdes: kilos por metro de fila de mata baja o de enrame",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de judías verdes dan tus filas de mata baja o de enrame y cuántos metros sembrar para tu familia.",
        "palabras": ["cuantas judias da una planta", "produccion judia verde por metro", "judias de enrame produccion", "judias de mata baja produccion", "cuantas judias sembrar", "kilos de judias verdes huerto"],
        "intro": "Elige el tipo de judía, pon los metros de fila que tienes o piensas sembrar y cuántas judías coméis en casa. Verás la cosecha y los metros que os hacen falta.",
        "campos": [
            {"id": "c", "etiqueta": "Tipo de judía", "tipo": "opciones", "valor": "2",
             "opciones": [("2", "De enrame (trepadora, con cañas)"), ("0.75", "De mata baja (enana)"), ("propio", "Mis propios kilos por metro")]},
            {"id": "km", "etiqueta": "Kilos por metro de fila", "valor": 1, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"c": {"2": None, "0.75": None}}},
            {"id": "m", "etiqueta": "Metros de fila", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Judías que come cada persona a la semana", "valor": 0.25, "unidad": "kg", "paso": "any", "min": 0},
            {"id": "s", "etiqueta": "Semanas de cosecha", "valor": 8, "unidad": "semanas", "paso": 1, "min": 1, "ayuda": "La mata baja produce unas 3 o 4 semanas; la de enrame, 6 a 10."},
        ],
        "calculo": r"""
var km = v.c === "propio" ? +v.km : Number(v.c), m = +v.m, p = +v.p, cs = +v.cs, s = +v.s;
if (!(km > 0)) return "Pon los kilos por metro de fila.";
if (!(s >= 1)) return "Pon las semanas de cosecha.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
var nec = p * cs * s, mn = nec / km, tot = m * km;
var r = [["Metros de fila que os hacen falta", Math.ceil(mn * 2) / 2, "num"], ["Judías que coméis en la temporada (kg)", nec, "num"]];
if (m > 0) {
  r.push(["Cosecha con tus filas (kg)", tot, "num"], ["Kilos a la semana", tot / s, "num"], [tot >= nec ? "Os sobrarán (kg)" : "Os faltarán (kg)", Math.abs(tot - nec), "num"]);
}
var sep = km >= 1.5 ? 0.15 : 0.08;
r.push(["Plantas aproximadas para esos metros", Math.ceil(Math.ceil(mn * 2) / 2 / sep), "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las judías se siembran en fila, así que es más fácil calcular por metro de fila que por planta. Como orientación para un huerto familiar bien regado:</p>
<code class="formula">judía de enrame ≈ 2 kg por metro de fila (en 6 a 10 semanas de cosecha)<br>judía de mata baja ≈ 0,75 kg por metro de fila (en 3 o 4 semanas)<br>metros necesarios = personas × kg por persona y semana × semanas ÷ kg por metro</code>
<p>Con filas de enrame separadas 1 m, salen unos 2 kg/m²; con filas de mata baja a 50 cm, alrededor de 1,5 kg/m².</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 250 g de judías por persona y semana durante 8 semanas necesita 8 kg. Con judía de enrame, a 2 kg por metro, bastan <strong>4 metros de fila</strong>, unas 27 plantas a 15 cm. Con 6 metros, la cosecha es de unos 12 kg y os sobran 4 kg para congelar.</p>
<h2>Cómo interpretarlo</h2>
<p>La judía de enrame produce más y durante más tiempo, pero necesita cañas o mallas de 2 m. La de mata baja es más rápida y no necesita tutores, pero da casi toda la cosecha en pocas semanas: para tener judías todo el verano, siémbrala de forma escalonada cada tres semanas. Recógelas tiernas, antes de que se marque el grano, y la planta seguirá dando.</p>
""",
        "faq": [
            ("¿Qué produce más, la judía de enrame o la de mata baja?", "La de enrame: por metro de fila suele dar el doble o más, porque crece en altura y produce durante más semanas."),
            ("¿Cuántas semillas pongo por metro?", "En mata baja, una semilla cada 5-8 cm o golpes de 3-4 semillas cada 30 cm. En enrame, 2-3 semillas al pie de cada caña, con las cañas a unos 30-40 cm."),
            ("¿Cuánto tardan en dar judías?", "La mata baja empieza a producir a los 50-60 días de la siembra; la de enrame, a los 60-70 días."),
        ],
        "relacionadas": ["produccion-huerto", "huerto-metros-familia", "tutores-tomateras-canas", "produccion-pepino-kilos"],
    },
    {
        "slug": "produccion-berenjena-kilos",
        "titulo": "Cuántas berenjenas da una planta y cuántas plantar",
        "titulo_seo": "Producción de berenjena: kilos por planta y cuántas plantas poner para una familia",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de berenjenas dan tus plantas y cuántas matas hacen falta para tu familia según lo que coméis cada semana.",
        "palabras": ["cuantas berenjenas da una planta", "produccion berenjena por planta", "cuantas plantas de berenjena para una familia", "kilos de berenjena por mata", "berenjena huerto produccion", "cuantas berenjenas plantar"],
        "intro": "Pon cuántas plantas tienes o piensas poner, cómo las cultivas y cuántas berenjenas coméis en casa. Verás la cosecha y cuántas plantas os hacen falta.",
        "campos": [
            {"id": "c", "etiqueta": "Cómo se cultiva", "tipo": "opciones", "valor": "3",
             "opciones": [("3", "Huerto al aire libre"), ("1.5", "Maceta grande (30 litros o más)"), ("propio", "Mis propios kilos por planta")]},
            {"id": "kp", "etiqueta": "Kilos por planta", "valor": 3, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"c": {"3": None, "1.5": None}}},
            {"id": "n", "etiqueta": "Número de plantas", "valor": 4, "paso": 1, "min": 0},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Berenjena que come cada persona a la semana", "valor": 0.25, "unidad": "kg", "paso": "any", "min": 0, "ayuda": "Una berenjena mediana pesa unos 250 g."},
            {"id": "s", "etiqueta": "Semanas de cosecha", "valor": 10, "unidad": "semanas", "paso": 1, "min": 1},
        ],
        "calculo": r"""
var kg = v.c === "propio" ? +v.kp : Number(v.c), n = +v.n, p = +v.p, cs = +v.cs, s = +v.s;
if (!(kg > 0)) return "Pon los kilos por planta.";
if (!(s >= 1)) return "Pon las semanas de cosecha.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
var nec = p * cs * s, pl = nec > 0 ? Math.ceil(nec / kg) : 0, tot = n * kg;
var r = [["Plantas que os hacen falta", pl, "int"], ["Berenjena que coméis en la temporada (kg)", nec, "num"]];
if (n > 0) {
  r.push(["Cosecha con tus plantas (kg)", tot, "num"], ["Berenjenas medianas aproximadas", tot / 0.25, "int"], ["Kilos a la semana", tot / s, "num"]);
  r.push([tot >= nec ? "Os sobrarán (kg)" : "Os faltarán (kg)", Math.abs(tot - nec), "num"]);
}
r.push(["Superficie para las plantas necesarias (m², a 0,5 m² por planta)", pl * 0.5, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una berenjena sana al aire libre, con sol, calor y riego regular, da como orientación unos 3 kg de frutos en la temporada, entre 8 y 15 berenjenas según la variedad (en maceta, alrededor de la mitad). La cuenta es:</p>
<code class="formula">lo que coméis = personas × kg por persona y semana × semanas de cosecha<br>plantas necesarias = lo que coméis ÷ kilos por planta (redondeando hacia arriba)<br>cosecha = plantas × kilos por planta</code>
<p>Con un marco habitual de unos 60 cm entre plantas y 80 cm entre filas, cada planta ocupa alrededor de medio metro cuadrado.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 250 g de berenjena por persona y semana necesita 10 kg en 10 semanas de cosecha: con 3 kg por planta, hacen falta <strong>4 plantas</strong>. Con 4 plantas, la cosecha es de unos 12 kg, unas 48 berenjenas medianas, y os sobran unos 2 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>La berenjena es de las hortalizas que más calor necesita: no la plantes hasta que las noches pasen de 15 °C y no esperes cosecha buena en veranos frescos. Recógelas cuando la piel esté brillante; si se vuelve mate y las semillas oscurecen, amargan y la planta produce menos. Son valores orientativos: el suelo, el clima y la variedad cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántas plantas de berenjena pongo para dos personas?", "Con dos o tres plantas suele bastar para comer berenjena fresca todo el verano."),
            ("¿Cuándo se recogen las berenjenas?", "Cuando han alcanzado su tamaño y la piel brilla. Córtalas con tijera dejando un trozo de rabo, porque el tallo es duro."),
            ("¿Hay que entutorar la berenjena?", "Conviene ponerle una caña, porque con el peso de los frutos las ramas se tumban o se parten."),
        ],
        "relacionadas": ["produccion-pimiento-kilos", "produccion-tomatera-kilos", "huerto-metros-familia", "produccion-huerto"],
    },
    {
        "slug": "produccion-cebolla-kilos",
        "titulo": "Cuántas cebollas da un metro cuadrado y cuántas plantar",
        "titulo_seo": "Producción de cebolla: kilos por metro cuadrado y cuántas plantar para todo el año",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de cebollas salen de tu bancal y cuántos metros y plantones hacen falta para tener cebolla en casa los meses que quieras.",
        "palabras": ["cuantas cebollas por metro cuadrado", "produccion cebolla por metro", "cuantas cebollas plantar", "kilos de cebolla por m2", "cebolla huerto produccion", "cuantos plantones de cebolla"],
        "intro": "Pon los metros cuadrados que tienes o piensas dedicar a la cebolla, cuántas coméis en casa y cuántas semanas quieres cubrir, contando las que guardas.",
        "campos": [
            {"id": "c", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "3.5",
             "opciones": [("3.5", "Huerto familiar con buen riego (unos 3,5 kg/m²)"), ("2", "Suelo pobre o poco riego (unos 2 kg/m²)"), ("propio", "Mis propios kilos por metro cuadrado")]},
            {"id": "km", "etiqueta": "Kilos por metro cuadrado", "valor": 3.5, "paso": "any", "min": 0, "unidad": "kg/m²",
             "segun": {"c": {"3.5": None, "2": None}}},
            {"id": "m2", "etiqueta": "Superficie de cebollas", "valor": 6, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Cebolla que come cada persona a la semana", "valor": 0.2, "unidad": "kg", "paso": "any", "min": 0, "ayuda": "Una cebolla mediana pesa unos 150 g."},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 30, "unidad": "semanas", "paso": 1, "min": 1, "ayuda": "Bien curadas, las cebollas de guarda aguantan de 6 a 8 meses."},
        ],
        "calculo": r"""
var km = v.c === "propio" ? +v.km : Number(v.c), m2 = +v.m2, p = +v.p, cs = +v.cs, s = +v.s;
if (!(km > 0)) return "Pon los kilos por metro cuadrado.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
var nec = p * cs * s, sup = nec / km, tot = m2 * km;
var r = [["Superficie que os hace falta (m²)", sup, "num"], ["Plantones para esa superficie (a 30 por m²)", Math.ceil(sup * 30), "int"], ["Cebolla que coméis en ese tiempo (kg)", nec, "num"]];
if (m2 > 0) {
  r.push(["Cosecha con tu superficie (kg)", tot, "num"], ["Cebollas medianas aproximadas", tot / 0.15, "int"], ["Plantones para tu superficie", Math.ceil(m2 * 30), "int"],
    ["Semanas que os dura la cosecha", p * cs > 0 ? tot / (p * cs) : 0, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un huerto familiar, la cebolla plantada a unos 10-15 cm en filas de 25-30 cm da como orientación entre 2 y 4 kg por metro cuadrado, unas 30 cebollas de 100 a 150 g. La cuenta es:</p>
<code class="formula">lo que coméis = personas × kg por persona y semana × semanas<br>superficie necesaria = lo que coméis ÷ kg por m²<br>plantones = superficie × 30</code>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 200 g de cebolla por persona y semana y quiere cubrir 30 semanas necesita 24 kg. Con 3,5 kg/m² hacen falta <strong>unos 6,9 m²</strong>, unos 206 plantones. Con 6 m² cosecharíais 21 kg, cebolla para unas 26 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>Para que la cebolla aguante meses, elige variedades de guarda, deja de regar cuando las hojas empiecen a doblarse y cúrala al sol o a la sombra unos días antes de guardarla en un sitio seco y ventilado. Las cebollas tiernas o de verdeo se comen enseguida y no se guardan. Son valores orientativos: el suelo, el riego y la variedad cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántas cebollas caben en un metro cuadrado?", "Unas 30 si las plantas a 10-15 cm en filas de 25-30 cm. Más juntas salen más pequeñas."),
            ("¿Cuándo se plantan las cebollas?", "Depende de la variedad: las de día corto se plantan en otoño y las de día largo, en primavera. Mira lo que pone el sobre o el semillero."),
            ("¿Cuánto duran las cebollas guardadas?", "Las variedades de guarda, bien curadas y en un lugar seco, fresco y oscuro, aguantan de 6 a 8 meses."),
        ],
        "relacionadas": ["huerto-metros-familia", "rotacion-cultivos-huerto", "produccion-huerto", "produccion-tomatera-kilos"],
    },
    {
        "slug": "produccion-sandia-melon-kilos",
        "titulo": "Cuántas sandías o melones da una planta y cuántas poner",
        "titulo_seo": "Producción de sandía y melón: frutos y kilos por planta y cuántas plantas poner",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas sandías o melones y cuántos kilos dan tus plantas, cuánto sitio ocupan y cuántas matas hacen falta para tu familia.",
        "palabras": ["cuantas sandias da una planta", "cuantos melones da una planta", "produccion sandia por planta", "produccion melon por planta", "cuantas plantas de sandia poner", "cuantas plantas de melon para una familia"],
        "intro": "Elige el cultivo, pon cuántas plantas tienes o piensas poner y cuánta fruta coméis en casa. Verás la cosecha, el sitio que ocupan y cuántas plantas os hacen falta.",
        "campos": [
            {"id": "c", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "sandia",
             "opciones": [("sandia", "Sandía (unos 3 frutos de 6 kg por planta)"), ("melon", "Melón (unos 4 frutos de 1,8 kg por planta)"), ("propio", "Mis propios datos")]},
            {"id": "fr", "etiqueta": "Frutos por planta", "valor": 3, "paso": "any", "min": 0,
             "segun": {"c": {"sandia": None, "melon": None}}},
            {"id": "pf", "etiqueta": "Peso de cada fruto", "valor": 6, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"c": {"sandia": None, "melon": None}}},
            {"id": "n", "etiqueta": "Número de plantas", "valor": 3, "paso": 1, "min": 0},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Fruta que come cada persona a la semana", "valor": 1, "unidad": "kg", "paso": "any", "min": 0},
            {"id": "s", "etiqueta": "Semanas de cosecha", "valor": 6, "unidad": "semanas", "paso": 1, "min": 1},
        ],
        "calculo": r"""
var D = {sandia: [3, 6, 3], melon: [4, 1.8, 1.5]};
var d = v.c === "propio" ? [+v.fr, +v.pf, 2] : D[v.c];
if (!d) return "Elige el cultivo.";
var fr = d[0], pf = d[1], esp = d[2], n = +v.n, p = +v.p, cs = +v.cs, s = +v.s;
if (!(fr > 0)) return "Pon los frutos por planta.";
if (!(pf > 0)) return "Pon el peso de cada fruto.";
if (!(s >= 1)) return "Pon las semanas de cosecha.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
var kg = fr * pf, nec = p * cs * s, pl = nec > 0 ? Math.ceil(nec / kg) : 0, tot = n * kg;
var r = [["Plantas que os hacen falta", pl, "int"], ["Fruta que coméis en la temporada (kg)", nec, "num"], ["Kilos por planta", kg, "num"]];
if (n > 0) {
  r.push(["Cosecha con tus plantas (kg)", tot, "num"], ["Frutos aproximados", n * fr, "int"]);
  r.push([tot >= nec ? "Os sobrarán (kg)" : "Os faltarán (kg)", Math.abs(tot - nec), "num"]);
}
r.push(["Superficie para las plantas necesarias (m², a " + String(esp).replace(".", ",") + " m² por planta)", pl * esp, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Como orientación para un huerto familiar, una planta de sandía bien regada da unas 3 sandías de unos 6 kg (unos 18 kg), y una de melón, unos 4 melones de 1,8 kg (unos 7 kg). La cuenta es:</p>
<code class="formula">kilos por planta = frutos por planta × peso de cada fruto<br>lo que coméis = personas × kg por persona y semana × semanas de cosecha<br>plantas necesarias = lo que coméis ÷ kilos por planta (redondeando hacia arriba)</code>
<p>Las dos rastrean mucho: la sandía necesita unos 3 m² por planta (por ejemplo, 2 m entre filas y 1,5 m entre plantas) y el melón, unos 1,5 m². Con tus propios datos, la calculadora cuenta 2 m² por planta.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 1 kg de sandía por persona y semana durante 6 semanas necesita 24 kg: con 18 kg por planta, hacen falta <strong>2 plantas</strong>, en unos 6 m². Con 3 plantas cosecharíais unas 9 sandías, 54 kg, y os sobrarían 30 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Si quieres sandías más grandes, deja solo 2 o 3 frutos por planta y quita el resto cuando sean pequeños. La sandía está madura cuando el zarcillo junto al fruto se seca y la mancha donde apoya pasa de blanca a amarilla; el melón, cuando huele y el pedúnculo se agrieta o se suelta. Son valores orientativos: el clima, el riego y la variedad cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántas sandías da una planta?", "Entre 2 y 4 en un huerto familiar. Las variedades pequeñas, tipo mini, pueden dar más frutos de 2 a 3 kg."),
            ("¿Cuántos melones da una mata?", "Entre 3 y 6, según la variedad y el cuidado. Los piel de sapo suelen dar menos frutos y más grandes que los cantalupos."),
            ("¿Se pueden cultivar en maceta?", "Solo variedades pequeñas y en macetas grandes, de 40 litros o más, con un enrejado para que trepen. La cosecha será menor."),
        ],
        "relacionadas": ["produccion-calabacin-kilos", "produccion-pepino-kilos", "huerto-metros-familia", "produccion-huerto"],
    },
    {
        "slug": "produccion-ajo-kilos",
        "titulo": "Cuántos ajos da un metro cuadrado y cuántos dientes plantar",
        "titulo_seo": "Producción de ajo: kilos por metro cuadrado y cuántos dientes plantar para todo el año",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos y cabezas de ajo salen de tu bancal y cuántos metros, dientes y cabezas de siembra hacen falta para tener ajo todo el año.",
        "palabras": ["cuantos ajos por metro cuadrado", "produccion ajo por metro", "cuantos dientes de ajo plantar", "kilos de ajo por m2", "ajo huerto produccion", "cuantas cabezas de ajo sembrar", "marco plantacion ajo"],
        "intro": "Pon los metros cuadrados que tienes o piensas dedicar al ajo, cuántos sois en casa, cuánto ajo coméis y cuántas semanas quieres cubrir con la cosecha.",
        "campos": [
            {"id": "c", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "1.2",
             "opciones": [("1.2", "Huerto familiar con buen suelo (unos 1,2 kg/m²)"), ("0.7", "Suelo pobre o poco riego (unos 0,7 kg/m²)"), ("propio", "Mis propios kilos por metro cuadrado")]},
            {"id": "km", "etiqueta": "Kilos por metro cuadrado", "valor": 1.2, "paso": "any", "min": 0, "unidad": "kg/m²",
             "segun": {"c": {"1.2": None, "0.7": None}}},
            {"id": "m2", "etiqueta": "Superficie de ajos", "valor": 4, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Ajo que come cada persona a la semana", "valor": 40, "unidad": "g", "paso": "any", "min": 0, "ayuda": "Una cabeza mediana pesa unos 50 g y un diente, de 4 a 6 g."},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 52, "unidad": "semanas", "paso": 1, "min": 1, "ayuda": "Bien secos y colgados, los ajos aguantan de 6 a 10 meses según la variedad."},
        ],
        "calculo": r"""
var km = v.c === "propio" ? +v.km : Number(v.c), m2 = +v.m2, p = +v.p, cs = +v.cs / 1000, s = +v.s;
if (!(km > 0)) return "Pon los kilos por metro cuadrado.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "El ajo por persona no puede ser negativo.";
var nec = p * cs * s, sup = nec / km, dpm = 25;
var r = [["Superficie que os hace falta (m²)", sup, "num"], ["Dientes que plantar para esa superficie (a 25 por m²)", Math.ceil(sup * dpm), "int"],
  ["Cabezas de siembra para esa superficie (unos 10 dientes cada una)", Math.ceil(sup * dpm / 10), "int"], ["Ajo que coméis en ese tiempo (kg)", nec, "num"]];
if (m2 > 0) {
  var tot = m2 * km;
  r.push(["Cosecha con tu superficie (kg)", tot, "num"], ["Cabezas aproximadas que cosecharás", tot / 0.05, "int"], ["Dientes para tu superficie", Math.ceil(m2 * dpm), "int"],
    ["Semanas que os dura la cosecha", p * cs > 0 ? tot / (p * cs) : 0, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un huerto familiar, el ajo se planta diente a diente a unos 10-15 cm en filas separadas 25-30 cm, unos 25 dientes por metro cuadrado. Cada diente da una cabeza de 40 a 60 g, así que, como orientación, salen entre 0,7 y 1,5 kg por metro cuadrado. La cuenta es:</p>
<code class="formula">lo que coméis = personas × kg por persona y semana × semanas<br>superficie necesaria = lo que coméis ÷ kg por m²<br>dientes = superficie × 25 · cabezas de siembra = dientes ÷ 10</code>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 40 g de ajo por persona y semana y quiere tener todo el año necesita 4 × 0,04 × 52 = 8,32 kg. Con 1,2 kg/m² hacen falta <strong>unos 6,9 m²</strong>, 174 dientes, que salen de unas 18 cabezas. Con 4 m² cosecharíais 4,8 kg, ajo para unas 30 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>Planta solo los dientes grandes de fuera de la cabeza, que dan cabezas más grandes, y usa ajo de siembra sano en lugar del del supermercado, que puede venir tratado para que no brote o no estar adaptado a tu clima. En la mayor parte de España se planta en otoño y se cosecha a principios de verano, cuando las hojas de abajo se secan. Para la próxima temporada, guarda de la cosecha las mejores cabezas. Son valores orientativos: el suelo, el clima y la variedad cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántos dientes de ajo caben en un metro cuadrado?", "Unos 25 si los plantas a 10-15 cm en filas de 25-30 cm. Si los aprietas más, las cabezas salen más pequeñas."),
            ("¿Cuántos kilos de ajo salen de un metro cuadrado?", "En un huerto familiar, entre 0,7 y 1,5 kg, unas 15 a 30 cabezas medianas."),
            ("¿Cuándo se plantan los ajos?", "En la mayor parte de España, de octubre a diciembre, para cosecharlos en junio o julio. En zonas muy frías se pueden plantar a finales de invierno."),
        ],
        "relacionadas": ["produccion-cebolla-kilos", "huerto-metros-familia", "densidad-siembra-cultivos", "calendario-siembra-cosecha"],
    },
    {
        "slug": "produccion-guisantes-habas-kilos",
        "titulo": "Cuántos guisantes o habas da un metro de fila y cuántos sembrar",
        "titulo_seo": "Producción de guisantes y habas: kilos por metro de fila y cuántas semillas sembrar",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de vainas y de grano desgranado salen de tus filas de guisantes o habas, y cuántos metros y semillas hacen falta.",
        "palabras": ["cuantos guisantes por metro", "produccion guisantes huerto", "cuantas habas por metro", "produccion habas huerto", "kilos de habas por planta", "cuantas semillas de guisante sembrar", "cuantas habas sembrar"],
        "intro": "Elige el cultivo y pon los metros de fila que tienes o piensas sembrar. Si quieres saber cuánto sembrar, pon también los kilos de grano desgranado que te gustaría cosechar.",
        "campos": [
            {"id": "cu", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "guisante",
             "opciones": [("guisante", "Guisantes"), ("haba", "Habas")]},
            {"id": "c", "etiqueta": "Condiciones", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Huerto familiar con buen suelo y riego"), ("0.6", "Suelo pobre, poco riego o mal año")]},
            {"id": "m", "etiqueta": "Metros de fila", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "q", "etiqueta": "Grano desgranado que quieres cosechar", "valor": 3, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
var C = { guisante: [0.8, 0.4, 20, 0.25], haba: [1.2, 0.3, 8, 2] };
var c = C[v.cu], f = Number(v.c), m = +v.m, q = +v.q || 0;
if (!c) return "Elige el cultivo.";
if (!(f > 0)) return "Elige las condiciones.";
if (m < 0 || q < 0) return "Los metros y los kilos no pueden ser negativos.";
if (!(m > 0 || q > 0)) return "Pon los metros de fila o los kilos que quieres cosechar.";
var kv = c[0] * f, kg = kv * c[1], r = [];
if (m > 0) r.push(["Vainas que cosecharás (kg)", kv * m, "num"], ["Grano desgranado (kg)", kg * m, "num"], ["Semillas para tus metros", Math.ceil(m * c[2]), "int"], ["Peso de esas semillas (g)", m * c[2] * c[3], "num"]);
if (q > 0) { var mq = q / kg; r.push(["Metros de fila para " + q + " kg de grano", mq, "num"], ["Semillas para esos metros", Math.ceil(mq * c[2]), "int"], ["Vainas que tendrás que desgranar (kg)", q / c[1], "num"]); }
r.push(["Rendimiento por metro de fila (kg de vaina)", kv, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Como orientación, en un huerto familiar con buen suelo y riego, una fila de guisantes da unos 0,8 kg de vainas frescas por metro, y una de habas, unos 1,2 kg. Al desgranarlas, el grano pesa alrededor del 40 % de la vaina en el guisante y del 30 % en la haba. La cuenta es:</p>
<code class="formula">vainas = metros × kg de vaina por metro<br>grano = vainas × fracción de grano<br>metros necesarios = kg de grano que quieres ÷ kg de grano por metro</code>
<p>Para las semillas se usa una siembra típica: guisantes cada 5 cm (20 por metro, de unos 0,25 g cada una) y habas a golpes de 2 semillas cada 25 cm (8 por metro, de unos 2 g cada una).</p>
<h2>Ejemplo</h2>
<p>Diez metros de guisantes en buenas condiciones dan unos 8 kg de vainas y <strong>3,2 kg de guisantes desgranados</strong>, y hacen falta 200 semillas, unos 50 g. Para cosechar 3 kg de grano bastan 9,4 metros de fila.</p>
<h2>Cómo interpretarlo</h2>
<p>Los guisantes y las habas se siembran en otoño o a finales de invierno, según la zona, y se cosechan en primavera. Recoger las vainas a menudo, cuando están tiernas, hace que la planta siga dando más. Además, como todas las leguminosas, dejan nitrógeno en el suelo, así que van bien antes de un cultivo exigente como el tomate o la calabaza. Son valores orientativos: la variedad, el clima y el riego cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántos guisantes salen de un metro de fila?", "En un huerto familiar, de 0,5 a 1 kg de vainas, que se quedan en unos 200 a 400 g de guisantes desgranados."),
            ("¿Cuántas habas da una planta?", "Una planta de haba suele dar de 150 a 300 g de vainas, según la variedad y el año. Con 8 semillas por metro salen alrededor de 1,2 kg de vaina por metro."),
            ("¿A qué distancia se siembran las habas?", "Es habitual sembrarlas a golpes de 2 o 3 semillas cada 20-30 cm, en filas separadas de 50 a 70 cm."),
        ],
        "relacionadas": ["produccion-ajo-kilos", "huerto-metros-familia", "rotacion-cultivos-huerto", "densidad-siembra-cultivos"],
    },
    {
        "slug": "produccion-puerro-kilos",
        "titulo": "Cuántos puerros da un metro cuadrado y cuántos plantones poner",
        "titulo_seo": "Producción de puerro: kilos por metro cuadrado y cuántos plantones poner",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos y puerros salen de tu bancal y cuántos metros y plantones necesitas para tener puerros las semanas que quieras.",
        "palabras": ["cuantos puerros por metro cuadrado", "produccion puerro por m2", "cuantos plantones de puerro", "kilos de puerro por metro", "marco plantacion puerro", "puerros huerto produccion", "cuantos puerros plantar"],
        "intro": "Pon los metros cuadrados que tienes o piensas dedicar a los puerros, cuántos sois en casa, cuántos puerros coméis y cuántas semanas quieres cubrir.",
        "campos": [
            {"id": "c", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "3", "opciones": [("3", "Huerto familiar con buen suelo (unos 3 kg/m²)"), ("2", "Suelo pobre o poco riego (unos 2 kg/m²)"), ("propio", "Mis propios kilos por metro cuadrado")]},
            {"id": "km", "etiqueta": "Kilos por metro cuadrado", "valor": 3, "paso": "any", "min": 0, "unidad": "kg/m²", "segun": {"c": {"3": None, "2": None}}},
            {"id": "m2", "etiqueta": "Superficie de puerros", "valor": 3, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Puerros que come cada persona a la semana", "valor": 1, "paso": "any", "min": 0, "ayuda": "Un puerro mediano limpio pesa unos 150 g."},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 20, "unidad": "semanas", "paso": 1, "min": 1, "ayuda": "El puerro aguanta en la tierra varios meses y se va cosechando cuando hace falta."},
        ],
        "calculo": r"""
var km = v.c === "propio" ? +v.km : Number(v.c), m2 = +v.m2, p = +v.p, cs = +v.cs, s = +v.s, pp = 0.15, ppm = 20;
if (!(km > 0)) return "Pon los kilos por metro cuadrado.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "Los puerros por persona no pueden ser negativos.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
var np = p * cs * s, kg = np * pp, sup = kg / km;
var r = [["Superficie que os hace falta (m²)", sup, "num"], ["Plantones para esa superficie (a 20 por m², con un 10 % de reserva)", Math.ceil(sup * ppm * 1.1), "int"],
  ["Puerros que coméis en ese tiempo", np, "int"], ["Kilos que coméis en ese tiempo", kg, "num"]];
if (m2 > 0) { var tot = m2 * km;
  r.push(["Cosecha con tu superficie (kg)", tot, "num"], ["Puerros aproximados con tu superficie", tot / pp, "int"], ["Plantones para tu superficie (con un 10 % de reserva)", Math.ceil(m2 * ppm * 1.1), "int"],
    ["Semanas que os dura la cosecha", p * cs > 0 ? tot / pp / (p * cs) : 0, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un huerto familiar, los puerros se trasplantan a unos 12-15 cm en filas separadas 30-40 cm: unos 20 por metro cuadrado. Un puerro bien desarrollado y limpio pesa de 100 a 250 g, así que, como orientación, salen de 2 a 4 kg por metro cuadrado. Se toma un peso medio de 150 g por puerro:</p>
<code class="formula">puerros que coméis = personas × puerros por persona y semana × semanas<br>superficie = puerros × 0,15 kg ÷ kg por m²<br>plantones = superficie × 20 × 1,1</code>
<p>El 10 % de más cubre los plantones que no agarran o salen débiles.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come un puerro por persona a la semana durante 20 semanas necesita 80 puerros, unos 12 kg. Con 3 kg/m² hacen falta <strong>4 m²</strong> y unos 88 plantones. Con 3 m² cosecharíais unos 9 kg, 60 puerros: para 15 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>El puerro es de los cultivos más agradecidos del huerto de invierno: se planta en verano o a principios de otoño y se va arrancando de otoño a primavera según se necesita. Para que tenga mucha parte blanca, se planta en un surco hondo y se aporca (se arrima tierra al tallo) un par de veces. Son valores orientativos: el suelo, el clima, la variedad y el riego cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántos puerros caben en un metro cuadrado?", "Unos 20 si los plantas a 12-15 cm en filas de 30-40 cm. Más juntos salen más finos."),
            ("¿Cuánto tarda un puerro en estar listo?", "De 4 a 6 meses desde el trasplante según la variedad. Los de otoño son más rápidos y los de invierno aguantan más el frío."),
            ("¿Cómo se consigue más parte blanca?", "Plantándolo hondo y aporcándolo: al tapar el tallo con tierra no le da la luz y queda blanco y tierno."),
        ],
        "relacionadas": ["produccion-cebolla-kilos", "produccion-ajo-kilos", "huerto-metros-familia", "densidad-siembra-cultivos"],
    },
    {
        "slug": "produccion-zanahoria-kilos",
        "titulo": "Cuántas zanahorias da un metro cuadrado y cuántas semillas sembrar",
        "titulo_seo": "Producción de zanahoria: kilos por metro cuadrado y cuántas semillas sembrar",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de zanahorias salen de tu bancal, cuántos metros necesitas para tu familia y cuántos gramos de semilla sembrar.",
        "palabras": ["cuantas zanahorias por metro cuadrado", "produccion zanahoria por m2", "cuantas semillas de zanahoria", "kilos de zanahoria por metro", "gramos semilla zanahoria m2", "zanahorias huerto produccion", "marco siembra zanahoria"],
        "intro": "Pon los metros cuadrados que tienes o piensas dedicar a las zanahorias, cuántos sois en casa, cuántas coméis y cuántas semanas quieres cubrir.",
        "campos": [
            {"id": "c", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "3", "opciones": [("3", "Huerto familiar con suelo suelto y profundo (unos 3 kg/m²)"), ("1.5", "Suelo pesado o pedregoso (unos 1,5 kg/m²)"), ("propio", "Mis propios kilos por metro cuadrado")]},
            {"id": "km", "etiqueta": "Kilos por metro cuadrado", "valor": 3, "paso": "any", "min": 0, "unidad": "kg/m²", "segun": {"c": {"3": None, "1.5": None}}},
            {"id": "m2", "etiqueta": "Superficie de zanahorias", "valor": 2, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Zanahoria que come cada persona a la semana", "valor": 250, "paso": "any", "min": 0, "unidad": "g", "ayuda": "Una zanahoria mediana pesa unos 80 g."},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 12, "unidad": "semanas", "paso": 1, "min": 1},
        ],
        "calculo": r"""
var km = v.c === "propio" ? +v.km : Number(v.c), m2 = +v.m2, p = +v.p, cs = +v.cs / 1000, s = +v.s, pz = 0.08, gm = 1;
if (!(km > 0)) return "Pon los kilos por metro cuadrado.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "La zanahoria por persona no puede ser negativa.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
var kg = p * cs * s, sup = kg / km;
var r = [["Superficie que os hace falta (m²)", sup, "num"], ["Semilla para esa superficie (g, a 1 g por m²)", sup * gm, "num"],
  ["Zanahorias que coméis en ese tiempo", kg / pz, "int"], ["Kilos que coméis en ese tiempo", kg, "num"]];
if (m2 > 0) { var tot = m2 * km;
  r.push(["Cosecha con tu superficie (kg)", tot, "num"], ["Zanahorias aproximadas con tu superficie", tot / pz, "int"], ["Semilla para tu superficie (g)", m2 * gm, "num"],
    ["Semanas que os dura la cosecha", p * cs > 0 ? tot / (p * cs) : 0, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La zanahoria se siembra directamente en filas separadas 20-30 cm y, cuando nacen, se aclaran para dejar una planta cada 4-6 cm: de 50 a 80 plantas por metro cuadrado. Con zanahorias de 60 a 100 g salen, como orientación, de 1,5 a 4 kg por metro cuadrado. Un gramo de semilla tiene de 600 a 900 semillas; se calcula 1 g por metro cuadrado porque no todas nacen y luego se aclara:</p>
<code class="formula">lo que coméis = personas × kg por persona y semana × semanas<br>superficie = lo que coméis ÷ kg por m²<br>semilla = superficie × 1 g</code>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 250 g de zanahoria por persona a la semana durante 12 semanas necesita 4 × 0,25 × 12 = 12 kg. Con 3 kg/m² hacen falta <strong>4 m²</strong> y unos 4 g de semilla. Con 2 m² cosecharíais 6 kg, unas 75 zanahorias, para 6 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>Para tener zanahorias seguidas, mejor sembrar poco cada 3 o 4 semanas que todo de golpe. Necesitan tierra suelta y sin piedras, sin estiércol fresco (se bifurcan), y riego constante mientras germinan, que tarda dos o tres semanas. Las zanahorias tempranas o redondas dan menos kilos; las de invierno, más largas, más. Son valores orientativos.</p>
""",
        "faq": [
            ("¿Cuántas zanahorias caben en un metro cuadrado?", "De 50 a 80, con filas a 20-30 cm y una planta cada 4-6 cm después de aclarar. Si no aclaras, salen muchas pero finas y torcidas."),
            ("¿Cuánta semilla de zanahoria necesito?", "Alrededor de 1 g por metro cuadrado. Un sobre de 5 g da para unos 5 m²."),
            ("¿Cuánto tarda la zanahoria en estar lista?", "De 2 a 4 meses desde la siembra según la variedad y la época del año."),
        ],
        "relacionadas": ["produccion-cebolla-kilos", "densidad-siembra-cultivos", "huerto-metros-familia", "calendario-siembra-cosecha"],
    },
    {
        "slug": "produccion-espinaca-acelga-kilos",
        "titulo": "Cuántas espinacas o acelgas da un metro cuadrado y cuántas plantas poner",
        "titulo_seo": "Producción de espinacas y acelgas: kilos por metro cuadrado y cuántas plantas poner",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de espinacas o de acelgas salen de tu bancal, cuántos metros necesitas para tu familia y cuántas plantas poner.",
        "palabras": ["cuantas acelgas por metro cuadrado", "produccion acelga por m2", "cuantas espinacas por metro cuadrado", "produccion espinaca huerto", "kilos de acelga por planta", "cuantas plantas de acelga poner", "marco plantacion acelga"],
        "intro": "Elige el cultivo, pon los metros cuadrados que tienes, cuántos sois en casa y cuánta verdura coméis. En la acelga y la espinaca se van cortando las hojas de fuera durante semanas.",
        "campos": [
            {"id": "cul", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "acelga", "opciones": [("acelga", "Acelga (unos 4 kg/m² en toda la temporada, 9 plantas por m²)"), ("espinaca", "Espinaca (unos 1,5 kg/m², 30 plantas por m²)")]},
            {"id": "pr", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "1", "opciones": [("1", "Normal, con buen suelo y riego"), ("0.6", "Bajo: suelo pobre, poco riego o mucho calor"), ("propio", "Mis propios kilos por metro cuadrado")]},
            {"id": "km", "etiqueta": "Kilos por metro cuadrado", "valor": 3, "paso": "any", "min": 0, "unidad": "kg/m²", "segun": {"pr": {"1": None, "0.6": None}}},
            {"id": "m2", "etiqueta": "Superficie", "valor": 2, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Verdura que come cada persona a la semana", "valor": 300, "paso": "any", "min": 0, "unidad": "g", "ayuda": "Una ración de acelgas o espinacas son unos 200-250 g en crudo."},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 12, "unidad": "semanas", "paso": 1, "min": 1},
        ],
        "calculo": r"""
var D = { acelga: [4, 9, "acelgas"], espinaca: [1.5, 30, "espinacas"] }, d = D[v.cul];
if (!d) return "Elige el cultivo.";
var km = v.pr === "propio" ? +v.km : d[0] * Number(v.pr), m2 = +v.m2, p = +v.p, cs = +v.cs / 1000, s = +v.s;
if (!(km > 0)) return "Pon los kilos por metro cuadrado.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "La verdura por persona no puede ser negativa.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
var kg = p * cs * s, sup = kg / km;
var r = [["Superficie que os hace falta (m²)", sup, "num"], ["Plantas de " + d[2] + " para esa superficie", Math.ceil(sup * d[1]), "int"],
  ["Kilos que coméis en ese tiempo", kg, "num"], ["Kilos por metro cuadrado usados", km, "num"]];
if (m2 > 0) { var tot = m2 * km;
  r.push(["Cosecha con tu superficie (kg)", tot, "num"], ["Plantas para tu superficie", Math.ceil(m2 * d[1]), "int"], ["Kilos por planta", km / d[1], "num"],
    ["Semanas que os dura la cosecha", p * cs > 0 ? tot / (p * cs) : 0, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La acelga es una planta grande: se pone a unos 30-40 cm entre plantas, unas 9 por metro cuadrado, y cortando las hojas de fuera da hojas nuevas durante meses; como orientación, unos 4 kg por metro cuadrado en toda la temporada, casi medio kilo por planta. La espinaca es más pequeña y rápida: unas 30 plantas por metro cuadrado (a 10-15 cm en filas de 25-30 cm) y alrededor de 1,5 kg por metro cuadrado antes de que suba a flor.</p>
<code class="formula">lo que coméis = personas × kg por persona y semana × semanas<br>superficie = lo que coméis ÷ kg por m²<br>plantas = superficie × plantas por m²</code>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 300 g de acelgas por persona a la semana durante 12 semanas necesita 4 × 0,3 × 12 = 14,4 kg. Con 4 kg/m² hacen falta <strong>3,6 m²</strong>, unas 33 plantas. Con 2 m² cosecharíais 8 kg, para unas 6,7 semanas. De espinacas harían falta 9,6 m².</p>
<h2>Cómo interpretarlo</h2>
<p>La acelga aguanta bien el calor y el frío suave y se puede cosechar casi todo el año. La espinaca prefiere el fresco: con días largos y calor sube a flor y se acaba, así que en primavera conviene sembrarla temprano y en pequeñas tandas cada 2 o 3 semanas. Las dos agradecen tierra con materia orgánica y riego regular. Son valores orientativos.</p>
""",
        "faq": [
            ("¿Cuántas acelgas caben en un metro cuadrado?", "Unas 9 si las pones a 30-40 cm. Para hojas más pequeñas y tiernas se pueden poner más juntas."),
            ("¿Cuánto da una planta de acelga?", "Cortando las hojas de fuera cada una o dos semanas, una planta puede dar de 300 g a más de 1 kg en toda la temporada."),
            ("¿Por qué se me suben a flor las espinacas?", "Por los días largos y el calor. Siembra en otoño, finales de invierno o principios de primavera, y elige variedades lentas a subirse."),
        ],
        "relacionadas": ["lechugas-por-metro-cuadrado", "huerto-metros-familia", "densidad-siembra-cultivos", "calendario-siembra-cosecha"],
    },
    {
        "slug": "consumo-bomba-pozo-anual",
        "titulo": "Cuánta luz gasta la bomba del pozo",
        "titulo_seo": "Consumo de la bomba del pozo: kWh y euros al año según los litros y la altura",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula los kWh y lo que cuesta al año sacar agua del pozo con una bomba según los litros al día, la profundidad, la presión y el rendimiento de la bomba.",
        "palabras": ["cuanto gasta una bomba de pozo", "consumo bomba sumergible", "cuanta luz gasta la bomba del pozo", "coste sacar agua del pozo", "kwh por metro cubico bombeo", "consumo bomba riego", "gasto electrico pozo"],
        "intro": "Pon cuánta agua sacas al día, a qué profundidad está el agua dentro del pozo, cuánto la subes después y la presión con la que sale. El nivel del agua es el que tiene mientras bombeas, que suele ser más bajo que en reposo.",
        "campos": [
            {"id": "l", "etiqueta": "Agua que sacas al día", "valor": 1000, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "d", "etiqueta": "Días al año que la usas", "valor": 180, "paso": 1, "min": 1, "max": 366},
            {"id": "h", "etiqueta": "Profundidad del agua dentro del pozo", "valor": 30, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "hs", "etiqueta": "Altura que sube después (hasta el depósito o el grifo)", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "b", "etiqueta": "Presión de salida", "valor": 2, "paso": "any", "min": 0, "unidad": "bar", "ayuda": "Pon 0 si llena un depósito abierto. Para riego por goteo o aspersión, de 1 a 3 bar."},
            {"id": "ef", "etiqueta": "Tipo de bomba", "tipo": "opciones", "valor": "0.45", "opciones": [("0.45", "Sumergible doméstica (rendimiento total alrededor del 45 %)"), ("0.35", "De superficie o antigua (alrededor del 35 %)"), ("0.6", "Grande o de alta eficiencia (alrededor del 60 %)")]},
            {"id": "w", "etiqueta": "Potencia de la bomba", "valor": 750, "paso": "any", "min": 0, "unidad": "W", "ayuda": "Solo sirve para estimar las horas que funciona. 1 CV son unos 736 W."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var l = +v.l, d = Math.round(+v.d), h = +v.h, hs = +v.hs || 0, b = +v.b || 0, ef = Number(v.ef), w = +v.w, p = +v.p;
if (!(l > 0)) return "Pon los litros que sacas al día.";
if (!(d >= 1 && d <= 366)) return "Los días al año tienen que estar entre 1 y 366.";
if (!(h >= 0) || hs < 0 || b < 0) return "La profundidad, la altura y la presión no pueden ser negativas.";
if (!(ef > 0)) return "Elige el tipo de bomba.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var H = (h + hs + b * 10.2) * 1.1;
if (!(H > 0)) return "Pon la profundidad o la altura a la que hay que subir el agua.";
var km3 = 9.81 * H / 3600 / ef, m3 = l / 1000 * d, k = km3 * m3;
var r = [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Coste por metro cúbico (1.000 L)", km3 * p, "eur"], ["Consumo por metro cúbico (kWh)", km3, "num"],
  ["Altura total que vence la bomba, con un 10 % de pérdidas (m)", H, "num"], ["Agua al año (m³)", m3, "num"], ["Coste de un día de uso", km3 * l / 1000 * p, "eur"]];
if (w > 0) r.push(["Horas de funcionamiento al año, aproximadas", k * 1000 / w, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Subir agua cuesta una energía que depende solo de cuánta agua es y de cuántos metros sube: 1.000 litros subidos 1 metro son 9,81 kJ. La bomba no aprovecha toda la electricidad, así que se divide por su rendimiento total (motor y bomba juntos):</p>
<code class="formula">altura total = (profundidad del agua + altura de subida + presión × 10,2) × 1,1<br>kWh por m³ = 9,81 × altura total ÷ 3.600 ÷ rendimiento<br>kWh al año = kWh por m³ × m³ al año</code>
<p>Cada bar de presión equivale a subir el agua unos 10,2 metros más. El 10 % extra cubre de forma aproximada las pérdidas por rozamiento en las tuberías; con tuberías largas o finas pueden ser más.</p>
<h2>Ejemplo</h2>
<p>1.000 litros al día durante 180 días, con el agua a 30 m, 5 m de subida y 2 bar a la salida: (30 + 5 + 20,4) × 1,1 = 60,9 m. Con una bomba sumergible al 45 %: 9,81 × 60,9 ÷ 3.600 ÷ 0,45 = 0,37 kWh por m³. Al año, 180 m³ × 0,37 = 66,4 kWh: <strong>unos 10 € al año</strong> a 0,15 €/kWh, unos 5,5 céntimos por cada 1.000 litros.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo que más pesa es la profundidad del agua y la presión: bajar la presión de salida o regar por gravedad desde un depósito elevado ahorra bastante. Una bomba demasiado grande para el pozo arranca y para muchas veces y trabaja fuera de su punto óptimo, con peor rendimiento. Con un variador de frecuencia o un depósito de presión de buen tamaño, la bomba arranca menos. Para el consumo real, mira los kWh en un contador o un enchufe medidor.</p>
""",
        "faq": [
            ("¿Gasta mucha luz la bomba del pozo?", "Para el uso de una casa o un huerto, poca: sacar 1.000 litros de un pozo de 30 m suele costar de 4 a 8 céntimos. Lo que más gasta es regar mucha superficie con presión."),
            ("¿Cuántos kWh hacen falta para subir un metro cúbico de agua?", "Con una bomba al 45 % de rendimiento, unos 0,006 kWh por cada metro de altura: 0,06 kWh para 10 m y 0,3 kWh para 50 m."),
            ("¿Qué rendimiento tiene una bomba sumergible?", "Las pequeñas domésticas suelen estar entre el 35 y el 55 % contando motor y bomba; las grandes de riego pueden pasar del 65 %."),
        ],
        "relacionadas": ["pozo-agua-litros", "caudal-bomba-riego-altura", "presion-riego-deposito-elevado", "coste-agua-riego-jardin"],
    },
    {
        "slug": "produccion-brocoli-coliflor-kilos",
        "titulo": "Cuántos kilos de brócoli o coliflor da un metro cuadrado y cuántas plantas poner",
        "titulo_seo": "Producción de brócoli y coliflor: kilos por metro cuadrado y cuántas plantas poner",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de brócoli o coliflor salen de tu bancal, cuántas plantas caben y cuántos metros necesitas para tu familia.",
        "palabras": ["cuantos brocolis por metro cuadrado", "produccion brocoli por m2", "kilos de coliflor por planta", "marco plantacion brocoli", "cuantas coliflores plantar", "produccion coliflor huerto", "cuanto produce una planta de brocoli"],
        "intro": "Elige el cultivo, pon los metros cuadrados que tienes, cuántos sois en casa, cuánto coméis a la semana y cuántas semanas quieres cubrir.",
        "campos": [
            {"id": "c", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "brocoli", "opciones": [["brocoli", "Brócoli (pella principal y rebrotes)"], ["coliflor", "Coliflor"], ["romanesco", "Romanesco"]]},
            {"id": "rd", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "1", "opciones": [["1", "Huerto familiar con buen suelo y riego"], ["0.7", "Suelo pobre, poco riego o calor"]]},
            {"id": "m2", "etiqueta": "Superficie que tienes", "valor": 4, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Lo que come cada persona a la semana", "valor": 200, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 8, "unidad": "semanas", "paso": 1, "min": 1, "ayuda": "La cosecha se concentra en pocas semanas; para alargarla, planta en varias tandas."},
        ],
        "calculo": r"""
var D = {brocoli: [3, 0.5, "50 × 60 cm"], coliflor: [2.5, 0.8, "60 × 70 cm"], romanesco: [2.5, 0.7, "60 × 70 cm"]};
var d = D[v.c]; if (!d) return "Elige el cultivo.";
var rd = Number(v.rd), m2 = +v.m2, p = +v.p, cs = +v.cs / 1000, s = +v.s;
if (!(rd > 0)) return "Elige el rendimiento.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "Lo que coméis no puede ser negativo.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
var kp = d[1] * rd, km = d[0] * kp, kg = p * cs * s, pl = Math.ceil(kg / kp * 1.1);
var r = [["Plantas que necesitáis (con un 10 % de reserva)", pl, "int"], ["Superficie para esas plantas (m²)", pl / d[0], "num"],
  ["Kilos que coméis en ese tiempo", kg, "num"], ["Kilos por planta", kp, "num"], ["Kilos por metro cuadrado", km, "num"], ["Marco de plantación orientativo", d[2], "texto"]];
if (m2 > 0) { var np = Math.floor(m2 * d[0]), tot = np * kp;
  r.push(["Plantas que caben en tu superficie", np, "int"], ["Cosecha con tu superficie (kg)", tot, "num"], ["Semanas que os dura", p * cs > 0 ? tot / (p * cs) : 0, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El brócoli se suele plantar a unos 50 × 60 cm (unas 3 plantas por metro cuadrado) y la coliflor y el romanesco, que hacen plantas más grandes, a unos 60 × 70 cm (unas 2,5). Como orientación para un huerto familiar se toma:</p>
<code class="formula">brócoli: 0,5 kg por planta (pella principal de 300-400 g y los rebrotes laterales)<br>coliflor: 0,8 kg por planta · romanesco: 0,7 kg por planta<br>plantas = kilos que coméis ÷ kilos por planta × 1,1</code>
<p>El 10 % de más cubre las plantas que se espigan o no llegan a formar pella. Con suelo pobre o calor se multiplica la cosecha por 0,7.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 200 g de brócoli por persona a la semana durante 8 semanas necesita 6,4 kg. A 0,5 kg por planta son <strong>15 plantas</strong> con la reserva, unos 5 m². En 4 m² caben 12 plantas y salen unos 6 kg, para 7,5 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>Son coles de otoño e invierno: se siembran en semillero a finales de primavera o en verano y se trasplantan cuando tienen 4-5 hojas. El calor las hace espigarse antes de formar una buena pella. En el brócoli, después de cortar la pella principal salen brotes laterales durante semanas; la coliflor, en cambio, da una sola pella. Son valores orientativos: la variedad, el suelo y el clima cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántos brócolis caben en un metro cuadrado?", "Unas 3 plantas a un marco de 50 × 60 cm. Si las juntas más, las pellas salen más pequeñas."),
            ("¿Cuánto produce una planta de brócoli?", "La pella principal pesa de 300 a 500 g, y luego da brotes laterales más pequeños; en total, alrededor de medio kilo."),
            ("¿Por qué la coliflor no forma pella?", "Suele ser por calor, falta de agua o de nitrógeno, o por trasplantarla demasiado grande. Para que la pella quede blanca, se tapa con sus propias hojas cuando empieza a formarse."),
        ],
        "relacionadas": ["produccion-col-repollo-kilos", "huerto-metros-familia", "densidad-siembra-cultivos", "produccion-puerro-kilos"],
    },
    {
        "slug": "produccion-col-repollo-kilos",
        "titulo": "Cuántos kilos de coles o repollos da un metro cuadrado y cuántas plantas poner",
        "titulo_seo": "Producción de col y repollo: kilos por metro cuadrado y cuántas plantas poner",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de repollo, lombarda, col de Bruselas o berza salen de tu bancal y cuántas plantas necesitas para tu familia.",
        "palabras": ["cuantos repollos por metro cuadrado", "produccion col por m2", "kilos de repollo por planta", "marco plantacion repollo", "cuantas coles plantar", "produccion col de bruselas", "cuanto produce una berza"],
        "intro": "Elige la col, pon los metros cuadrados que tienes, cuántos sois en casa, cuánto coméis a la semana y cuántas semanas quieres cubrir.",
        "campos": [
            {"id": "c", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "repollo", "opciones": [["repollo", "Repollo o col de hoja lisa"], ["lombarda", "Lombarda"], ["bruselas", "Col de Bruselas"], ["berza", "Berza, col rizada o kale"]]},
            {"id": "rd", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "1", "opciones": [["1", "Huerto familiar con buen suelo y riego"], ["0.7", "Suelo pobre, poco riego o plagas"]]},
            {"id": "m2", "etiqueta": "Superficie que tienes", "valor": 4, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Lo que come cada persona a la semana", "valor": 250, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 10, "unidad": "semanas", "paso": 1, "min": 1},
        ],
        "calculo": r"""
var D = {repollo: [3, 1.2, "50 × 60 cm"], lombarda: [3, 1, "50 × 60 cm"], bruselas: [2.5, 0.6, "60 × 70 cm"], berza: [3, 0.8, "50 × 60 cm"]};
var d = D[v.c]; if (!d) return "Elige el cultivo.";
var rd = Number(v.rd), m2 = +v.m2, p = +v.p, cs = +v.cs / 1000, s = +v.s;
if (!(rd > 0)) return "Elige el rendimiento.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "Lo que coméis no puede ser negativo.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
var kp = d[1] * rd, km = d[0] * kp, kg = p * cs * s, pl = Math.ceil(kg / kp * 1.1);
var r = [["Plantas que necesitáis (con un 10 % de reserva)", pl, "int"], ["Superficie para esas plantas (m²)", pl / d[0], "num"],
  ["Kilos que coméis en ese tiempo", kg, "num"], ["Kilos por planta", kp, "num"], ["Kilos por metro cuadrado", km, "num"], ["Marco de plantación orientativo", d[2], "texto"]];
if (m2 > 0) { var np = Math.floor(m2 * d[0]), tot = np * kp;
  r.push(["Plantas que caben en tu superficie", np, "int"], ["Cosecha con tu superficie (kg)", tot, "num"], ["Semanas que os dura", p * cs > 0 ? tot / (p * cs) : 0, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un huerto familiar, el repollo, la lombarda y la berza se suelen plantar a unos 50 × 60 cm (unas 3 plantas por metro cuadrado) y la col de Bruselas, que crece más alta, a unos 60 × 70 cm (unas 2,5). Como orientación se toma:</p>
<code class="formula">repollo: 1,2 kg por planta · lombarda: 1 kg · col de Bruselas: 0,6 kg de cogollitos · berza o kale: 0,8 kg de hojas en varias cosechas<br>plantas = kilos que coméis ÷ kilos por planta × 1,1</code>
<p>El 10 % de más cubre las plantas que se pierden por plagas o se espigan. Con suelo pobre se multiplica la cosecha por 0,7.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 250 g de repollo por persona a la semana durante 10 semanas necesita 10 kg. A 1,2 kg por planta son <strong>10 plantas</strong> con la reserva, unos 3,3 m². En 4 m² caben 12 plantas y salen unos 14,4 kg, para más de 14 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>Las coles son exigentes en abono y agua y les gusta el fresco. El repollo y la lombarda se cosechan cuando el cogollo está duro; la col de Bruselas, de abajo arriba a medida que engordan los cogollitos, y la berza y la kale, hoja a hoja durante meses. La oruga de la mariposa de la col es su principal plaga: revisa el envés de las hojas. Son valores orientativos: la variedad, el suelo y el clima cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántos repollos caben en un metro cuadrado?", "Unos 3 a un marco de 50 × 60 cm. Las variedades pequeñas o de primavera se pueden poner algo más juntas."),
            ("¿Cuánto pesa un repollo de huerto?", "Entre 1 y 2 kg según la variedad. Las de invierno suelen hacer cogollos más grandes que las de primavera."),
            ("¿Cuántas coles de Bruselas da una planta?", "Entre 40 y 60 cogollitos a lo largo del tallo, unos 500-800 g, que se recogen poco a poco durante el invierno."),
        ],
        "relacionadas": ["produccion-brocoli-coliflor-kilos", "huerto-metros-familia", "densidad-siembra-cultivos", "produccion-espinaca-acelga-kilos"],
    },
    {
        "slug": "produccion-remolacha-rabanos-kilos",
        "titulo": "Cuántos kilos de remolachas o rábanos da un metro cuadrado y cuánta semilla sembrar",
        "titulo_seo": "Producción de remolacha y rábanos: kilos por metro cuadrado y cuánta semilla sembrar",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de remolacha o rábanos salen de tu bancal, cuánta semilla hace falta y cuántos metros necesitas para tu familia.",
        "palabras": ["cuantas remolachas por metro cuadrado", "produccion remolacha por m2", "cuantos rabanos por metro cuadrado", "semilla de rabano por metro", "kilos de remolacha huerto", "marco siembra remolacha", "cuantos rabanos sembrar"],
        "intro": "Elige el cultivo, pon los metros cuadrados que tienes, cuántos sois en casa, cuánto coméis a la semana y cuántas semanas quieres cubrir.",
        "campos": [
            {"id": "c", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "remolacha", "opciones": [["remolacha", "Remolacha de mesa"], ["rabano", "Rábano (redondo o alargado de primavera)"]]},
            {"id": "rd", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "1", "opciones": [["1", "Huerto familiar con suelo suelto y riego"], ["0.6", "Suelo pesado, pedregoso o poco riego"]]},
            {"id": "m2", "etiqueta": "Superficie que tienes", "valor": 2, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Lo que come cada persona a la semana", "valor": 150, "paso": "any", "min": 0, "unidad": "g", "ayuda": "Una remolacha mediana pesa unos 150 g y un rábano redondo, unos 20 g."},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 8, "unidad": "semanas", "paso": 1, "min": 1},
        ],
        "calculo": r"""
var D = {remolacha: [3, 0.15, 1.5, "8-10 cm entre plantas y 30 cm entre filas", 10], rabano: [1.5, 0.02, 2, "3-5 cm entre plantas y 15-20 cm entre filas", 4]};
var d = D[v.c]; if (!d) return "Elige el cultivo.";
var rd = Number(v.rd), m2 = +v.m2, p = +v.p, cs = +v.cs / 1000, s = +v.s;
if (!(rd > 0)) return "Elige el rendimiento.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "Lo que coméis no puede ser negativo.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
var km = d[0] * rd, kg = p * cs * s, sup = kg / km;
var r = [["Superficie que os hace falta (m²)", sup, "num"], ["Semilla para esa superficie (g)", sup * d[2], "num"],
  ["Kilos que coméis en ese tiempo", kg, "num"], ["Piezas aproximadas", kg / d[1], "int"], ["Kilos por metro cuadrado", km, "num"],
  ["Marco de siembra orientativo", d[3], "texto"], ["Semanas de la siembra a la cosecha", d[4] === 4 ? "De 3 a 6" : "De 8 a 12", "texto"]];
if (m2 > 0) { var tot = m2 * km;
  r.push(["Cosecha con tu superficie (kg)", tot, "num"], ["Semilla para tu superficie (g)", m2 * d[2], "num"], ["Semanas que os dura", p * cs > 0 ? tot / (p * cs) : 0, "num"]); }
if (v.c === "rabano" && s > 4) r.push(["Consejo", "Siembra en tandas cada 2-3 semanas: el rábano se pone hueco y picante si se deja en la tierra", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Como orientación para un huerto familiar con buen suelo se toma:</p>
<code class="formula">remolacha: unos 3 kg por m², raíces de unos 150 g, 1,5 g de semilla por m²<br>rábano: unos 1,5 kg por m² en cada siembra, unos 20 g por rábano, 2 g de semilla por m²<br>superficie = kilos que coméis ÷ kilos por m²</code>
<p>La semilla incluye lo que se pierde al aclarar: la «semilla» de la remolacha es en realidad un glomérulo con varias semillas, y de cada golpe salen dos o tres plantas, de las que se deja la más fuerte. Con suelo pesado o poco riego se multiplica la cosecha por 0,6.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 150 g de remolacha por persona a la semana durante 8 semanas necesita 4,8 kg, unas 32 remolachas. A 3 kg/m² hacen falta <strong>1,6 m²</strong> y unos 2,4 g de semilla. Con 2 m² salen unos 6 kg, para 10 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>Las dos son raíces que quieren un suelo suelto, sin piedras ni estiércol fresco. El rábano es el cultivo más rápido del huerto: en tres a seis semanas está listo, así que conviene sembrar poco y a menudo. La remolacha tarda de dos a tres meses y aguanta un tiempo en la tierra; sus hojas tiernas también se comen como las acelgas. Son valores orientativos: la variedad, el suelo y el clima cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántas remolachas caben en un metro cuadrado?", "Unas 30 o 40 a 8-10 cm entre plantas y 30 cm entre filas. Si no aclaras, salen muchas pero pequeñas."),
            ("¿Cuánto tarda un rábano en salir?", "Los rábanos redondos de primavera están listos en 3 a 6 semanas desde la siembra; los de invierno, más grandes, tardan más."),
            ("¿Por qué los rábanos salen huecos o picantes?", "Por dejarlos demasiado tiempo en la tierra, por el calor o por falta de agua. Hay que cosecharlos en cuanto tienen el tamaño adecuado."),
        ],
        "relacionadas": ["produccion-zanahoria-kilos", "produccion-cebolla-kilos", "huerto-metros-familia", "densidad-siembra-cultivos"],
    },
    {
        "slug": "produccion-calabaza-kilos",
        "titulo": "Cuántos kilos de calabaza da una planta y cuántas plantas poner",
        "titulo_seo": "Producción de calabaza: kilos por planta, por metro cuadrado y cuántas plantas poner",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántos kilos de calabaza salen de tu huerto según el tipo, cuántas plantas caben y cuántas necesitas para tu familia.",
        "palabras": ["cuantas calabazas da una planta", "produccion calabaza por planta", "kilos de calabaza por m2", "marco plantacion calabaza", "cuantas plantas de calabaza poner", "produccion calabaza cacahuete", "cuanto espacio necesita una calabaza"],
        "intro": "Elige el tipo de calabaza, pon los metros cuadrados que tienes, cuántos sois en casa, cuánto coméis a la semana y cuántas semanas quieres cubrir.",
        "campos": [
            {"id": "c", "etiqueta": "Tipo de calabaza", "tipo": "opciones", "valor": "cacahuete", "opciones": [["cacahuete", "De cacahuete (butternut)"], ["pequena", "Pequeña tipo potimarrón o Hokkaido"], ["grande", "Grande de asar o de cabello de ángel"]]},
            {"id": "rd", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "1", "opciones": [["1", "Huerto familiar con buen suelo y riego"], ["0.7", "Suelo pobre, poco riego o plagas"]]},
            {"id": "m2", "etiqueta": "Superficie que tienes", "valor": 12, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Lo que come cada persona a la semana", "valor": 250, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 16, "unidad": "semanas", "paso": 1, "min": 1, "ayuda": "La calabaza de invierno bien curada aguanta varios meses."},
        ],
        "calculo": r"""
var D = {cacahuete: [1 / 3, 5, 4, "1,5 × 2 m"], pequena: [1 / 3, 4, 3, "1,5 × 2 m"], grande: [0.25, 10, 2, "2 × 2 m"]};
var d = D[v.c]; if (!d) return "Elige el tipo de calabaza.";
var rd = Number(v.rd), m2 = +v.m2, p = +v.p, cs = +v.cs / 1000, s = +v.s;
if (!(rd > 0)) return "Elige el rendimiento.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "Lo que coméis no puede ser negativo.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
var kp = d[1] * rd, km = d[0] * kp, kg = p * cs * s, pl = Math.ceil(kg / kp * 1.1);
var r = [["Plantas que necesitáis (con un 10 % de reserva)", pl, "int"], ["Superficie para esas plantas (m²)", pl / d[0], "num"],
  ["Kilos que coméis en ese tiempo", kg, "num"], ["Kilos por planta", kp, "num"], ["Calabazas por planta (aprox.)", Math.round(d[2] * rd), "int"], ["Kilos por metro cuadrado", km, "num"], ["Marco de plantación orientativo", d[3], "texto"]];
if (m2 > 0) { var np = Math.floor(m2 * d[0] + 1e-9), tot = np * kp;
  r.push(["Plantas que caben en tu superficie", np, "int"], ["Cosecha con tu superficie (kg)", tot, "num"], ["Semanas que os dura", p * cs > 0 ? tot / (p * cs) : 0, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La calabaza es una planta rastrera que ocupa mucho: en un huerto familiar se suele poner una planta cada 3 m² (marco de 1,5 × 2 m) y las de fruto grande, una cada 4 m² (2 × 2 m). Como orientación se toma:</p>
<code class="formula">de cacahuete: unas 4 calabazas de 1,2 kg, 5 kg por planta · pequeña tipo potimarrón: unas 3 de 1,3 kg, 4 kg por planta · grande de asar o de cabello: unas 2 de 5 kg, 10 kg por planta<br>plantas = kilos que coméis ÷ kilos por planta × 1,1</code>
<p>El 10 % de más cubre las plantas que se pierden o dan menos. Con suelo pobre se multiplica la cosecha por 0,7.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 250 g de calabaza por persona a la semana durante 16 semanas necesita 16 kg. Con calabaza de cacahuete, a 5 kg por planta, son <strong>4 plantas</strong> con la reserva, unos 12 m². En esos 12 m² salen unos 20 kg, para unas 20 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>La calabaza necesita sol, mucho abono (se suele plantar sobre estiércol bien hecho) y riego regular sin mojar las hojas, que cogen oídio con facilidad. Se cosecha cuando el tallo se seca y la piel ya no se raya con la uña. Curada al sol una o dos semanas y guardada en un sitio seco y fresco, la de invierno aguanta de 3 a 6 meses. Si te falta espacio, guíala por una valla o deja que se extienda fuera del bancal. Son valores orientativos: la variedad, el suelo y el clima cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántas calabazas da una planta?", "Entre 2 y 5 según la variedad. Las de fruto pequeño dan más piezas; las grandes, una o dos, que pueden pasar de 5 kg."),
            ("¿Cuánto espacio necesita una planta de calabaza?", "Entre 3 y 4 m², porque sus guías se extienden varios metros. Las variedades de mata compacta ocupan algo menos."),
            ("¿Cuánto tarda la calabaza desde que se planta?", "Las de invierno, de 90 a 120 días. Se siembran en primavera, cuando ya no hay heladas, y se recogen a finales de verano u otoño."),
        ],
        "relacionadas": ["produccion-calabacin-kilos", "produccion-sandia-melon-kilos", "huerto-metros-familia", "densidad-siembra-cultivos"],
    },
    {
        "slug": "produccion-maiz-dulce-mazorcas",
        "titulo": "Cuántas mazorcas de maíz dulce da un metro cuadrado y cuántas semillas sembrar",
        "titulo_seo": "Producción de maíz dulce: mazorcas por metro cuadrado y cuántas semillas sembrar",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas mazorcas de maíz dulce salen de tu huerto, cuántas plantas y semillas necesitas y cuánto espacio ocupan.",
        "palabras": ["cuantas mazorcas da una planta de maiz", "produccion maiz dulce por m2", "marco siembra maiz dulce", "cuantas semillas de maiz sembrar", "maiz dulce huerto familiar", "plantas de maiz por metro cuadrado", "cuanto produce el maiz dulce"],
        "intro": "Pon los metros cuadrados que tienes, cuántos sois en casa, cuántas mazorcas coméis a la semana y cuántas semanas quieres cubrir.",
        "campos": [
            {"id": "rd", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "1", "opciones": [["1", "Huerto familiar con buen suelo y riego"], ["0.7", "Suelo pobre, poco riego o plagas"]]},
            {"id": "m2", "etiqueta": "Superficie que tienes", "valor": 6, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Mazorcas que come cada persona a la semana", "valor": 1, "paso": "any", "min": 0},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 6, "unidad": "semanas", "paso": 1, "min": 1, "ayuda": "El maíz dulce se come recién cogido; para alargar la temporada, siembra en varias tandas."},
        ],
        "calculo": r"""
var rd = Number(v.rd), m2 = +v.m2, p = +v.p, cs = +v.cs, s = +v.s, dens = 5, mz = 1.5, sem = 2;
if (!(rd > 0)) return "Elige el rendimiento.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "Lo que coméis no puede ser negativo.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
var mp = mz * rd, n = p * cs * s, pl = Math.ceil(n / mp * 1.1);
var r = [["Plantas que necesitáis (con un 10 % de reserva)", pl, "int"], ["Semillas que sembrar (2 por golpe)", pl * sem, "int"], ["Superficie para esas plantas (m²)", pl / dens, "num"],
  ["Mazorcas que coméis en ese tiempo", n, "num"], ["Mazorcas por planta", mp, "num"], ["Mazorcas por metro cuadrado", dens * mp, "num"], ["Marco de siembra orientativo", "75 × 25 cm, en bloque de al menos 4 filas", "texto"]];
if (m2 > 0) { var np = Math.floor(m2 * dens + 1e-9), tot = np * mp;
  r.push(["Plantas que caben en tu superficie", np, "int"], ["Mazorcas con tu superficie", Math.floor(tot), "int"], ["Semanas que os duran", p * cs > 0 ? tot / (p * cs) : 0, "num"]);
  if (np < 16) r.push(["Aviso", "Con menos de 16 plantas la polinización puede fallar: ponlas en un bloque cuadrado, no en una sola fila", "texto"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un huerto familiar el maíz dulce se siembra a unos 75 cm entre filas y 25 cm entre plantas: unas 5 plantas por metro cuadrado. Cada planta da normalmente una mazorca buena y, a veces, una segunda más pequeña. Como orientación se toma:</p>
<code class="formula">mazorcas por planta = 1,5<br>plantas = mazorcas que coméis ÷ 1,5 × 1,1<br>semillas = plantas × 2 (se siembran 2 por golpe y se deja la más fuerte)</code>
<p>El 10 % de más cubre las plantas que se pierden o dan mazorcas mal granadas. Con suelo pobre se multiplica la cosecha por 0,7.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come una mazorca por persona a la semana durante 6 semanas necesita 24 mazorcas. A 1,5 por planta son <strong>18 plantas</strong> con la reserva (36 semillas), unos 3,6 m². En 6 m² caben 30 plantas y salen unas 45 mazorcas, para más de 11 semanas si se siembran en tandas.</p>
<h2>Cómo interpretarlo</h2>
<p>El maíz se poliniza con el viento: el polen cae de la flor de arriba a los «pelos» de la mazorca. Por eso se siembra en bloque (varias filas cortas juntas) y no en una sola fila larga; si no, salen mazorcas con huecos sin grano. Necesita sol, calor y mucho riego cuando florece. Se cosecha cuando los pelos se ponen marrones y el grano suelta un líquido lechoso al apretarlo; a partir de ahí el azúcar se convierte en almidón en pocos días, así que conviene sembrar en tandas de 2 o 3 semanas. Son valores orientativos: la variedad, el suelo y el clima cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántas mazorcas da una planta de maíz dulce?", "Una buena y, a veces, una segunda más pequeña. En un huerto se cuenta con una y media de media."),
            ("¿Cuántas plantas de maíz caben en un metro cuadrado?", "Unas 5 a un marco de 75 × 25 cm. Más juntas, las mazorcas salen más pequeñas."),
            ("¿Por qué el maíz se siembra en bloques?", "Porque lo poliniza el viento. En un bloque de varias filas el polen llega mejor a todas las mazorcas que en una fila sola."),
        ],
        "relacionadas": ["produccion-judias-verdes-kilos", "produccion-calabaza-kilos", "huerto-metros-familia", "densidad-siembra-cultivos"],
    },
    {
        "slug": "produccion-alcachofa-kilos",
        "titulo": "Cuántos kilos de alcachofas da una planta y cuántas plantas poner",
        "titulo_seo": "Producción de alcachofa: kilos por planta, por metro cuadrado y cuántas plantas poner",
        "categoria": "jardin-y-campo",
        "descripcion": "Calcula cuántas alcachofas y cuántos kilos salen de tu huerto, cuántas plantas caben y cuántas necesitas para tu familia en una temporada.",
        "palabras": ["cuantas alcachofas da una planta", "produccion alcachofa por planta", "kilos de alcachofa por m2", "marco plantacion alcachofa", "cuantas plantas de alcachofa poner", "alcachofa huerto familiar", "cuanto produce una alcachofera"],
        "intro": "Pon los metros cuadrados que tienes, cuántos sois en casa, cuánto coméis a la semana y cuántas semanas dura vuestra temporada de alcachofas.",
        "campos": [
            {"id": "rd", "etiqueta": "Rendimiento", "tipo": "opciones", "valor": "1", "opciones": [["1", "Planta de 2.º a 4.º año, buen suelo y riego"], ["0.6", "Primer año, suelo pobre o poco riego"]]},
            {"id": "m2", "etiqueta": "Superficie que tienes", "valor": 6, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "p", "etiqueta": "Personas en casa", "valor": 4, "paso": 1, "min": 1},
            {"id": "cs", "etiqueta": "Lo que come cada persona a la semana", "valor": 200, "paso": "any", "min": 0, "unidad": "g", "ayuda": "Una alcachofa entera pesa unos 200 g."},
            {"id": "s", "etiqueta": "Semanas que quieres cubrir", "valor": 12, "unidad": "semanas", "paso": 1, "min": 1},
        ],
        "calculo": r"""
var rd = Number(v.rd), m2 = +v.m2, p = +v.p, cs = +v.cs / 1000, s = +v.s, dens = 1, ap = 10, pa = 0.2;
if (!(rd > 0)) return "Elige el rendimiento.";
if (!(p >= 1)) return "Pon cuántas personas sois.";
if (!(cs >= 0)) return "Lo que coméis no puede ser negativo.";
if (!(s >= 1)) return "Pon las semanas que quieres cubrir.";
var np1 = ap * rd, kp = np1 * pa, kg = p * cs * s, pl = Math.ceil(kg / kp * 1.1);
var r = [["Plantas que necesitáis (con un 10 % de reserva)", pl, "int"], ["Superficie para esas plantas (m²)", pl / dens, "num"],
  ["Kilos que coméis en ese tiempo", kg, "num"], ["Alcachofas que coméis (aprox.)", Math.round(kg / pa), "int"], ["Alcachofas por planta y temporada", np1, "num"], ["Kilos por planta", kp, "num"], ["Marco de plantación orientativo", "1 × 1 m", "texto"]];
if (m2 > 0) { var np = Math.floor(m2 * dens + 1e-9), tot = np * kp;
  r.push(["Plantas que caben en tu superficie", np, "int"], ["Cosecha con tu superficie (kg)", tot, "num"], ["Alcachofas con tu superficie", Math.round(tot / pa), "int"], ["Semanas que os duran", p * cs > 0 ? tot / (p * cs) : 0, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La alcachofera es una planta perenne y grande: en un huerto familiar se pone a un metro entre plantas, una por metro cuadrado. Como orientación se toma:</p>
<code class="formula">alcachofas por planta y temporada = 10, de unos 200 g → 2 kg por planta<br>plantas = kilos que coméis ÷ kilos por planta × 1,1</code>
<p>El 10 % de más cubre las plantas que fallan. El primer año, con suelo pobre o con poco riego, la cosecha se multiplica por 0,6.</p>
<h2>Ejemplo</h2>
<p>Una familia de cuatro que come 200 g de alcachofa por persona a la semana (una alcachofa) durante 12 semanas necesita 9,6 kg, unas 48 alcachofas. A 2 kg por planta son <strong>6 plantas</strong> con la reserva, unos 6 m², que dan unos 12 kg: unas 60 alcachofas, para 15 semanas.</p>
<h2>Cómo interpretarlo</h2>
<p>La alcachofa se planta a finales de verano con esquejes o hijuelos y produce desde el otoño hasta la primavera, según el clima. Da más del segundo al cuarto año; luego conviene renovarla con los hijuelos. Necesita sol, suelo profundo y riego regular, y no aguanta bien las heladas fuertes. Se corta cuando la alcachofa está prieta, antes de que se abran las brácteas. Son valores orientativos: la variedad, el suelo y el clima cambian mucho la cosecha.</p>
""",
        "faq": [
            ("¿Cuántas alcachofas da una planta?", "En un huerto familiar, entre 8 y 15 por temporada. La primera, la del centro, es la más grande; las de los brotes laterales son más pequeñas."),
            ("¿Cuántos años produce una alcachofera?", "Unos 4 años a buen nivel. A partir de ahí produce menos y se renueva con los hijuelos que salen alrededor."),
            ("¿Cuánto espacio necesita una alcachofa?", "Alrededor de un metro cuadrado, porque las hojas llegan a medir más de un metro de diámetro."),
        ],
        "relacionadas": ["produccion-col-repollo-kilos", "produccion-brocoli-coliflor-kilos", "huerto-metros-familia", "densidad-siembra-cultivos"],
    },
]

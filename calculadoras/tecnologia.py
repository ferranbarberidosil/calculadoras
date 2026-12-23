CALCULADORAS = [
    {
        "slug": "calculadora-subredes-ip",
        "titulo": "Calculadora de subredes IP (máscara, rango y hosts)",
        "titulo_seo": "Calculadora de subredes IPv4: máscara, red, broadcast y hosts",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la máscara de red, la dirección de red, el broadcast, el rango de IP útiles y el número de hosts de una subred IPv4 a partir de la IP y el prefijo.",
        "palabras": ["calculadora subredes", "mascara de red", "cidr", "subnetting", "broadcast", "rango ip", "hosts subred"],
        "intro": "Escribe una dirección IPv4 y el prefijo de la subred (el número que va tras la barra, como /24). También puedes escribirlo junto: 192.168.1.10/24.",
        "campos": [
            {"id": "ip", "etiqueta": "Dirección IP", "tipo": "texto", "valor": "192.168.1.10", "ejemplo": "192.168.1.10/24"},
            {"id": "pre", "etiqueta": "Prefijo de red (CIDR)", "valor": 24, "paso": 1, "min": 0, "max": 32, "unidad": "/",
             "ayuda": "Si lo escribes en la IP con barra, se usa ese."},
        ],
        "calculo": r"""
var s = String(v.ip).trim(), pre = v.pre;
if (s.indexOf("/") >= 0) { var pp = s.split("/"); s = pp[0].trim(); pre = Number(pp[1]); }
var o = s.split(".");
if (o.length !== 4) return "Escribe una IP con cuatro números separados por puntos, como 192.168.1.10.";
var ip = 0;
for (var i = 0; i < 4; i++) {
  if (!/^\d{1,3}$/.test(o[i]) || Number(o[i]) > 255) return "Cada número de la IP tiene que ir de 0 a 255.";
  ip = ip * 256 + Number(o[i]);
}
if (!(pre >= 0 && pre <= 32 && Math.floor(pre) === pre)) return "El prefijo tiene que ser un número entero entre 0 y 32.";
var total = Math.pow(2, 32 - pre), red = Math.floor(ip / total) * total, bc = red + total - 1;
var aIP = function (n) { return [Math.floor(n / 16777216) % 256, Math.floor(n / 65536) % 256, Math.floor(n / 256) % 256, n % 256].join("."); };
var hosts = pre <= 30 ? total - 2 : (pre === 31 ? 2 : 1);
var ini = pre <= 30 ? red + 1 : red, fin = pre <= 30 ? bc - 1 : bc;
var a = Math.floor(ip / 16777216), b = Math.floor(ip / 65536) % 256;
var tipo = "Pública";
if (a === 10 || (a === 172 && b >= 16 && b <= 31) || (a === 192 && b === 168)) tipo = "Privada (RFC 1918)";
else if (a === 127) tipo = "Loopback (el propio equipo)";
else if (a === 169 && b === 254) tipo = "Enlace local (APIPA)";
else if (a === 100 && b >= 64 && b <= 127) tipo = "Compartida CGNAT (RFC 6598)";
else if (a >= 224 && a <= 239) tipo = "Multicast";
else if (a >= 240) tipo = "Reservada";
var clase = a < 128 ? "A" : a < 192 ? "B" : a < 224 ? "C" : a < 240 ? "D" : "E";
return [["Rango de IP útiles", aIP(ini) + " – " + aIP(fin), "texto"],
        ["Máscara de subred", aIP(4294967296 - total) + " (/" + pre + ")", "texto"],
        ["Dirección de red", aIP(red), "texto"],
        ["Dirección de broadcast", pre <= 30 ? aIP(bc) : "No tiene (/" + pre + ")", "texto"],
        ["Hosts útiles", hosts, "int"], ["Direcciones en total", total, "int"],
        ["Máscara comodín (wildcard)", aIP(total - 1), "texto"],
        ["Tipo de dirección", tipo + " · clase " + clase, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula una subred</h2>
<p>Una dirección IPv4 tiene 32 bits. El <strong>prefijo</strong> (/24, /16…) dice cuántos de esos bits son de la red; el resto identifica a cada equipo dentro de ella.</p>
<code class="formula">direcciones = 2^(32 − prefijo) &nbsp;&nbsp; hosts útiles = direcciones − 2</code>
<p>Se restan dos porque la primera dirección es la <strong>de red</strong> y la última es la de <strong>broadcast</strong> (difusión a todos). La máscara son los bits de red a 1: un /24 es 255.255.255.0.</p>
<h2>Ejemplo</h2>
<p>192.168.1.10/24: la red es 192.168.1.0, el broadcast 192.168.1.255 y los equipos pueden usar de 192.168.1.1 a 192.168.1.254, es decir, <strong>254 hosts</strong>.</p>
<p>Casos especiales: un /31 se usa en enlaces entre dos routers y sus dos direcciones son útiles (RFC 3021), y un /32 es un único equipo.</p>
""",
        "faq": [
            ("¿Qué máscara corresponde a cada prefijo?", "/8 es 255.0.0.0, /16 es 255.255.0.0, /24 es 255.255.255.0, /25 es 255.255.255.128, /26 es 255.255.255.192, /27 es 255.255.255.224 y /28 es 255.255.255.240."),
            ("¿Qué IP son privadas?", "Las de los rangos 10.0.0.0/8, 172.16.0.0/12 y 192.168.0.0/16 (RFC 1918). Se usan en redes de casa y de empresa y no salen a internet sin NAT."),
            ("¿Sirve para IPv6?", "No: esta calculadora es para IPv4. En IPv6 las subredes suelen ser /64 y no hay dirección de broadcast."),
        ],
        "relacionadas": ["binario-decimal-hexadecimal", "megabits-a-megabytes", "velocidad-internet-necesaria"],
    },
    {
        "slug": "espacio-fotos-movil",
        "titulo": "¿Cuántas fotos y vídeos caben en mi móvil?",
        "titulo_seo": "Cuántas fotos o minutos de vídeo caben en el móvil",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántas fotos o cuántos minutos de vídeo en 1080p o 4K caben en el espacio libre de tu móvil, tarjeta o pendrive.",
        "palabras": ["cuantas fotos caben", "espacio movil", "minutos de video 4k", "almacenamiento movil", "gb fotos"],
        "intro": "Pon el espacio libre que te queda (lo ves en Ajustes > Almacenamiento), el tamaño de tus fotos y la calidad de vídeo con la que grabas.",
        "campos": [
            {"id": "libre", "etiqueta": "Espacio libre", "valor": 32, "paso": "any", "min": 0, "unidad": "GB"},
            {"id": "foto", "etiqueta": "Tamaño medio de una foto", "valor": 3, "paso": "any", "min": 0, "unidad": "MB",
             "ayuda": "Una foto de 12 MP ocupa de 1,5 a 4 MB; una de 48 MP, de 5 a 10 MB."},
            {"id": "video", "etiqueta": "Calidad del vídeo", "tipo": "opciones", "valor": "4k30",
             "opciones": [("720p30", "720p a 30 fps (unos 40 MB/min)"), ("1080p30", "1080p a 30 fps (unos 60 MB/min)"),
                          ("1080p60", "1080p a 60 fps (unos 90 MB/min)"), ("4k30", "4K a 30 fps (unos 170 MB/min)"),
                          ("4k60", "4K a 60 fps (unos 400 MB/min)"), ("propio", "Otro: escribo los MB por minuto")]},
            {"id": "mbmin", "etiqueta": "MB por minuto de vídeo", "valor": 130, "paso": "any", "min": 0, "unidad": "MB/min",
             "segun": {"video": {"720p30": None, "1080p30": None, "1080p60": None, "4k30": None, "4k60": None}}},
        ],
        "calculo": r"""
var tasas = { "720p30": 40, "1080p30": 60, "1080p60": 90, "4k30": 170, "4k60": 400 };
var mm = v.video === "propio" ? v.mbmin : tasas[v.video];
if (!(v.libre >= 0)) return "El espacio libre no puede ser negativo.";
if (!(v.foto > 0) || !(mm > 0)) return "El tamaño de la foto y los MB por minuto tienen que ser mayores que 0.";
var mb = v.libre * 1000, minutos = mb / mm;
return [["Fotos que caben", Math.floor(mb / v.foto), "int"],
        ["Minutos de vídeo", Math.floor(minutos), "int"],
        ["Horas de vídeo", minutos / 60, "num"],
        ["Repartiendo mitad y mitad: fotos", Math.floor(mb / 2 / v.foto), "int"],
        ["Repartiendo mitad y mitad: minutos de vídeo", Math.floor(minutos / 2), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se pasa el espacio libre a megabytes (los fabricantes usan 1 GB = 1000 MB) y se divide entre lo que ocupa cada foto o cada minuto de vídeo:</p>
<code class="formula">fotos = espacio (MB) / MB por foto &nbsp;&nbsp; minutos = espacio (MB) / MB por minuto</code>
<h2>Cuánto ocupa el vídeo</h2>
<p>Los valores por minuto son los aproximados que indica Apple para el formato de alta eficiencia (HEVC) del iPhone; en Android con HEVC son parecidos. Si grabas en formato «más compatible» (H.264), el vídeo ocupa alrededor de un 50 % más.</p>
<h2>Ejemplo</h2>
<p>Con 32 GB libres y fotos de 3 MB caben unas <strong>10 666 fotos</strong>, o 188 minutos (algo más de 3 horas) de vídeo en 4K a 30 fps.</p>
""",
        "faq": [
            ("¿Por qué mi móvil de 128 GB tiene menos espacio?", "Porque el sistema operativo y las apps ocupan parte, y porque el móvil cuenta en GiB (1024 MB) mientras el fabricante vende en GB (1000 MB)."),
            ("¿Las fotos en HEIC ocupan menos?", "Sí: el formato HEIC (alta eficiencia) ocupa aproximadamente la mitad que un JPEG con la misma calidad."),
            ("¿Cuánto ocupa una foto en RAW?", "Mucho más: de 25 a 80 MB según la cámara. Si disparas en RAW, pon ese tamaño en el campo de la foto."),
        ],
        "relacionadas": ["mb-gb", "tamano-archivo-video", "megabits-a-megabytes"],
    },
    {
        "slug": "ppi-pantalla",
        "titulo": "Calculadora de PPI: píxeles por pulgada de una pantalla",
        "titulo_seo": "Calcular los PPI (píxeles por pulgada) de una pantalla",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la densidad de píxeles (PPI) de un monitor, móvil o tele según su resolución y sus pulgadas, el tamaño del píxel y la distancia para no verlos.",
        "palabras": ["ppi", "pixeles por pulgada", "densidad de pixeles", "dpi pantalla", "monitor 27 pulgadas 1440p"],
        "intro": "Pon la resolución de la pantalla (ancho y alto en píxeles) y su diagonal en pulgadas.",
        "campos": [
            {"id": "w", "etiqueta": "Resolución: ancho", "valor": 1920, "paso": 1, "min": 1, "unidad": "px"},
            {"id": "h", "etiqueta": "Resolución: alto", "valor": 1080, "paso": 1, "min": 1, "unidad": "px"},
            {"id": "d", "etiqueta": "Diagonal de la pantalla", "valor": 24, "paso": "any", "min": 0, "unidad": "pulgadas"},
        ],
        "calculo": r"""
if (!(v.w > 0) || !(v.h > 0) || !(v.d > 0)) return "La resolución y las pulgadas tienen que ser mayores que 0.";
var dp = Math.sqrt(v.w * v.w + v.h * v.h), ppi = dp / v.d;
var ancho = v.d * v.w / dp * 2.54, alto = v.d * v.h / dp * 2.54;
return [["Densidad (PPI)", ppi, "num"], ["Tamaño de cada píxel (mm)", 25.4 / ppi, "num"],
        ["Píxeles en total", v.w * v.h, "int"],
        ["Ancho de la pantalla (cm)", ancho, "num"], ["Alto de la pantalla (cm)", alto, "num"],
        ["Distancia a la que dejas de ver los píxeles (cm)", 3438 / ppi * 2.54, "num"]];
""",
        "explicacion": """
<h2>Fórmula de los PPI</h2>
<p>Se calcula cuántos píxeles hay en la diagonal (con el teorema de Pitágoras) y se divide entre las pulgadas de la diagonal:</p>
<code class="formula">PPI = √(ancho² + alto²) / pulgadas</code>
<h2>Ejemplo</h2>
<p>Un monitor Full HD (1920 × 1080) de 24 pulgadas: √(1920² + 1080²) = 2202,9 píxeles en la diagonal, entre 24 = <strong>91,8 PPI</strong>. El mismo panel en 27 pulgadas con 2560 × 1440 tiene 108,8 PPI.</p>
<h2>Distancia de visión</h2>
<p>Con vista normal (agudeza de 1 minuto de arco) dejas de distinguir los píxeles a partir de unas 3438 / PPI pulgadas. Para el monitor del ejemplo son unos 95 cm.</p>
""",
        "faq": [
            ("¿PPI y DPI son lo mismo?", "No exactamente: PPI son píxeles por pulgada de una pantalla o imagen, y DPI son puntos de tinta por pulgada de una impresora. En la práctica se usan como sinónimos."),
            ("¿Cuántos PPI son buenos para un monitor?", "Para escritorio, a unos 60 cm, a partir de unos 100 PPI se ve nítido y por encima de 140 PPI es difícil ver los píxeles. En un móvil, que se mira más cerca, se buscan 300 PPI o más."),
            ("¿Las pulgadas son de la diagonal?", "Sí: las pulgadas de una pantalla siempre se miden en diagonal, de esquina a esquina de la zona visible."),
        ],
        "relacionadas": ["pulgadas-pantalla", "pixeles-a-centimetros", "cm-pulgadas"],
    },
    {
        "slug": "consumo-ordenador",
        "titulo": "¿Cuánto gasta de luz un ordenador o una consola?",
        "titulo_seo": "Consumo eléctrico de un ordenador o una consola al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto gasta de luz al mes y al año tu PC, portátil, PlayStation, Xbox o Switch según su potencia, las horas de uso y el precio del kWh.",
        "palabras": ["consumo ordenador", "cuanto gasta un pc", "consumo ps5", "gasto luz consola", "consumo pc gaming", "kwh ordenador"],
        "intro": "Elige el equipo o pon su potencia media, cuántas horas lo usas y lo que pagas por el kWh (lo ves en tu factura).",
        "campos": [
            {"id": "eq", "etiqueta": "Equipo", "tipo": "opciones", "valor": "gaming",
             "opciones": [("portatil", "Portátil (unos 50 W)"), ("oficina", "PC de sobremesa para oficina (unos 100 W)"),
                          ("gaming", "PC gaming jugando (unos 400 W)"), ("ps5", "PlayStation 5 jugando (unos 200 W)"),
                          ("xbox", "Xbox Series X jugando (unos 160 W)"), ("switch", "Nintendo Switch en la base (unos 15 W)"),
                          ("propio", "Otro: escribo la potencia")]},
            {"id": "w", "etiqueta": "Potencia media en uso", "valor": 250, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"eq": {"portatil": None, "oficina": None, "gaming": None, "ps5": None, "xbox": None, "switch": None}},
             "ayuda": "Incluye el monitor si quieres contarlo (de 20 a 40 W)."},
            {"id": "h", "etiqueta": "Horas de uso al día", "valor": 3, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "dias", "etiqueta": "Días de uso a la semana", "valor": 7, "paso": 1, "min": 0, "max": 7},
            {"id": "sb", "etiqueta": "Consumo apagado o en reposo", "valor": 2, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Lo que gasta enchufado sin usarlo. Ponlo a 0 si lo desenchufas."},
            {"id": "precio", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var pot = { portatil: 50, oficina: 100, gaming: 400, ps5: 200, xbox: 160, switch: 15 };
var P = v.eq === "propio" ? v.w : pot[v.eq];
if (v.h < 0 || v.h > 24) return "Las horas al día tienen que estar entre 0 y 24.";
if (v.dias < 0 || v.dias > 7) return "Los días a la semana tienen que estar entre 0 y 7.";
var uso = v.h * v.dias * 365 / 7, reposo = 8760 - uso;
var kwh = (P * uso + v.sb * reposo) / 1000;
return [["Coste al año", kwh * v.precio, "eur"], ["Coste al mes", kwh * v.precio / 12, "eur"],
        ["Consumo al año (kWh)", kwh, "num"], ["Coste por hora de uso (céntimos)", P / 1000 * v.precio * 100, "num"],
        ["De ello, en reposo (kWh/año)", v.sb * reposo / 1000, "num"], ["Horas de uso al año", uso, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica la potencia por las horas de uso al año y se suma lo que gasta el resto del tiempo en reposo. Después se pasa a kWh y se multiplica por el precio:</p>
<code class="formula">kWh/año = (W en uso · horas de uso + W en reposo · horas restantes) / 1000</code>
<h2>Ejemplo</h2>
<p>Un PC gaming de 400 W, 3 horas al día todos los días: 1095 horas × 400 W = 438 kWh. El resto del año, 7665 horas a 2 W, suma 15,3 kWh. En total 453,3 kWh, que a 0,15 €/kWh son <strong>68 € al año</strong>.</p>
<h2>Sobre las potencias</h2>
<p>Las potencias de la lista son medias aproximadas jugando o trabajando. La potencia de la fuente de alimentación no es lo que gasta: un PC con fuente de 750 W suele consumir bastante menos. Para saberlo con exactitud, usa un enchufe medidor.</p>
""",
        "faq": [
            ("¿Gasta mucho un PC gaming?", "Jugando puede gastar de 300 a 600 W, como un pequeño radiador. Navegando o en el escritorio baja a 60-100 W."),
            ("¿Cuánto gasta una PS5 en modo reposo?", "En modo reposo con descargas activadas gasta unos pocos vatios; apagada del todo, menos de 1 W."),
            ("¿Gasta más dejarlo encendido toda la noche?", "Sí. Un PC encendido sin hacer nada gasta 50-100 W: 8 horas cada noche son de 150 a 300 kWh al año."),
        ],
        "relacionadas": ["consumo-electrico", "consumo-standby", "precio-hora-luz", "consumo-electrodomesticos"],
    },
    {
        "slug": "fuente-alimentacion-pc",
        "titulo": "Calculadora de fuente de alimentación para PC",
        "titulo_seo": "¿Qué fuente de alimentación necesito? Calculadora de vatios del PC",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos vatios de fuente de alimentación necesita tu PC según el procesador, la tarjeta gráfica, los discos y los ventiladores, con margen de seguridad.",
        "palabras": ["fuente de alimentacion pc", "cuantos vatios necesito", "calculadora psu", "fuente pc gaming", "watts fuente"],
        "intro": "Pon el consumo de tu procesador y de tu tarjeta gráfica (vienen en sus especificaciones como TDP o TGP) y cuántos discos y ventiladores llevas.",
        "campos": [
            {"id": "cpu", "etiqueta": "Consumo del procesador (TDP)", "valor": 125, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Si el fabricante da un consumo máximo en turbo (PPT o PL2), usa ese."},
            {"id": "gpu", "etiqueta": "Consumo de la tarjeta gráfica (TGP)", "valor": 220, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Pon 0 si usas la gráfica integrada."},
            {"id": "ssd", "etiqueta": "Número de SSD", "valor": 2, "paso": 1, "min": 0},
            {"id": "hdd", "etiqueta": "Número de discos duros mecánicos", "valor": 0, "paso": 1, "min": 0},
            {"id": "fan", "etiqueta": "Número de ventiladores", "valor": 4, "paso": 1, "min": 0},
            {"id": "otros", "etiqueta": "Placa base, memoria RAM y USB", "valor": 60, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "margen", "etiqueta": "Margen de seguridad", "valor": 30, "paso": "any", "min": 0, "unidad": "%",
             "ayuda": "Entre un 20 y un 40 % para picos de consumo y para que la fuente trabaje holgada."},
        ],
        "calculo": r"""
var c = v.cpu + v.gpu + v.ssd * 5 + v.hdd * 9 + v.fan * 3 + v.otros;
if (c < 0) return "Los consumos no pueden ser negativos.";
var rec = c * (1 + v.margen / 100);
var tallas = [300, 400, 450, 500, 550, 650, 750, 850, 1000, 1200, 1300, 1600, 2000], t = "más de 2000 W";
for (var i = 0; i < tallas.length; i++) if (tallas[i] >= rec) { t = tallas[i] + " W"; break; }
return [["Fuente recomendada", t, "texto"], ["Consumo máximo estimado (W)", c, "int"],
        ["Potencia con margen (W)", rec, "int"],
        ["Carga de la fuente recomendada a consumo máximo", t.indexOf("más") < 0 ? c / parseInt(t, 10) * 100 : NaN, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suma lo que puede consumir cada componente a la vez y se le añade un margen. Después se elige el primer tamaño de fuente comercial que lo cubre:</p>
<code class="formula">consumo = CPU + GPU + 5 W por SSD + 9 W por disco duro + 3 W por ventilador + placa y RAM</code>
<code class="formula">fuente ≥ consumo · (1 + margen)</code>
<h2>Ejemplo</h2>
<p>Un procesador de 125 W, una gráfica de 220 W, 2 SSD, 4 ventiladores y 60 W de placa y RAM suman 427 W. Con un 30 % de margen salen 555 W, así que la fuente recomendada es de <strong>650 W</strong>.</p>
<h2>Por qué hace falta margen</h2>
<p>Las tarjetas gráficas modernas tienen picos de consumo de milisegundos muy por encima de su TGP, y una fuente rinde mejor y hace menos ruido entre el 40 y el 80 % de su carga. Consulta también la fuente mínima que recomienda el fabricante de tu gráfica.</p>
""",
        "faq": [
            ("¿Una fuente de más vatios gasta más luz?", "No: el PC solo toma lo que necesita. Una fuente sobredimensionada solo cuesta más dinero y puede ser algo menos eficiente con poca carga."),
            ("¿Qué significa la certificación 80 Plus?", "Indica la eficiencia: una fuente 80 Plus Gold pierde en calor menos del 10 % de la energía a media carga. Cuanto mejor la certificación, menos gasta en la pared."),
            ("¿Dónde veo el consumo de mi gráfica?", "En la ficha del fabricante aparece como TGP, TBP o «consumo de la tarjeta», junto con la fuente mínima recomendada."),
        ],
        "relacionadas": ["consumo-ordenador", "vatios-a-amperios", "consumo-electrico"],
    },
    {
        "slug": "raid-capacidad",
        "titulo": "Calculadora de RAID: capacidad útil de RAID 0, 1, 5, 6 y 10",
        "titulo_seo": "Calculadora RAID: capacidad útil y discos que pueden fallar",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la capacidad útil de un RAID 0, 1, 5, 6 o 10 según el número y el tamaño de los discos, cuántos pueden fallar y cuánto espacio se pierde.",
        "palabras": ["calculadora raid", "raid 5 capacidad", "raid 1", "raid 6", "raid 10", "nas discos", "capacidad util raid"],
        "intro": "Elige el tipo de RAID, cuántos discos vas a usar y la capacidad de cada uno. Si son de tamaños distintos, pon el del más pequeño.",
        "campos": [
            {"id": "nivel", "etiqueta": "Tipo de RAID", "tipo": "opciones", "valor": "r5",
             "opciones": [("r0", "RAID 0 (bandas, sin protección)"), ("r1", "RAID 1 (espejo)"), ("r5", "RAID 5 (paridad simple)"),
                          ("r6", "RAID 6 (paridad doble)"), ("r10", "RAID 10 (espejo + bandas)")]},
            {"id": "n", "etiqueta": "Número de discos", "valor": 4, "paso": 1, "min": 1},
            {"id": "tam", "etiqueta": "Capacidad de cada disco", "valor": 4, "paso": "any", "min": 0, "unidad": "TB"},
        ],
        "calculo": r"""
var n = v.n, t = v.tam, util, fallos;
if (!(n >= 1) || Math.floor(n) !== n) return "El número de discos tiene que ser un número entero.";
if (!(t > 0)) return "La capacidad de los discos tiene que ser mayor que 0.";
if (v.nivel === "r0") { if (n < 2) return "RAID 0 necesita al menos 2 discos."; util = n * t; fallos = "Ninguno: si falla uno, se pierde todo"; }
else if (v.nivel === "r1") { if (n < 2) return "RAID 1 necesita al menos 2 discos."; util = t; fallos = (n - 1) + (n - 1 === 1 ? " disco" : " discos"); }
else if (v.nivel === "r5") { if (n < 3) return "RAID 5 necesita al menos 3 discos."; util = (n - 1) * t; fallos = "1 disco"; }
else if (v.nivel === "r6") { if (n < 4) return "RAID 6 necesita al menos 4 discos."; util = (n - 2) * t; fallos = "2 discos cualesquiera"; }
else { if (n < 4 || n % 2) return "RAID 10 necesita un número par de discos, al menos 4."; util = n / 2 * t; fallos = "1 seguro; hasta " + n / 2 + " si son de parejas distintas"; }
return [["Capacidad útil (TB)", util, "num"], ["Capacidad que verá el sistema (TiB)", util * 1e12 / Math.pow(2, 40), "num"],
        ["Discos que pueden fallar sin perder datos", fallos, "texto"],
        ["Capacidad bruta (TB)", n * t, "num"], ["Espacio para protección (TB)", n * t - util, "num"],
        ["Aprovechamiento", util / (n * t) * 100, "pct"]];
""",
        "explicacion": """
<h2>Capacidad de cada tipo de RAID</h2>
<p>Con <em>n</em> discos de capacidad <em>C</em> (si son distintos, cuenta el más pequeño):</p>
<ul>
<li><strong>RAID 0</strong>: n · C. Reparte los datos entre todos: más velocidad, ninguna protección.</li>
<li><strong>RAID 1</strong>: C. Todos los discos guardan lo mismo.</li>
<li><strong>RAID 5</strong>: (n − 1) · C. Un disco de paridad repartido; aguanta el fallo de uno.</li>
<li><strong>RAID 6</strong>: (n − 2) · C. Doble paridad; aguanta dos fallos.</li>
<li><strong>RAID 10</strong>: n / 2 · C. Parejas en espejo unidas en bandas.</li>
</ul>
<h2>Ejemplo</h2>
<p>Cuatro discos de 4 TB en RAID 5 dan 3 · 4 = <strong>12 TB útiles</strong> (un 75 %), que el sistema mostrará como unos 10,9 TiB.</p>
""",
        "faq": [
            ("¿Un RAID es una copia de seguridad?", "No. Protege contra el fallo de un disco, pero no contra borrados, virus, ransomware o un incendio. Hace falta además una copia en otro lugar."),
            ("¿Por qué mi NAS muestra menos espacio?", "Porque los discos se venden en TB (10¹² bytes) y el sistema cuenta en TiB (2⁴⁰ bytes), un 9 % menos, y además el sistema de archivos reserva algo de espacio."),
            ("¿RAID 5 o RAID 6 con discos grandes?", "Con discos de más de 8 TB se recomienda RAID 6: la reconstrucción tras un fallo tarda muchas horas y, si falla otro disco en ese tiempo, un RAID 5 pierde los datos."),
        ],
        "relacionadas": ["copia-seguridad-tiempo", "mb-gb", "espacio-fotos-movil"],
    },
    {
        "slug": "copia-seguridad-tiempo",
        "titulo": "¿Cuánto tarda una copia de seguridad?",
        "titulo_seo": "Calculadora del tiempo de una copia de seguridad",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto tarda en hacerse una copia de seguridad completa o incremental según el tamaño de los datos y la velocidad del disco, la red o la nube.",
        "palabras": ["tiempo copia de seguridad", "cuanto tarda backup", "copiar 1 tb usb 3", "velocidad copia disco", "subir a la nube"],
        "intro": "Pon cuántos datos vas a copiar y a dónde. Para la nube, la velocidad que cuenta es la de subida de tu conexión.",
        "campos": [
            {"id": "tam", "etiqueta": "Datos a copiar", "valor": 500, "paso": "any", "min": 0},
            {"id": "ud", "etiqueta": "Unidad", "tipo": "opciones", "valor": "GB", "opciones": [("GB", "GB"), ("TB", "TB")]},
            {"id": "medio", "etiqueta": "Destino de la copia", "tipo": "opciones", "valor": "usb3",
             "opciones": [("usb2", "Disco externo USB 2.0 (unos 35 MB/s)"), ("usb3", "Disco duro externo USB 3.0 (unos 120 MB/s)"),
                          ("ssdusb", "SSD externo USB 3.2 (unos 450 MB/s)"), ("nas1g", "NAS por cable Gigabit (unos 110 MB/s)"),
                          ("wifi", "NAS por wifi (unos 40 MB/s)"), ("nube", "Nube: escribo mi velocidad de subida"),
                          ("propio", "Otro: escribo la velocidad en MB/s")]},
            {"id": "mbs", "etiqueta": "Velocidad de copia", "valor": 200, "paso": "any", "min": 0, "unidad": "MB/s",
             "segun": {"medio": {"usb2": None, "usb3": None, "ssdusb": None, "nas1g": None, "wifi": None, "nube": None}}},
            {"id": "sub", "etiqueta": "Velocidad de subida", "valor": 100, "paso": "any", "min": 0, "unidad": "Mbps",
             "segun": {"medio": {"usb2": None, "usb3": None, "ssdusb": None, "nas1g": None, "wifi": None, "propio": None}}},
            {"id": "cambio", "etiqueta": "Datos que cambian entre copias", "valor": 5, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "ayuda": "Para estimar una copia incremental, que solo copia lo nuevo."},
        ],
        "calculo": r"""
var vel = { usb2: 35, usb3: 120, ssdusb: 450, nas1g: 110, wifi: 40 };
var r = v.medio === "propio" ? v.mbs : v.medio === "nube" ? v.sub / 8 * 0.9 : vel[v.medio];
if (!(r > 0)) return "La velocidad tiene que ser mayor que 0.";
if (v.tam < 0) return "Los datos no pueden ser negativos.";
var mb = v.tam * (v.ud === "TB" ? 1e6 : 1000), s = mb / r;
var dur = function (x) {
  var m = Math.round(x / 60);
  if (m < 1) return Math.max(1, Math.round(x)) + " s";
  if (m < 60) return m + " min";
  var h = Math.floor(m / 60), mi = m % 60;
  if (h < 48) return h + " h " + mi + " min";
  return (x / 86400).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " días";
};
return [["Copia completa", dur(s), "texto"], ["Copia incremental", dur(s * v.cambio / 100), "texto"],
        ["Velocidad usada (MB/s)", r, "num"], ["Datos por hora (GB)", r * 3.6, "num"], ["Horas de la copia completa", s / 3600, "horas"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tiempo es el tamaño de los datos dividido entre la velocidad real de copia:</p>
<code class="formula">tiempo (s) = datos (MB) / velocidad (MB/s)</code>
<p>Para la nube, la velocidad de subida en megabits se divide entre 8 para pasarla a megabytes y se le quita un 10 % por el protocolo.</p>
<h2>Ejemplo</h2>
<p>500 GB a un disco USB 3.0 a 120 MB/s: 500 000 / 120 = 4167 s, es decir, <strong>1 h 9 min</strong>. Subirlos a la nube con 100 Mbps de subida (unos 11,25 MB/s) lleva unas 12 horas y media.</p>
<h2>Velocidades orientativas</h2>
<p>Las velocidades de la lista son típicas copiando archivos grandes. Con muchos archivos pequeños (fotos, documentos) la copia puede ir varias veces más lenta.</p>
""",
        "faq": [
            ("¿Qué es una copia incremental?", "Una copia que solo guarda lo que ha cambiado desde la anterior. Tras la primera copia completa, las siguientes suelen tardar minutos."),
            ("¿Por qué va más lento con muchos archivos?", "Porque por cada archivo el sistema tiene que crear la entrada, leer sus datos y cerrar, y eso añade una pausa fija que con miles de archivos pesa más que el tamaño."),
            ("¿Qué es la regla 3-2-1?", "Tener 3 copias de tus datos, en 2 soportes distintos y 1 de ellas fuera de casa, por ejemplo en la nube."),
        ],
        "relacionadas": ["tiempo-descarga", "megabits-a-megabytes", "raid-capacidad"],
    },
    {
        "slug": "coste-nube-almacenamiento",
        "titulo": "Calculadora del coste de almacenamiento en la nube",
        "titulo_seo": "¿Cuánto cuesta guardar archivos en la nube? Calculadora",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto cuesta al año guardar tus archivos en la nube según los GB, lo que crecen cada mes y el precio por GB, con descargas incluidas.",
        "palabras": ["coste almacenamiento nube", "precio por gb nube", "coste s3", "almacenamiento cloud precio", "cuanto cuesta 1 tb en la nube"],
        "intro": "Pon cuántos datos guardas hoy, cuánto crecen al mes y el precio por GB y mes de tu proveedor (aparece en su tabla de precios).",
        "campos": [
            {"id": "gb", "etiqueta": "Datos guardados hoy", "valor": 500, "paso": "any", "min": 0, "unidad": "GB"},
            {"id": "crec", "etiqueta": "Datos nuevos cada mes", "valor": 10, "paso": "any", "min": 0, "unidad": "GB"},
            {"id": "precio", "etiqueta": "Precio de almacenamiento", "valor": 0.02, "paso": "any", "min": 0, "unidad": "€/GB al mes"},
            {"id": "desc", "etiqueta": "Datos descargados al mes", "valor": 0, "paso": "any", "min": 0, "unidad": "GB",
             "ayuda": "Muchos proveedores cobran la salida de datos aparte."},
            {"id": "pdesc", "etiqueta": "Precio de descarga", "valor": 0.08, "paso": "any", "min": 0, "unidad": "€/GB"},
            {"id": "anios", "etiqueta": "Años", "valor": 1, "paso": 1, "min": 1, "max": 50},
        ],
        "calculo": r"""
var M = Math.round(v.anios * 12);
if (!(M >= 1)) return "Pon al menos 1 año.";
var gbmes = M * v.gb + v.crec * M * (M - 1) / 2;
var alm = gbmes * v.precio, sal = v.desc * v.pdesc * M, tot = alm + sal;
var fin = v.gb + v.crec * (M - 1);
return [["Coste total", tot, "eur"], ["Coste medio al año", tot / v.anios, "eur"],
        ["Coste del primer mes", v.gb * v.precio + v.desc * v.pdesc, "eur"],
        ["Coste del último mes", fin * v.precio + v.desc * v.pdesc, "eur"],
        ["De ello, descargas", sal, "eur"], ["Datos guardados al final (GB)", fin, "num"],
        ["Precio por TB al mes", v.precio * 1000, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada mes pagas el precio por GB multiplicado por lo que tienes guardado ese mes. Si cada mes añades lo mismo, lo guardado crece en línea recta:</p>
<code class="formula">coste = precio · (M · GB iniciales + crecimiento · M · (M − 1) / 2) + descargas</code>
<p>Donde M es el número de meses. Las descargas se cobran aparte: GB descargados al mes por el precio de descarga y por M.</p>
<h2>Ejemplo</h2>
<p>500 GB que crecen 10 GB al mes, a 0,02 €/GB, durante un año: 12 · 500 + 10 · 66 = 6660 GB·mes, que cuestan <strong>133,20 €</strong>. El último mes guardas 610 GB y pagas 12,20 €.</p>
""",
        "faq": [
            ("¿Qué precio pongo?", "El de la tabla de tu proveedor para la clase de almacenamiento que usas. El almacenamiento estándar de los grandes proveedores suele rondar los 2 céntimos por GB y mes, y el de archivo (acceso poco frecuente) cuesta bastante menos."),
            ("¿Compensa más un plan de cuota fija?", "Los planes personales (por ejemplo 2 TB por una cuota mensual) suelen salir más baratos por GB si llenas buena parte del espacio. El pago por uso compensa cuando guardas poco o para empresas."),
            ("¿Cuesta lo mismo subir que bajar datos?", "Normalmente subir es gratis y lo que se cobra es la descarga (salida de datos) y el número de operaciones."),
        ],
        "relacionadas": ["copia-seguridad-tiempo", "mb-gb", "raid-capacidad"],
    },
    {
        "slug": "fortaleza-contrasena",
        "titulo": "¿Es segura mi contraseña? Tiempo para adivinarla",
        "titulo_seo": "Comprobar la fortaleza de una contraseña: tiempo de fuerza bruta",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la entropía de una contraseña y cuánto tardaría un atacante en adivinarla por fuerza bruta, online o con una tarjeta gráfica. Todo se calcula en tu navegador.",
        "palabras": ["fortaleza contraseña", "es segura mi contraseña", "tiempo fuerza bruta", "entropia contraseña", "cuanto se tarda en hackear una contraseña"],
        "intro": "Escribe una contraseña parecida a la tuya (mejor no la real: misma longitud y tipos de caracteres). No se envía a ningún sitio: el cálculo se hace en tu navegador.",
        "campos": [
            {"id": "pwd", "etiqueta": "Contraseña", "tipo": "texto", "valor": "Gato.Verde-2024", "ejemplo": "Escribe una contraseña de prueba"},
            {"id": "atq", "etiqueta": "Tipo de ataque", "tipo": "opciones", "valor": "rapido",
             "opciones": [("online", "Online, contra una web con límite (1000 intentos/s)"),
                          ("lento", "Robo de la base de datos con hash lento, tipo bcrypt (100 000 intentos/s)"),
                          ("rapido", "Robo con hash rápido, tipo MD5, con tarjetas gráficas (10 000 millones/s)"),
                          ("masivo", "Granja de ordenadores muy potente (1 billón/s)")]},
        ],
        "calculo": r"""
var p = String(v.pwd), ch = Array.from(p), L = ch.length;
if (!L) return "Escribe una contraseña para ver su fortaleza.";
var low = /[a-z]/.test(p), up = /[A-Z]/.test(p), dig = /[0-9]/.test(p), sym = /[ -\/:-@\[-`{-~]/.test(p), otro = /[^\x20-\x7e]/.test(p);
var pool = (low ? 26 : 0) + (up ? 26 : 0) + (dig ? 10 : 0) + (sym ? 33 : 0) + (otro ? 100 : 0);
var bits = L * Math.log2(pool);
var rate = { online: 1e3, lento: 1e5, rapido: 1e10, masivo: 1e12 }[v.atq];
var comunes = ["123456", "123456789", "12345678", "password", "qwerty", "111111", "12345", "1234567890", "abc123", "contraseña", "iloveyou", "admin", "000000", "123123", "password1", "qwerty123", "1q2w3e4r", "teamo", "barcelona", "realmadrid"];
var seg = Math.pow(2, bits - 1) / rate;
var dur = function (s) {
  if (s < 1) return "menos de 1 segundo";
  var u = [[31557600, "años"], [86400, "días"], [3600, "horas"], [60, "minutos"], [1, "segundos"]];
  for (var i = 0; i < u.length; i++) if (s >= u[i][0]) {
    var x = s / u[i][0];
    if (i === 0 && x >= 1e12) return "más de un billón de años";
    if (i === 0 && x >= 1e6) return (x / 1e6).toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " millones de años";
    return x.toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " " + u[i][1];
  }
};
var nivel = bits < 28 ? "Muy débil" : bits < 36 ? "Débil" : bits < 60 ? "Aceptable" : bits < 80 ? "Fuerte" : "Muy fuerte";
var aviso = "Ninguno";
if (comunes.indexOf(p.toLowerCase()) >= 0) { nivel = "Muy débil"; aviso = "Está entre las contraseñas más usadas: se adivina al instante con un diccionario"; seg = 0; }
else if (/^(.)\1+$/.test(p)) { nivel = "Muy débil"; aviso = "Es un mismo carácter repetido"; }
else if (/^[a-zñ]+[0-9]{1,4}$/i.test(p)) aviso = "Una palabra seguida de números es de lo primero que prueban los atacantes";
return [["Tiempo medio para adivinarla", seg === 0 ? "al instante" : dur(seg), "texto"], ["Nivel", nivel, "texto"],
        ["Entropía (bits)", bits, "num"], ["Longitud (caracteres)", L, "int"],
        ["Caracteres posibles por posición", pool, "int"], ["Aviso", aviso, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se mira qué tipos de caracteres usa la contraseña (26 minúsculas, 26 mayúsculas, 10 cifras, 33 símbolos) y se calcula cuántas combinaciones hay de esa longitud. La <strong>entropía</strong> lo expresa en bits:</p>
<code class="formula">entropía = longitud · log₂(caracteres posibles) &nbsp;&nbsp; tiempo medio = 2^(entropía − 1) / intentos por segundo</code>
<p>Se divide entre dos porque, de media, el atacante acierta tras probar la mitad de las combinaciones.</p>
<h2>Ejemplo</h2>
<p>«Gato.Verde-2024» tiene 15 caracteres de los cuatro tipos (95 posibles): 15 · log₂ 95 = <strong>98,5 bits</strong>. Por fuerza bruta pura tardaría muchísimo incluso a 10 000 millones de intentos por segundo.</p>
<h2>Límites del cálculo</h2>
<p>Es el caso de la fuerza bruta pura. Los atacantes reales prueban antes diccionarios, nombres, fechas y contraseñas filtradas, así que una contraseña con palabras conocidas es más débil de lo que indica la entropía. Lo más seguro es una contraseña larga y aleatoria, distinta en cada web, guardada en un gestor de contraseñas.</p>
""",
        "faq": [
            ("¿Se envía mi contraseña a algún sitio?", "No. El cálculo se hace en tu navegador y no se guarda ni se envía. Aun así, es buena costumbre probar con una contraseña parecida y no con la real."),
            ("¿Qué longitud mínima recomiendan?", "La guía del NIST (SP 800-63B) pide al menos 8 caracteres y recomienda permitir 64 o más. En la práctica, 12 caracteres aleatorios o una frase de 4 o 5 palabras al azar es una buena base."),
            ("¿Es mejor una frase de palabras?", "Una frase de varias palabras elegidas al azar es larga y fácil de recordar. Si las palabras son aleatorias, es muy difícil de adivinar."),
        ],
        "relacionadas": ["generador-de-contrasenas", "texto-a-binario", "combinaciones-permutaciones"],
    },
]

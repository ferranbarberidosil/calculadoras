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
        "descripcion": "Calcula la entropía de una contraseña y cuánto tardaría un atacante en adivinarla por fuerza bruta. Se calcula en tu navegador, sin enviarla.",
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
    {
        "slug": "codificar-base64",
        "titulo": "Codificar y descodificar Base64 online",
        "titulo_seo": "Codificador y descodificador Base64 (texto con tildes y eñes)",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Codifica texto en Base64 o descodifica Base64 a texto al instante, con tildes, eñes y emojis (UTF-8) y opción de Base64 para URL.",
        "palabras": ["base64", "codificar base64", "descodificar base64", "decode base64", "encode base64", "base64 a texto", "base64url"],
        "intro": "Elige si quieres codificar o descodificar y pega el texto. El cálculo se hace en tu navegador.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres hacer?", "tipo": "opciones", "valor": "cod",
             "opciones": [("cod", "Codificar texto a Base64"), ("dec", "Descodificar Base64 a texto")]},
            {"id": "x", "etiqueta": "Texto", "tipo": "texto", "valor": "Hola, mundo", "ejemplo": "Pega aquí el texto o el Base64",
             "segun": {"modo": {"cod": "Texto a codificar", "dec": "Base64 a descodificar"}}},
            {"id": "url", "etiqueta": "Variante", "tipo": "opciones", "valor": "std",
             "opciones": [("std", "Base64 estándar (+ / =)"), ("url", "Base64 para URL (- _ sin =)")],
             "segun": {"modo": {"dec": None}}},
        ],
        "calculo": r"""
var A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", s = String(v.x);
if (v.modo === "cod") {
  var b = new TextEncoder().encode(s), out = "";
  for (var i = 0; i < b.length; i += 3) {
    var n = (b[i] << 16) | ((b[i + 1] || 0) << 8) | (b[i + 2] || 0);
    out += A[n >> 18 & 63] + A[n >> 12 & 63] + (i + 1 < b.length ? A[n >> 6 & 63] : "=") + (i + 2 < b.length ? A[n & 63] : "=");
  }
  if (v.url === "url") out = out.replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  return [["Base64", out || "(vacío)", "texto"], ["Bytes del texto (UTF-8)", b.length, "int"], ["Caracteres en Base64", out.length, "int"]];
}
var t = s.replace(/\s+/g, "").replace(/-/g, "+").replace(/_/g, "/");
if (!/^[A-Za-z0-9+\/]*={0,2}$/.test(t)) return "Eso no es Base64 válido: solo puede tener letras, números, + / (o - _) y = al final.";
t = t.replace(/=+$/, "");
if (t.length % 4 === 1) return "Al Base64 le falta o le sobra algún carácter: su longitud no es válida.";
var bytes = [], buf = 0, nb = 0;
for (var j = 0; j < t.length; j++) { buf = (buf << 6) | A.indexOf(t[j]); nb += 6; if (nb >= 8) { nb -= 8; bytes.push((buf >> nb) & 255); } }
var txt;
try { txt = new TextDecoder("utf-8", { fatal: true }).decode(new Uint8Array(bytes)); }
catch (e) { return [["Texto", "No es texto UTF-8 (son datos binarios)", "texto"], ["Bytes descodificados", bytes.length, "int"],
  ["Primeros bytes en hexadecimal", bytes.slice(0, 32).map(function (x) { return (x < 16 ? "0" : "") + x.toString(16); }).join(" "), "texto"]]; }
return [["Texto", txt || "(vacío)", "texto"], ["Bytes descodificados", bytes.length, "int"], ["Caracteres", Array.from(txt).length, "int"]];
""",
        "explicacion": """
<h2>Qué es Base64</h2>
<p>Base64 convierte cualquier dato en texto con solo 64 caracteres seguros (A-Z, a-z, 0-9, + y /). Se usa para meter imágenes o archivos en correos, en JSON o en URL, y en cabeceras como la autenticación básica de HTTP.</p>
<h2>Cómo funciona</h2>
<p>El texto se pasa a bytes (UTF-8) y se toman de 3 en 3: 24 bits que se parten en 4 grupos de 6 bits. Cada grupo es un número de 0 a 63 que se cambia por su carácter. Si al final sobran bytes, se completa con «=».</p>
<code class="formula">tamaño en Base64 = 4 · ⌈bytes / 3⌉</code>
<p>Por eso el Base64 ocupa alrededor de un 33 % más que el original.</p>
<h2>Ejemplo</h2>
<p>«Hola, mundo» (11 bytes) se codifica como <strong>SG9sYSwgbXVuZG8=</strong> (16 caracteres).</p>
""",
        "faq": [
            ("¿Base64 es cifrado?", "No. Cualquiera puede descodificarlo: solo cambia la forma de escribir los datos. Nunca lo uses para proteger contraseñas."),
            ("¿Qué es Base64 para URL?", "Una variante (base64url) que cambia + por - y / por _, y suele quitar los = finales, para que el resultado se pueda poner en una URL o en un nombre de archivo. Se usa en los tokens JWT."),
            ("¿Por qué termina en = o en ==?", "Es el relleno: indica que el último grupo tenía solo 2 bytes (=) o 1 byte (==) en vez de 3."),
        ],
        "relacionadas": ["texto-a-binario", "binario-decimal-hexadecimal", "fortaleza-contrasena"],
    },
    {
        "slug": "uptime-disponibilidad",
        "titulo": "Calculadora de disponibilidad (uptime): tiempo de caída permitido",
        "titulo_seo": "Calculadora de uptime y SLA: cuánto es 99,9 % de disponibilidad",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto tiempo puede estar caído un servicio al año, al mes y al día según su disponibilidad (99,9 %, 99,99 %…), o el uptime a partir de las caídas.",
        "palabras": ["uptime", "disponibilidad 99,9", "sla", "tiempo de caida permitido", "nueves de disponibilidad", "downtime"],
        "intro": "Pon el porcentaje de disponibilidad de tu SLA para ver el tiempo de caída que permite, o calcula el porcentaje a partir del tiempo que estuvo caído.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "caida",
             "opciones": [("caida", "Tiempo de caída permitido según el %"), ("pct", "Disponibilidad según el tiempo caído")]},
            {"id": "pct", "etiqueta": "Disponibilidad", "valor": 99.9, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "segun": {"modo": {"pct": None}}},
            {"id": "min", "etiqueta": "Tiempo caído", "valor": 90, "paso": "any", "min": 0, "unidad": "min",
             "segun": {"modo": {"caida": None}}},
            {"id": "per", "etiqueta": "Periodo medido", "tipo": "opciones", "valor": "mes",
             "opciones": [("dia", "Un día"), ("semana", "Una semana"), ("mes", "Un mes"), ("anio", "Un año")],
             "segun": {"modo": {"caida": None}}},
        ],
        "calculo": r"""
var dur = function (s) {
  if (s < 1) return (s * 1000).toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " ms";
  var d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60), x = Math.round(s % 60);
  if (x === 60) { x = 0; m++; }
  var p = [];
  if (d) p.push(d + " d"); if (h) p.push(h + " h"); if (m) p.push(m + " min"); if (x || !p.length) p.push(x + " s");
  return p.join(" ");
};
var Y = 365.25 * 86400, P = { dia: 86400, semana: 7 * 86400, mes: Y / 12, anio: Y };
if (v.modo === "caida") {
  if (!(v.pct >= 0 && v.pct <= 100)) return "La disponibilidad tiene que estar entre 0 y 100 %.";
  var f = 1 - v.pct / 100;
  return [["Caída permitida al año", dur(f * Y), "texto"], ["Al mes", dur(f * Y / 12), "texto"],
          ["A la semana", dur(f * 7 * 86400), "texto"], ["Al día", dur(f * 86400), "texto"],
          ["Minutos de caída al año", f * Y / 60, "num"]];
}
var T = P[v.per], caido = v.min * 60;
if (caido > T) return "El tiempo caído no puede ser mayor que el periodo.";
var d2 = (1 - caido / T) * 100;
var nueves = caido > 0 ? Math.floor(-Math.log10(caido / T) + 1e-9) : Infinity;
return [["Disponibilidad", d2.toLocaleString("es-ES", { maximumFractionDigits: 4 }) + " %", "texto"],
        ["Tiempo funcionando", dur(T - caido), "texto"],
        ["Nivel de «nueves» que cumple", caido === 0 ? "100 %: sin caídas" : (nueves < 1 ? "Menos de un nueve (por debajo del 90 %)" : nueves + (nueves === 1 ? " nueve" : " nueves")), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La disponibilidad es el porcentaje del tiempo en que un servicio funciona. El tiempo de caída permitido es el resto:</p>
<code class="formula">caída permitida = (1 − disponibilidad / 100) · periodo</code>
<p>Se toma un año de 365,25 días y un mes de un doceavo de año (30,44 días).</p>
<h2>Tabla de los «nueves»</h2>
<ul>
<li><strong>99 %</strong> (dos nueves): 3 d 15 h 39 min al año, unas 7 h 18 min al mes.</li>
<li><strong>99,9 %</strong> (tres nueves): 8 h 45 min 58 s al año, unos 43 min 50 s al mes.</li>
<li><strong>99,99 %</strong> (cuatro nueves): 52 min 36 s al año, unos 4 min 23 s al mes.</li>
<li><strong>99,999 %</strong> (cinco nueves): 5 min 16 s al año.</li>
</ul>
<h2>Al revés</h2>
<p>Si un servicio estuvo caído 90 minutos en un mes de 43 830 minutos, su disponibilidad fue de 1 − 90 / 43 830 = 99,79 %.</p>
""",
        "faq": [
            ("¿Qué es un SLA?", "Un acuerdo de nivel de servicio: el compromiso de disponibilidad que da un proveedor y, a menudo, lo que devuelve si no lo cumple."),
            ("¿Las paradas programadas cuentan?", "Depende del contrato. Muchos SLA excluyen el mantenimiento anunciado con antelación; léelo en las condiciones de tu proveedor."),
            ("¿Cómo se consigue más disponibilidad?", "Con redundancia: varios servidores, zonas o proveedores, de forma que el fallo de uno no tire el servicio. Cada nueve más suele costar bastante más que el anterior."),
        ],
        "relacionadas": ["porcentaje", "minutos-a-horas", "copia-seguridad-tiempo"],
    },
    {
        "slug": "fps-a-milisegundos",
        "titulo": "Convertir FPS a milisegundos por fotograma",
        "titulo_seo": "FPS a ms (frame time) y milisegundos a FPS",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Convierte fotogramas por segundo (FPS) a milisegundos por fotograma (frame time) y al revés, con la diferencia entre dos tasas de refresco.",
        "palabras": ["fps a ms", "frame time", "milisegundos por fotograma", "60 fps ms", "144 hz ms", "ms a fps"],
        "intro": "Elige el sentido de la conversión. Para comparar, pon también una segunda tasa (por ejemplo, la de tu monitor).",
        "campos": [
            {"id": "modo", "etiqueta": "Convertir", "tipo": "opciones", "valor": "fps",
             "opciones": [("fps", "De FPS a milisegundos"), ("ms", "De milisegundos a FPS")]},
            {"id": "x", "etiqueta": "Fotogramas por segundo", "valor": 60, "paso": "any", "min": 0,
             "segun": {"modo": {"fps": "Fotogramas por segundo (FPS o Hz)", "ms": "Milisegundos por fotograma"}}},
            {"id": "y", "etiqueta": "FPS para comparar", "valor": 144, "paso": "any", "min": 0, "unidad": "FPS",
             "ayuda": "Opcional. Pon 0 para no comparar."},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "El valor tiene que ser mayor que 0.";
var fps = v.modo === "fps" ? v.x : 1000 / v.x, ms = 1000 / fps;
var r = [["Milisegundos por fotograma", ms, "num"], ["Fotogramas por segundo", fps, "num"], ["Fotogramas en un minuto", fps * 60, "int"]];
if (v.y > 0) r.push(["Milisegundos a " + v.y.toLocaleString("es-ES") + " FPS", 1000 / v.y, "num"],
                    ["Diferencia por fotograma (ms)", Math.abs(ms - 1000 / v.y), "num"]);
return r;
""",
        "explicacion": """
<h2>Fórmula</h2>
<p>Los milisegundos por fotograma (<em>frame time</em>) y los FPS son inversos:</p>
<code class="formula">ms = 1000 / FPS &nbsp;&nbsp; FPS = 1000 / ms</code>
<h2>Ejemplos</h2>
<ul>
<li>30 FPS: 33,33 ms por fotograma.</li>
<li>60 FPS: <strong>16,67 ms</strong>.</li>
<li>120 FPS: 8,33 ms. 144 FPS: 6,94 ms. 240 FPS: 4,17 ms.</li>
</ul>
<p>Pasar de 30 a 60 FPS ahorra 16,7 ms por fotograma; de 144 a 240 FPS solo 2,8 ms. Por eso cada salto a tasas altas se nota menos.</p>
""",
        "faq": [
            ("¿Por qué se mira el frame time y no solo los FPS?", "Porque los FPS son una media de un segundo y esconden tirones. Un juego a 60 FPS de media con fotogramas sueltos de 50 ms se nota a saltos aunque el contador marque 60."),
            ("¿Hz y FPS son lo mismo?", "Los Hz son las veces por segundo que el monitor refresca la imagen; los FPS, las imágenes que genera el ordenador. Se convierten a milisegundos igual."),
            ("¿Cuántos ms son 144 Hz?", "1000 / 144 = 6,94 ms entre un refresco y el siguiente."),
        ],
        "relacionadas": ["ppi-pantalla", "regla-de-tres", "consumo-ordenador"],
    },
    {
        "slug": "precio-por-token-ia",
        "titulo": "Calculadora de coste de una API de IA por tokens",
        "titulo_seo": "Coste de una API de inteligencia artificial según los tokens",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto cuesta usar una API de IA (modelos de lenguaje) por petición, al día y al mes según los tokens de entrada y de salida y su precio por millón.",
        "palabras": ["precio por token", "coste api ia", "tokens precio", "coste chatgpt api", "coste llm", "precio por millon de tokens"],
        "intro": "Pon los tokens medios de cada petición (lo que envías y lo que responde el modelo), cuántas peticiones haces y los precios por millón de tokens de tu proveedor.",
        "campos": [
            {"id": "tin", "etiqueta": "Tokens de entrada por petición", "valor": 1000, "paso": 1, "min": 0,
             "ayuda": "El texto que envías, incluidas las instrucciones del sistema y el historial."},
            {"id": "tout", "etiqueta": "Tokens de salida por petición", "valor": 500, "paso": 1, "min": 0},
            {"id": "n", "etiqueta": "Peticiones al día", "valor": 1000, "paso": 1, "min": 0},
            {"id": "pin", "etiqueta": "Precio de entrada por millón de tokens", "valor": 3, "paso": "any", "min": 0},
            {"id": "pout", "etiqueta": "Precio de salida por millón de tokens", "valor": 15, "paso": "any", "min": 0},
            {"id": "mon", "etiqueta": "Moneda de los precios", "tipo": "opciones", "valor": "usd",
             "opciones": [("usd", "Dólares ($)"), ("eur", "Euros (€)")]},
        ],
        "calculo": r"""
if (v.tin < 0 || v.tout < 0 || v.n < 0) return "Los tokens y las peticiones no pueden ser negativos.";
var sim = v.mon === "eur" ? " €" : " $";
var f = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: x < 1 ? 5 : 2 }) + sim; };
var porPet = (v.tin * v.pin + v.tout * v.pout) / 1e6, dia = porPet * v.n;
return [["Coste al mes (30 días)", f(dia * 30), "texto"], ["Coste por petición", f(porPet), "texto"],
        ["Coste al día", f(dia), "texto"], ["Coste al año", f(dia * 365), "texto"],
        ["Coste por cada 1000 peticiones", f(porPet * 1000), "texto"],
        ["Tokens al mes", (v.tin + v.tout) * v.n * 30, "int"],
        ["Parte del coste que es salida", porPet > 0 ? v.tout * v.pout / 1e6 / porPet * 100 : 0, "pct"]];
""",
        "explicacion": """
<h2>Cómo cobran las API de IA</h2>
<p>Los modelos de lenguaje cobran por <strong>tokens</strong>, trozos de palabra. Los tokens de entrada (lo que envías) y los de salida (lo que genera el modelo) tienen precios distintos, y se suelen dar por millón:</p>
<code class="formula">coste por petición = (tokens de entrada · precio de entrada + tokens de salida · precio de salida) / 1 000 000</code>
<h2>Ejemplo</h2>
<p>1000 tokens de entrada a 3 $/millón y 500 de salida a 15 $/millón: 0,003 + 0,0075 = <strong>0,0105 $</strong> por petición. Con 1000 peticiones al día son 10,50 $ al día y 315 $ al mes.</p>
<h2>Cuántos tokens tiene un texto</h2>
<p>Depende del modelo y del idioma. Como orientación, en inglés un token son unas tres cuartas partes de una palabra; en español suele hacer falta algún token más por palabra. Los proveedores tienen contadores de tokens para medirlo con exactitud.</p>
""",
        "faq": [
            ("¿Por qué la salida es más cara?", "Porque generar texto exige más cálculo que leerlo: el modelo produce los tokens de salida uno a uno."),
            ("¿Cómo puedo bajar el coste?", "Acortando las instrucciones y el historial que envías, limitando la longitud de las respuestas, usando un modelo más pequeño para tareas sencillas y aprovechando la caché de prompts o el procesamiento por lotes si tu proveedor los ofrece."),
            ("¿El historial de una conversación cuenta?", "Sí: en cada mensaje se vuelve a enviar todo el historial como entrada, así que las conversaciones largas cuestan cada vez más."),
        ],
        "relacionadas": ["cpm-cpc-ctr", "coste-nube-almacenamiento", "porcentaje"],
    },
    {
        "slug": "latencia-distancia",
        "titulo": "Calculadora de latencia mínima por distancia (fibra óptica)",
        "titulo_seo": "Latencia mínima según la distancia: fibra óptica y radio",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la latencia mínima (ping) que impone la distancia entre dos puntos por fibra óptica o por radio, de ida y de ida y vuelta.",
        "palabras": ["latencia distancia", "ping minimo", "latencia fibra optica", "velocidad de la luz fibra", "rtt", "ms por km"],
        "intro": "Pon la distancia entre los dos puntos. Ningún ping puede ser menor que este límite físico; el real suele ser bastante mayor.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia", "valor": 5770, "paso": "any", "min": 0, "unidad": "km",
             "ayuda": "Madrid – Nueva York son unos 5770 km en línea recta."},
            {"id": "medio", "etiqueta": "Medio", "tipo": "opciones", "valor": "fibra",
             "opciones": [("fibra", "Fibra óptica (2/3 de la velocidad de la luz)"), ("aire", "Radio o láser por el aire (velocidad de la luz)")]},
            {"id": "extra", "etiqueta": "Recorrido extra del cable", "valor": 0, "paso": "any", "min": 0, "unidad": "%",
             "ayuda": "Los cables no van en línea recta: suele sumar un 20-50 %."},
        ],
        "calculo": r"""
if (v.d < 0 || v.extra < 0) return "La distancia no puede ser negativa.";
var c = 299792.458, vel = v.medio === "fibra" ? c / 1.468 : c;
var km = v.d * (1 + v.extra / 100), ida = km / vel * 1000;
return [["Ping mínimo: ida y vuelta (ms)", ida * 2, "num"], ["Latencia solo de ida (ms)", ida, "num"],
        ["Velocidad de la señal (km/s)", vel, "int"], ["Recorrido de la señal (km)", km, "int"],
        ["Kilómetros por cada ms de ping", vel / 2000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La luz en el vacío recorre 299 792 km por segundo. Dentro de una fibra óptica va más lenta, porque el vidrio tiene un índice de refracción de alrededor de 1,47:</p>
<code class="formula">velocidad en fibra = c / 1,468 ≈ 204 000 km/s &nbsp;&nbsp; latencia (ms) = distancia / velocidad · 1000</code>
<p>El ping mide la ida y la vuelta, así que es el doble. En fibra, cada 1000 km de distancia añaden como mínimo unos 9,8 ms de ping.</p>
<h2>Ejemplo</h2>
<p>Madrid – Nueva York (5770 km) por fibra: 5770 / 204 218 = 28,3 ms de ida, <strong>56,5 ms</strong> de ida y vuelta como mínimo. En la práctica, con el trazado de los cables y los equipos de red, ronda los 80-90 ms.</p>
""",
        "faq": [
            ("¿Por qué mi ping real es mayor?", "Porque el cable no va en línea recta y cada router, conmutador y servidor por el camino añade algo de retraso, además de las colas si la red está cargada."),
            ("¿Cuánta latencia tiene internet por satélite?", "Con satélites geoestacionarios, a 35 786 km de altura, la señal sube y baja dos veces: el ping mínimo ronda los 480 ms. Las constelaciones en órbita baja, a unos 550 km, bajan a 25-50 ms."),
            ("¿Más megas reducen el ping?", "No. La velocidad de la conexión es cuántos datos pasan por segundo; la latencia depende sobre todo de la distancia y del número de saltos."),
        ],
        "relacionadas": ["velocidad-internet-necesaria", "megabits-a-megabytes", "uptime-disponibilidad"],
    },
    {
        "slug": "ancho-banda-necesario",
        "titulo": "Calculadora de ancho de banda de subida (cámaras, directos y videollamadas)",
        "titulo_seo": "Ancho de banda de subida necesario para cámaras IP, streaming y videollamadas",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos megas de subida necesitas para cámaras de vigilancia, emitir en directo y hacer videollamadas a la vez, y los datos que gastan al mes.",
        "palabras": ["ancho de banda necesario", "megas de subida", "ancho de banda camaras ip", "velocidad subida streaming", "subida para videollamadas", "mbps camaras vigilancia", "ancho de banda twitch"],
        "intro": "La subida es el cuello de botella cuando envías vídeo desde casa o la oficina. Cuenta lo que se envía a la vez en el peor momento.",
        "campos": [
            {"id": "cam", "etiqueta": "Cámaras IP que se ven desde fuera a la vez", "valor": 2, "paso": 1, "min": 0},
            {"id": "camres", "etiqueta": "Calidad de las cámaras", "tipo": "opciones", "valor": "1080h264",
             "opciones": [("720", "720p (1,5 Mbps)"), ("1080h264", "1080p en H.264 (4 Mbps)"), ("1080h265", "1080p en H.265 (2 Mbps)"), ("4k", "4K en H.265 (8 Mbps)")]},
            {"id": "dir", "etiqueta": "Emisiones en directo a la vez", "valor": 1, "paso": 1, "min": 0,
             "ayuda": "Twitch, YouTube, misas o eventos en streaming."},
            {"id": "dirres", "etiqueta": "Calidad del directo", "tipo": "opciones", "valor": "1080",
             "opciones": [("720", "720p a 30 fps (4 Mbps)"), ("1080", "1080p a 30 fps (6 Mbps)"), ("108060", "1080p a 60 fps (9 Mbps)"), ("4k", "4K (25 Mbps)")]},
            {"id": "vid", "etiqueta": "Videollamadas con vídeo a la vez", "valor": 2, "paso": 1, "min": 0,
             "ayuda": "Unos 3 Mbps de subida cada una en HD."},
            {"id": "margen", "etiqueta": "Margen de seguridad", "valor": 30, "paso": 5, "min": 0, "unidad": "%",
             "ayuda": "La subida real varía; se recomienda dejar un 25-50 % libre."},
        ],
        "calculo": r"""
if (v.cam < 0 || v.dir < 0 || v.vid < 0 || v.margen < 0) return "Los valores no pueden ser negativos.";
var bc = {"720": 1.5, "1080h264": 4, "1080h265": 2, "4k": 8}[v.camres];
var bd = {"720": 4, "1080": 6, "108060": 9, "4k": 25}[v.dirres];
var c = v.cam * bc, d = v.dir * bd, l = v.vid * 3, tot = c + d + l;
var gbCam = c / 8 * 3600 * 24 * 30 / 1000;
return [["Subida recomendada (Mbps)", tot * (1 + v.margen / 100), "num"],
        ["Subida que se usa sin margen (Mbps)", tot, "num"],
        ["De las cámaras (Mbps)", c, "num"], ["De los directos (Mbps)", d, "num"], ["De las videollamadas (Mbps)", l, "num"],
        ["Datos al mes si las cámaras emiten sin parar (GB)", gbCam, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suma la tasa de bits de cada cosa que envía vídeo a la vez y se añade un margen:</p>
<code class="formula">subida = cámaras · tasa de cámara + directos · tasa de directo + videollamadas · 3 Mbps &nbsp;&nbsp; recomendada = subida · (1 + margen)</code>
<p>Las tasas son valores típicos: una cámara 1080p en H.264 envía unos 4 Mbps y en H.265, que comprime el doble, unos 2 Mbps. Un directo en 1080p a 30 fotogramas por segundo suele ir a unos 6 Mbps, y una videollamada en HD gasta unos 3 Mbps de subida.</p>
<h2>Ejemplo</h2>
<p>Dos cámaras 1080p en H.264 (8 Mbps), un directo en 1080p (6 Mbps) y dos videollamadas (6 Mbps) suman 20 Mbps. Con un 30 % de margen necesitas <strong>26 Mbps de subida</strong>.</p>
<h2>Cómo leer el resultado</h2>
<p>Compara la cifra con la velocidad de <strong>subida</strong> de tu conexión, no con la de bajada: en fibra suelen ser iguales, pero en ADSL, cable, 4G o satélite la subida es mucho menor. Las cámaras que solo graban en un grabador local no gastan subida hasta que las miras desde fuera.</p>
""",
        "faq": [
            ("¿Qué subida necesito para hacer directos en Twitch o YouTube?", "Para 1080p a 30 fps bastan unos 6 Mbps de tasa de vídeo, así que conviene tener al menos 8-10 Mbps de subida estables. Para 1080p a 60 fps o 4K hace falta bastante más."),
            ("¿Cuánta subida gasta una cámara de vigilancia?", "Depende de la resolución, el códec y el movimiento: entre 1 y 2 Mbps en 720p, de 2 a 4 Mbps en 1080p y de 6 a 10 Mbps en 4K. Muchas cámaras permiten bajar la tasa de bits en la configuración."),
            ("¿Por qué se recomienda un margen?", "Porque la velocidad de subida real cambia a lo largo del día y otros dispositivos también suben datos (copias en la nube, fotos del móvil). Sin margen, el vídeo se corta o baja de calidad."),
        ],
        "relacionadas": ["velocidad-internet-necesaria", "megabits-a-megabytes", "tamano-archivo-video", "latencia-distancia"],
    },
    {
        "slug": "vida-util-ssd",
        "titulo": "Calculadora de vida útil de un SSD (TBW y DWPD)",
        "titulo_seo": "Vida útil de un SSD: cuántos años dura según los TBW",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos años durará un SSD según su resistencia en TBW y los gigas que escribes al día, y su equivalencia en DWPD.",
        "palabras": ["vida util ssd", "tbw ssd", "cuanto dura un ssd", "dwpd", "terabytes escritos", "desgaste ssd", "resistencia ssd"],
        "intro": "Los fabricantes indican la resistencia de un SSD en TBW: los terabytes que se pueden escribir antes de que se gaste. Lo encontrarás en la ficha técnica o en la garantía.",
        "campos": [
            {"id": "tbw", "etiqueta": "Resistencia del SSD (TBW)", "valor": 600, "paso": "any", "min": 0, "unidad": "TB"},
            {"id": "cap", "etiqueta": "Capacidad del SSD", "valor": 1000, "paso": "any", "min": 0, "unidad": "GB"},
            {"id": "gb", "etiqueta": "Datos que escribes al día", "valor": 30, "paso": "any", "min": 0, "unidad": "GB",
             "ayuda": "Un uso normal de oficina escribe 10-30 GB al día; editar vídeo o descargar mucho, 100 GB o más."},
            {"id": "gar", "etiqueta": "Años de garantía", "valor": 5, "paso": 1, "min": 1, "unidad": "años"},
        ],
        "calculo": r"""
if (!(v.tbw > 0) || !(v.cap > 0) || !(v.gar > 0)) return "Pon los TBW, la capacidad y los años de garantía.";
if (!(v.gb > 0)) return "Pon cuántos gigas escribes al día.";
var anios = v.tbw * 1000 / v.gb / 365;
var dwpd = v.tbw * 1000 / (v.cap * 365 * v.gar);
return [["Vida estimada por escritura (años)", anios, "anios"],
        ["Resistencia en DWPD (escrituras completas al día)", dwpd, "num"],
        ["Parte de los TBW que gastas al año", v.gb * 365 / (v.tbw * 1000) * 100, "pct"],
        ["Gigas al día que agotarían los TBW en la garantía", v.tbw * 1000 / (365 * v.gar), "int"],
        ["Terabytes escritos al año", v.gb * 365 / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los TBW (terabytes escritos) son la cantidad total de datos que el fabricante garantiza que se pueden escribir en el SSD. Dividiendo por lo que escribes al día se obtiene la vida que da la memoria:</p>
<code class="formula">años = TBW · 1000 / (GB al día · 365) &nbsp;&nbsp; DWPD = TBW · 1000 / (capacidad en GB · 365 · años de garantía)</code>
<p>El DWPD indica cuántas veces se puede llenar el disco entero cada día durante la garantía. Los SSD de consumo suelen tener entre 0,3 y 1 DWPD; los de servidor, de 1 a 10.</p>
<h2>Ejemplo</h2>
<p>Un SSD de 1 TB con 600 TBW, escribiendo 30 GB al día: 600 000 / (30 · 365) = <strong>54,8 años</strong>. Su DWPD es 600 000 / (1000 · 365 · 5) = 0,33.</p>
<h2>Cómo leer el resultado</h2>
<p>Con un uso normal, casi nunca se agotan los TBW antes de que el SSD se quede pequeño o anticuado. La cifra no tiene en cuenta otros fallos (controladora, electrónica), así que haz siempre copias de seguridad. El dato real de lo que llevas escrito lo da el propio disco en sus datos SMART.</p>
""",
        "faq": [
            ("¿Qué pasa cuando un SSD llega a sus TBW?", "No se rompe de golpe: los TBW son el límite que cubre la garantía. Muchos discos siguen funcionando bastante más, pero a partir de ahí aumentan los errores y el riesgo de fallo."),
            ("¿Cómo sé cuántos datos he escrito ya?", "Con programas que leen los datos SMART del disco, como CrystalDiskInfo en Windows o smartctl en Linux y macOS. Aparece como «Total Host Writes» o «Data Units Written»."),
            ("¿Un SSD más grande dura más?", "Normalmente sí: los TBW suelen crecer con la capacidad, porque hay más celdas para repartir las escrituras."),
        ],
        "relacionadas": ["raid-capacidad", "copia-seguridad-tiempo", "coste-nube-almacenamiento"],
    },
    {
        "slug": "autonomia-sai",
        "titulo": "Calculadora de autonomía de un SAI (UPS)",
        "titulo_seo": "Autonomía de un SAI: cuántos minutos aguanta según la batería y el consumo",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos minutos aguanta un SAI o UPS según sus baterías y lo que consumen los equipos conectados, y si su potencia es suficiente.",
        "palabras": ["autonomia sai", "cuanto dura un sai", "ups autonomia", "calcular sai", "minutos sai", "sai va watts", "bateria sai"],
        "intro": "Mira en la ficha del SAI la tensión y los amperios hora de su batería (muchos llevan una de 12 V y 7 o 9 Ah) y su potencia en VA.",
        "campos": [
            {"id": "w", "etiqueta": "Consumo de los equipos conectados", "valor": 100, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Un PC de oficina con monitor gasta 60-150 W; un router, 10-15 W."},
            {"id": "volt", "etiqueta": "Tensión de cada batería", "valor": 12, "paso": "any", "min": 0, "unidad": "V"},
            {"id": "ah", "etiqueta": "Capacidad de cada batería", "valor": 9, "paso": "any", "min": 0, "unidad": "Ah"},
            {"id": "n", "etiqueta": "Número de baterías", "valor": 1, "paso": 1, "min": 1},
            {"id": "va", "etiqueta": "Potencia del SAI", "valor": 600, "paso": "any", "min": 0, "unidad": "VA"},
            {"id": "tipo", "etiqueta": "Tipo de batería", "tipo": "opciones", "valor": "plomo",
             "opciones": [("plomo", "Plomo-ácido (la habitual)"), ("litio", "Litio (LiFePO4)")]},
        ],
        "calculo": r"""
if (!(v.w > 0)) return "Pon el consumo de los equipos en vatios.";
if (!(v.volt > 0) || !(v.ah > 0) || !(v.n >= 1) || !(v.va > 0)) return "Pon los datos de la batería y la potencia del SAI.";
var wh = v.volt * v.ah * v.n, apr = v.tipo === "litio" ? 0.9 : 0.6, ef = 0.85;
var util = wh * apr * ef, min = util / v.w * 60, maxW = v.va * 0.6;
var r = [["Autonomía aproximada (minutos)", min, "int"], ["Energía de las baterías (Wh)", wh, "int"],
         ["Energía aprovechable (Wh)", util, "int"], ["Potencia máxima del SAI (W, aprox.)", maxW, "int"],
         ["Carga sobre el SAI", v.w / maxW * 100, "pct"]];
if (v.w > maxW) r.unshift(["Aviso", "El consumo supera la potencia del SAI: se apagará o no arrancará. Necesitas uno más potente.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La energía de las baterías es la tensión por los amperios hora. No se aprovecha entera: el inversor pierde alrededor de un 15 % y las baterías de plomo, cuando se descargan deprisa, entregan bastante menos de su capacidad nominal (aquí se toma un 60 %; las de litio, un 90 %):</p>
<code class="formula">minutos = V · Ah · baterías · aprovechamiento · 0,85 / consumo en W · 60</code>
<p>La potencia en vatios que soporta un SAI suele ser alrededor del 60 % de sus VA; la cifra exacta viene en la ficha.</p>
<h2>Ejemplo</h2>
<p>Un SAI de 600 VA con una batería de 12 V y 9 Ah tiene 108 Wh. Aprovechables: 108 · 0,6 · 0,85 = 55 Wh. Con 100 W conectados aguanta unos <strong>33 minutos</strong>.</p>
<h2>Cómo leer el resultado</h2>
<p>Es una estimación: la autonomía real baja con baterías viejas (duran de 3 a 5 años) y con el frío, y sube un poco si el consumo es muy bajo. Para una cifra fiable, consulta la tabla de autonomías del fabricante. Un SAI doméstico sirve sobre todo para guardar el trabajo y apagar con calma.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre VA y W?", "Los VA son la potencia aparente y los W la que realmente consumen los equipos. Un SAI de 600 VA suele dar unos 360 W. Elige siempre por vatios, con margen."),
            ("¿Cuánto aguanta un SAI con un router?", "Un router y una ONT gastan unos 15-20 W en total, así que un SAI pequeño de 12 V y 7 Ah puede mantenerlos más de una hora."),
            ("¿Cada cuánto hay que cambiar la batería?", "Las de plomo-ácido duran de 3 a 5 años según la temperatura y el uso. Si la autonomía baja mucho o el SAI avisa, toca cambiarla."),
        ],
        "relacionadas": ["consumo-ordenador", "fuente-alimentacion-pc", "autonomia-bateria-mah", "wh-a-mah"],
    },
    {
        "slug": "almacenamiento-grabador-camaras",
        "titulo": "Calculadora de disco duro para cámaras de vigilancia",
        "titulo_seo": "Cuántos TB necesito para grabar cámaras de vigilancia X días",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos terabytes de disco necesita un grabador (NVR o DVR) según las cámaras, la resolución, el códec, las horas de grabación y los días.",
        "palabras": ["disco duro camaras vigilancia", "cuantos tb necesito nvr", "almacenamiento camaras seguridad", "calculadora dvr", "dias de grabacion", "bitrate camara ip"],
        "intro": "Pon cuántas cámaras tienes, su resolución y cuántos días quieres guardar. Si conoces el bitrate de tus cámaras, elige «Otro» y ponlo.",
        "campos": [
            {"id": "n", "etiqueta": "Número de cámaras", "valor": 4, "paso": 1, "min": 1},
            {"id": "res", "etiqueta": "Resolución", "tipo": "opciones", "valor": "1080",
             "opciones": [("720", "720p (1 MP)"), ("1080", "1080p Full HD (2 MP)"), ("4mp", "2K (4 MP)"), ("5mp", "5 MP"),
                          ("4k", "4K (8 MP)"), ("otro", "Otro: pongo el bitrate")]},
            {"id": "codec", "etiqueta": "Compresión de vídeo", "tipo": "opciones", "valor": "h265",
             "opciones": [("h264", "H.264"), ("h265", "H.265 / H.265+")], "segun": {"res": {"otro": None}}},
            {"id": "br", "etiqueta": "Bitrate de cada cámara", "valor": 2048, "paso": "any", "min": 0, "unidad": "kbps",
             "ayuda": "Lo indica la configuración de la cámara o del grabador (1 Mbps = 1024 kbps).",
             "segun": {"res": {"720": None, "1080": None, "4mp": None, "5mp": None, "4k": None}}},
            {"id": "h", "etiqueta": "Horas de grabación al día", "valor": 24, "paso": "any", "min": 0, "max": 24, "unidad": "h",
             "ayuda": "24 si graba siempre. Si solo graba al detectar movimiento, pon las horas aproximadas con movimiento."},
            {"id": "dias", "etiqueta": "Días que quieres guardar", "valor": 30, "paso": 1, "min": 1, "unidad": "días"},
        ],
        "calculo": r"""
var T = { "720": [2048, 1024], "1080": [4096, 2048], "4mp": [6144, 3072], "5mp": [8192, 4096], "4k": [12288, 6144] };
var kbps = v.res === "otro" ? v.br : T[v.res][v.codec === "h264" ? 0 : 1];
if (!(v.n >= 1)) return "Pon al menos una cámara.";
if (!(kbps > 0)) return "El bitrate tiene que ser mayor que 0.";
if (!(v.h > 0 && v.h <= 24)) return "Las horas de grabación al día tienen que estar entre 0 y 24.";
if (!(v.dias >= 1)) return "Pon al menos un día de grabación.";
var bytesDia = kbps * 1024 / 8 * 3600 * v.h * v.n;
var total = bytesDia * v.dias;
var TB = total / 1e12, GBdia = bytesDia / 1e9;
var tam = [1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24], rec = null;
for (var i = 0; i < tam.length; i++) if (tam[i] >= TB * 1.1) { rec = tam[i]; break; }
return [["Espacio necesario (TB)", TB, "num"], ["Espacio necesario (GB)", total / 1e9, "int"],
        ["Por día, todas las cámaras (GB)", GBdia, "num"], ["Por día y cámara (GB)", GBdia / v.n, "num"],
        ["Bitrate por cámara (Mbps)", kbps / 1024, "num"],
        ["Disco recomendado (con un 10 % de margen)", rec ? rec + " TB" : "Más de 24 TB: hacen falta varios discos", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula el espacio de grabación</h2>
<p>Cada cámara envía un flujo de vídeo con un bitrate (bits por segundo). El espacio que ocupa es ese bitrate por el tiempo grabado:</p>
<code class="formula">Espacio (bytes) = bitrate (bits/s) / 8 · 3600 · horas al día · días · cámaras</code>
<h2>Bitrates orientativos</h2>
<p>Si no conoces el bitrate, la calculadora usa valores típicos de cámaras de vigilancia a unos 15–25 fotogramas por segundo: 720p, 2 Mbps en H.264; 1080p, 4 Mbps; 4 MP, 6 Mbps; 5 MP, 8 Mbps y 4K, 12 Mbps. Con H.265 se toma la mitad, porque comprime aproximadamente el doble. Cada fabricante y cada escena son distintos: una calle con mucho tráfico ocupa más que un pasillo vacío.</p>
<h2>Ejemplo</h2>
<p>4 cámaras 1080p en H.265 (2 Mbps = 2048 kbps) grabando las 24 horas generan 2048 · 1024 / 8 · 86 400 · 4 ≈ <strong>90,6 GB al día</strong>. Para guardar 30 días hacen falta unos <strong>2,7 TB</strong>, así que conviene un disco de 3 o 4 TB.</p>
""",
        "faq": [
            ("¿Por qué mi disco de 4 TB muestra menos espacio?", "Los fabricantes cuentan 1 TB como 10¹² bytes, mientras que muchos sistemas lo muestran en TiB (2⁴⁰ bytes). Un disco de 4 TB aparece como unos 3,6 TB."),
            ("¿Cuánto ahorra grabar solo con movimiento?", "Depende de la escena. En una entrada con poco paso, la grabación por movimiento puede reducir el espacio a una décima parte o menos. Pon en horas al día el tiempo aproximado con movimiento."),
            ("¿Qué pasa cuando se llena el disco?", "Casi todos los grabadores sobrescriben lo más antiguo. Por eso el disco marca cuántos días hacia atrás puedes ver."),
        ],
        "relacionadas": ["tamano-archivo-video", "raid-capacidad", "megabits-a-megabytes", "coste-nube-almacenamiento"],
    },
    {
        "slug": "hash-sha256",
        "titulo": "Generador de hash SHA-256, SHA-1 y MD5 online",
        "titulo_seo": "Calcular el hash SHA-256, SHA-1 o MD5 de un texto",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula el hash SHA-256, SHA-1 o MD5 de un texto al instante en tu navegador, con tildes y eñes (UTF-8). También compara con un hash esperado.",
        "palabras": ["sha256 online", "generador hash", "md5 online", "sha1 online", "calcular hash", "hash de un texto", "sha-256"],
        "intro": "Escribe o pega el texto y elige el algoritmo. El cálculo se hace en tu navegador: el texto no se envía a ningún sitio.",
        "campos": [
            {"id": "x", "etiqueta": "Texto", "tipo": "texto", "valor": "Hola, mundo", "ejemplo": "Pega aquí el texto"},
            {"id": "alg", "etiqueta": "Algoritmo", "tipo": "opciones", "valor": "sha256",
             "opciones": [("sha256", "SHA-256"), ("sha1", "SHA-1"), ("md5", "MD5")]},
            {"id": "may", "etiqueta": "Letras del resultado", "tipo": "opciones", "valor": "min",
             "opciones": [("min", "Minúsculas"), ("may", "Mayúsculas")]},
            {"id": "esp", "etiqueta": "Hash esperado para comparar (opcional)", "tipo": "texto", "valor": "", "ejemplo": "Déjalo vacío si no quieres comparar"},
        ],
        "calculo": r"""
var HASHJS = function (s, alg) {
var b = Array.from(new TextEncoder().encode(s)), n = b.length, i, j;
var hex = function (w, le) { var o = ""; for (var k = 0; k < 4; k++) { var x = le ? (w >>> (8 * k)) & 255 : (w >>> (24 - 8 * k)) & 255; o += (x < 16 ? "0" : "") + x.toString(16); } return o; };
var rotl = function (x, c) { return (x << c) | (x >>> (32 - c)); };
var pad = function (le) {
  var m = b.slice(); m.push(128); while (m.length % 64 !== 56) m.push(0);
  var bits = n * 8, hi = Math.floor(bits / 4294967296), lo = bits >>> 0, L = [];
  for (j = 0; j < 4; j++) L.push((lo >>> (8 * j)) & 255); for (j = 0; j < 4; j++) L.push((hi >>> (8 * j)) & 255);
  if (!le) L.reverse();
  m = m.concat(L); var w = [];
  for (j = 0; j < m.length; j += 4) w.push(le ? (m[j] | m[j + 1] << 8 | m[j + 2] << 16 | m[j + 3] << 24) : (m[j] << 24 | m[j + 1] << 16 | m[j + 2] << 8 | m[j + 3]));
  return w;
};
var out = "";
if (alg === "md5") {
  var w = pad(true), K = [], R = [7, 12, 17, 22, 5, 9, 14, 20, 4, 11, 16, 23, 6, 10, 15, 21];
  for (i = 0; i < 64; i++) K[i] = Math.floor(Math.abs(Math.sin(i + 1)) * 4294967296) | 0;
  var a0 = 0x67452301, b0 = 0xefcdab89 | 0, c0 = 0x98badcfe | 0, d0 = 0x10325476;
  for (j = 0; j < w.length; j += 16) {
    var A = a0, B = b0, C = c0, D = d0;
    for (i = 0; i < 64; i++) {
      var F, g;
      if (i < 16) { F = (B & C) | (~B & D); g = i; } else if (i < 32) { F = (D & B) | (~D & C); g = (5 * i + 1) % 16; }
      else if (i < 48) { F = B ^ C ^ D; g = (3 * i + 5) % 16; } else { F = C ^ (B | ~D); g = (7 * i) % 16; }
      var T = D; D = C; C = B; B = (B + rotl((A + F + K[i] + w[j + g]) | 0, R[(i >> 4) * 4 + i % 4])) | 0; A = T;
    }
    a0 = (a0 + A) | 0; b0 = (b0 + B) | 0; c0 = (c0 + C) | 0; d0 = (d0 + D) | 0;
  }
  return hex(a0, 1) + hex(b0, 1) + hex(c0, 1) + hex(d0, 1);
}
var w = pad(false);
if (alg === "sha1") {
  var h = [0x67452301, 0xefcdab89 | 0, 0x98badcfe | 0, 0x10325476, 0xc3d2e1f0 | 0];
  for (j = 0; j < w.length; j += 16) {
    var W = w.slice(j, j + 16);
    for (i = 16; i < 80; i++) W[i] = rotl(W[i - 3] ^ W[i - 8] ^ W[i - 14] ^ W[i - 16], 1);
    var a = h[0], bb = h[1], c = h[2], d = h[3], e = h[4];
    for (i = 0; i < 80; i++) {
      var f, k;
      if (i < 20) { f = (bb & c) | (~bb & d); k = 0x5a827999; } else if (i < 40) { f = bb ^ c ^ d; k = 0x6ed9eba1; }
      else if (i < 60) { f = (bb & c) | (bb & d) | (c & d); k = 0x8f1bbcdc | 0; } else { f = bb ^ c ^ d; k = 0xca62c1d6 | 0; }
      var t = (rotl(a, 5) + f + e + k + W[i]) | 0; e = d; d = c; c = rotl(bb, 30); bb = a; a = t;
    }
    h[0] = (h[0] + a) | 0; h[1] = (h[1] + bb) | 0; h[2] = (h[2] + c) | 0; h[3] = (h[3] + d) | 0; h[4] = (h[4] + e) | 0;
  }
  return h.map(function (x) { return hex(x); }).join("");
}
var P = [], H = [], KK = [], cand = 2;
while (P.length < 64) { var pr = true; for (i = 0; i < P.length && P[i] * P[i] <= cand; i++) if (cand % P[i] === 0) { pr = false; break; } if (pr) P.push(cand); cand++; }
var fr = function (x) { return ((x - Math.floor(x)) * 4294967296) | 0; };
for (i = 0; i < 64; i++) { KK[i] = fr(Math.cbrt(P[i])); if (i < 8) H[i] = fr(Math.sqrt(P[i])); }
var rotr = function (x, c) { return (x >>> c) | (x << (32 - c)); };
for (j = 0; j < w.length; j += 16) {
  var W = w.slice(j, j + 16);
  for (i = 16; i < 64; i++) {
    var s0 = rotr(W[i - 15], 7) ^ rotr(W[i - 15], 18) ^ (W[i - 15] >>> 3), s1 = rotr(W[i - 2], 17) ^ rotr(W[i - 2], 19) ^ (W[i - 2] >>> 10);
    W[i] = (W[i - 16] + s0 + W[i - 7] + s1) | 0;
  }
  var x = H.slice();
  for (i = 0; i < 64; i++) {
    var S1 = rotr(x[4], 6) ^ rotr(x[4], 11) ^ rotr(x[4], 25), ch = (x[4] & x[5]) ^ (~x[4] & x[6]);
    var t1 = (x[7] + S1 + ch + KK[i] + W[i]) | 0;
    var S0 = rotr(x[0], 2) ^ rotr(x[0], 13) ^ rotr(x[0], 22), mj = (x[0] & x[1]) ^ (x[0] & x[2]) ^ (x[1] & x[2]);
    var t2 = (S0 + mj) | 0;
    x = [(t1 + t2) | 0, x[0], x[1], x[2], (x[3] + t1) | 0, x[4], x[5], x[6]];
  }
  for (i = 0; i < 8; i++) H[i] = (H[i] + x[i]) | 0;
}
return H.map(function (y) { return hex(y); }).join("");
};
var s = String(v.x), h = HASHJS(s, v.alg);
if (v.may === "may") h = h.toUpperCase();
var res = [["Hash " + { sha256: "SHA-256", sha1: "SHA-1", md5: "MD5" }[v.alg], h, "texto"],
           ["Longitud del hash", h.length + " caracteres hexadecimales (" + h.length * 4 + " bits)", "texto"],
           ["Bytes del texto (UTF-8)", new TextEncoder().encode(s).length, "int"]];
var e = String(v.esp || "").trim().toLowerCase();
if (e) res.push(["Comparación", e === h.toLowerCase() ? "Coincide con el hash esperado" : "No coincide con el hash esperado", "texto"]);
if (v.alg !== "sha256") res.push(["Aviso", "MD5 y SHA-1 ya no se consideran seguros: sirven para comprobar archivos o datos, no para contraseñas ni firmas.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Qué es un hash</h2>
<p>Una función hash convierte cualquier texto en una huella de longitud fija. El mismo texto da siempre el mismo hash, y el mínimo cambio (una letra, un espacio, una mayúscula) da un hash completamente distinto. No se puede volver atrás: a partir del hash no se recupera el texto.</p>
<h2>Algoritmos</h2>
<ul>
<li><strong>SHA-256</strong>: 256 bits (64 caracteres hexadecimales). Es el estándar actual para comprobar descargas, firmas digitales y cadenas de bloques.</li>
<li><strong>SHA-1</strong>: 160 bits (40 caracteres). Se considera roto desde que en 2017 se publicó la primera colisión práctica.</li>
<li><strong>MD5</strong>: 128 bits (32 caracteres). Muy rápido y muy usado para sumas de control, pero inseguro frente a ataques.</li>
</ul>
<h2>Cómo se calcula aquí</h2>
<p>El texto se convierte en bytes con UTF-8, como hacen casi todos los programas, y se le aplica el algoritmo en tu propio navegador. Por ejemplo, el SHA-256 de un texto vacío es e3b0c442…b855, el valor de referencia del estándar.</p>
""",
        "faq": [
            ("¿Por qué me sale un hash distinto que en otro programa?", "Casi siempre por un salto de línea o un espacio al final, que también cuentan. Comprueba también que el otro programa use UTF-8."),
            ("¿Sirve para guardar contraseñas?", "No directamente. Las contraseñas se guardan con funciones lentas y con sal, como bcrypt, scrypt o Argon2. Un SHA-256 sin sal se puede atacar con diccionarios."),
            ("¿Puedo calcular el hash de un archivo?", "Esta calculadora trabaja con texto. Para un archivo puedes usar «certutil -hashfile archivo SHA256» en Windows o «sha256sum archivo» en Linux y Mac."),
        ],
        "relacionadas": ["codificar-base64", "fortaleza-contrasena", "generador-de-contrasenas", "binario-decimal-hexadecimal"],
    },
    {
        "slug": "alcance-wifi-paredes",
        "titulo": "Calculadora de señal wifi según la distancia y las paredes",
        "titulo_seo": "Pérdida de señal wifi por distancia y paredes: ¿llegará el wifi?",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Estima la señal wifi (dBm) que llega a una habitación según la distancia al router, la banda (2,4, 5 o 6 GHz) y las paredes y techos que atraviesa.",
        "palabras": ["alcance wifi", "señal wifi paredes", "perdida señal wifi", "dbm wifi", "2,4 ghz o 5 ghz", "wifi no llega habitacion", "atenuacion paredes wifi"],
        "intro": "Pon la distancia en línea recta desde el router y cuántas paredes y techos hay en medio. El resultado es una estimación: cada casa es distinta.",
        "campos": [
            {"id": "banda", "etiqueta": "Banda wifi", "tipo": "opciones", "valor": "24",
             "opciones": [("24", "2,4 GHz"), ("5", "5 GHz"), ("6", "6 GHz (wifi 6E y 7)")]},
            {"id": "pot", "etiqueta": "Potencia del router", "valor": 20, "paso": "any", "unidad": "dBm",
             "ayuda": "En la UE el máximo es 20 dBm (100 mW) en 2,4 GHz y 23 dBm en la parte baja de 5 GHz. Si no lo sabes, deja 20."},
            {"id": "d", "etiqueta": "Distancia al router", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "tab", "etiqueta": "Tabiques ligeros (pladur, madera)", "valor": 2, "paso": 1, "min": 0},
            {"id": "lad", "etiqueta": "Paredes de ladrillo", "valor": 1, "paso": 1, "min": 0},
            {"id": "hor", "etiqueta": "Muros de hormigón o carga", "valor": 0, "paso": 1, "min": 0},
            {"id": "forj", "etiqueta": "Techos o suelos entre plantas", "valor": 0, "paso": 1, "min": 0},
            {"id": "cris", "etiqueta": "Cristales o ventanas", "valor": 0, "paso": 1, "min": 0},
        ],
        "calculo": r"""
var f = { "24": 2437, "5": 5500, "6": 6100 }[v.banda];
var P = { "24": [3, 6, 12, 15, 2], "5": [4, 10, 18, 20, 3], "6": [5, 12, 20, 22, 4] }[v.banda];
if (!(v.d > 0)) return "La distancia tiene que ser mayor que 0.";
if ([v.tab, v.lad, v.hor, v.forj, v.cris].some(function (x) { return x < 0; })) return "El número de paredes no puede ser negativo.";
var d = Math.max(v.d, 1);
var fspl = 20 * Math.log10(d) + 20 * Math.log10(f) - 27.55;
var obst = v.tab * P[0] + v.lad * P[1] + v.hor * P[2] + v.forj * P[3] + v.cris * P[4];
var s = v.pot - fspl - obst;
var cal = s >= -50 ? "Excelente" : s >= -60 ? "Muy buena: vale para todo" : s >= -67 ? "Buena: suficiente para vídeo y videollamadas" :
          s >= -70 ? "Justa: navegar y correo, con cortes en vídeo" : s >= -80 ? "Débil: conexión inestable y lenta" : "Sin conexión útil";
var res = [["Señal estimada (dBm)", s, "num"], ["Calidad esperada", cal, "texto"],
           ["Pérdida por distancia (dB)", fspl, "num"], ["Pérdida por paredes y techos (dB)", obst, "num"]];
if (s < -67) {
  var margen = -67 - s;
  res.push(["Le faltan para una buena señal (dB)", margen, "num"]);
  if (v.banda !== "24") res.push(["Consejo", "Prueba la banda de 2,4 GHz, que atraviesa mejor las paredes, o pon un punto de acceso o un sistema mesh más cerca.", "texto"]);
  else res.push(["Consejo", "Acerca el router, súbelo a una zona alta y despejada o pon un punto de acceso, un sistema mesh o un PLC con wifi.", "texto"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se estima la señal</h2>
<p>La señal que llega es la potencia del router menos lo que se pierde por el camino:</p>
<code class="formula">Señal (dBm) = Potencia (dBm) − Pérdida por distancia − Pérdida por paredes</code>
<p>La pérdida por distancia es la de propagación en espacio libre: 20·log₁₀(d) + 20·log₁₀(f) − 27,55, con d en metros y f en MHz. Cada vez que se duplica la distancia se pierden unos 6 dB, y la banda de 5 GHz pierde unos 7 dB más que la de 2,4 GHz a la misma distancia.</p>
<h2>Pérdidas orientativas por obstáculo</h2>
<p>En 2,4 / 5 / 6 GHz: tabique ligero 3 / 4 / 5 dB, pared de ladrillo 6 / 10 / 12 dB, muro de hormigón 12 / 18 / 20 dB, forjado entre plantas 15 / 20 / 22 dB y cristal 2 / 3 / 4 dB. Son valores medios: un muro con malla metálica, un espejo o un armario lleno pueden restar mucho más.</p>
<h2>Cómo leer el resultado</h2>
<p>Por encima de −60 dBm la señal es muy buena; hasta −67 dBm basta para vídeo y videollamadas; de −70 a −80 dBm la conexión es lenta e inestable, y por debajo de −80 dBm casi no funciona.</p>
<h2>Ejemplo</h2>
<p>Un router de 20 dBm en 2,4 GHz a 10 m pierde 60,2 dB por distancia. Con dos tabiques y una pared de ladrillo (12 dB más), llegan unos <strong>−52 dBm</strong>: una señal muy buena.</p>
""",
        "faq": [
            ("¿Es mejor 2,4 GHz o 5 GHz?", "2,4 GHz llega más lejos y atraviesa mejor las paredes, pero es más lento y está más saturado. 5 GHz y 6 GHz son mucho más rápidos cerca del router o con pocas paredes."),
            ("¿Por qué el resultado no coincide con lo que mide mi móvil?", "Es una estimación con valores medios. Influyen las antenas, la orientación, los muebles, los electrodomésticos y las redes de los vecinos. Úsalo para comparar ubicaciones del router."),
            ("¿Qué es un dBm?", "Una medida de potencia en escala logarítmica: 0 dBm es 1 milivatio y cada 10 dB menos es diez veces menos potencia. Por eso las señales wifi son números negativos."),
        ],
        "relacionadas": ["ancho-banda-necesario", "latencia-distancia", "tiempo-descarga"],
    },
{
        "slug": "poe-presupuesto-switch",
        "titulo": "Calculadora de presupuesto PoE de un switch",
        "titulo_seo": "Potencia PoE necesaria: cuántos vatios necesita tu switch",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos vatios PoE necesita un switch para tus cámaras IP, puntos de acceso wifi y teléfonos, qué estándar (PoE, PoE+ o PoE++) y si te basta el tuyo.",
        "palabras": ["presupuesto poe", "potencia poe switch", "cuantos vatios poe necesito", "poe budget", "poe+ 802.3at", "switch poe camaras ip"],
        "intro": "Pon cuántos equipos de cada tipo vas a alimentar y lo que consume cada uno (viene en su ficha como «consumo máximo» o «power consumption»).",
        "campos": [
            {"id": "cam", "etiqueta": "Cámaras IP", "valor": 8, "paso": 1, "min": 0},
            {"id": "wcam", "etiqueta": "Consumo de cada cámara", "valor": 6, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Una cámara fija suele gastar 4-7 W; con infrarrojos o motorizada (PTZ), 10-25 W."},
            {"id": "ap", "etiqueta": "Puntos de acceso wifi", "valor": 2, "paso": 1, "min": 0},
            {"id": "wap", "etiqueta": "Consumo de cada punto de acceso", "valor": 15, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Wifi 5: 8-13 W. Wifi 6 y 6E: 13-25 W. Wifi 7: hasta 30-50 W."},
            {"id": "tel", "etiqueta": "Teléfonos IP", "valor": 4, "paso": 1, "min": 0},
            {"id": "wtel", "etiqueta": "Consumo de cada teléfono", "valor": 4, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "otro", "etiqueta": "Otros equipos PoE", "valor": 0, "paso": 1, "min": 0},
            {"id": "wotro", "etiqueta": "Consumo de cada uno de los otros equipos", "valor": 10, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "margen", "etiqueta": "Margen de reserva", "valor": 20, "paso": 5, "min": 0, "unidad": "%"},
            {"id": "sw", "etiqueta": "Presupuesto PoE de tu switch (si ya lo tienes)", "valor": 0, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Déjalo en 0 si todavía no lo has comprado."},
        ],
        "calculo": r"""
var e = [[v.cam, v.wcam], [v.ap, v.wap], [v.tel, v.wtel], [v.otro, v.wotro]], pd = 0, n = 0, mx = 0;
for (var i = 0; i < e.length; i++) {
  if (!(e[i][0] >= 0) || !(e[i][1] >= 0)) return "Los equipos y los consumos no pueden ser negativos.";
  var k = Math.floor(e[i][0]); pd += k * e[i][1]; n += k; if (k > 0 && e[i][1] > mx) mx = e[i][1];
}
if (n === 0) return "Pon al menos un equipo que alimentar por PoE.";
if (!(v.margen >= 0)) return "El margen no puede ser negativo.";
var pse = pd / 0.85, rec = pse * (1 + v.margen / 100);
var est = mx <= 12.95 ? "802.3af (PoE, hasta 15,4 W por puerto)" : mx <= 25.5 ? "802.3at (PoE+, hasta 30 W por puerto)" : mx <= 51 ? "802.3bt tipo 3 (PoE++, hasta 60 W por puerto)" : mx <= 71.3 ? "802.3bt tipo 4 (PoE++, hasta 90 W por puerto)" : "Más de lo que da el PoE estándar: ese equipo necesita su propia fuente";
var r = [["Presupuesto PoE recomendado (W)", rec, "num"], ["Consumo de los equipos (W)", pd, "num"],
         ["Potencia que entrega el switch, con pérdidas en el cable (W)", pse, "num"],
         ["Puertos PoE necesarios", n, "int"], ["Estándar PoE mínimo de los puertos", est, "texto"]];
if (v.sw > 0) r.push(["Tu switch", v.sw >= rec ? "Suficiente: te sobran " + (v.sw - rec).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " W" : v.sw >= pse ? "Justo: cubre el consumo, pero sin el margen de reserva" : "Insuficiente: faltan " + (pse - v.sw).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " W sin contar el margen", "texto"]);
return r;
""",
        "explicacion": """
<h2>Qué es el presupuesto PoE</h2>
<p>Un switch PoE (Power over Ethernet) alimenta a los equipos por el mismo cable de red. Además de la potencia máxima por puerto, tiene un <strong>presupuesto PoE total</strong>: los vatios que puede repartir entre todos los puertos a la vez. Si los equipos piden más, el switch apaga algunos puertos.</p>
<h2>Cómo se calcula</h2>
<p>Se suma lo que consume cada equipo y se tiene en cuenta que en el cable se pierde algo de potencia: en el peor caso (100 m de cable), el equipo recibe un 85 % de lo que sale del switch. Por eso un puerto PoE de 15,4 W garantiza 12,95 W en el otro extremo.</p>
<code class="formula">presupuesto = Σ (equipos · consumo) / 0,85 · (1 + margen)</code>
<p>El margen (un 20 % es lo habitual) cubre los picos, como el arranque de los infrarrojos de las cámaras por la noche, y deja sitio para ampliar.</p>
<h2>Estándares PoE</h2>
<ul>
<li><strong>802.3af (PoE)</strong>: 15,4 W por puerto, 12,95 W en el equipo.</li>
<li><strong>802.3at (PoE+)</strong>: 30 W por puerto, 25,5 W en el equipo.</li>
<li><strong>802.3bt (PoE++)</strong>: 60 W (tipo 3) o 90 W (tipo 4) por puerto.</li>
</ul>
<h2>Ejemplo</h2>
<p>8 cámaras de 6 W, 2 puntos de acceso de 15 W y 4 teléfonos de 4 W suman 94 W. Con pérdidas son 110,6 W y con un 20 % de margen, <strong>132,7 W</strong>. Necesitas 14 puertos, de tipo PoE+ porque los puntos de acceso pasan de 12,95 W.</p>
""",
        "faq": [
            ("¿Qué pasa si me paso del presupuesto PoE?", "El switch deja sin corriente los puertos de menor prioridad (normalmente los de número más alto) hasta volver a su límite. Las cámaras o los puntos de acceso se apagan o se reinician."),
            ("¿Algunos switches reservan más potencia de la que se usa?", "Sí. Los que reparten por clase reservan el máximo de la clase de cada equipo (por ejemplo, 15,4 W para uno de clase 3 aunque gaste 6 W). Si tu switch funciona así, calcula con el máximo de la clase."),
            ("¿Un equipo PoE+ funciona en un puerto PoE normal?", "Solo si consume menos de 12,95 W. Si necesita más, no arranca o se reinicia. Al revés no hay problema: un equipo PoE normal funciona en un puerto PoE+."),
        ],
        "relacionadas": ["almacenamiento-grabador-camaras", "autonomia-sai", "consumo-ordenador", "alcance-wifi-paredes"],
    },
    {
        "slug": "trafico-web-hosting",
        "titulo": "Calculadora de tráfico mensual de una web (transferencia del hosting)",
        "titulo_seo": "Cuánta transferencia mensual necesita mi web: GB según las visitas",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos GB de transferencia al mes gasta una web según las visitas, las páginas por visita y lo que pesa cada página, para elegir el plan de hosting.",
        "palabras": ["transferencia mensual hosting", "cuanto trafico necesita mi web", "ancho de banda hosting gb", "gb al mes web visitas", "calcular trafico web", "transferencia hosting calcular"],
        "intro": "Las visitas y las páginas por visita están en tu analítica (Google Analytics o similar). El peso de una página lo ves en las herramientas para desarrolladores del navegador, pestaña «Red».",
        "campos": [
            {"id": "vis", "etiqueta": "Visitas al mes", "valor": 20000, "paso": 1, "min": 0},
            {"id": "pag", "etiqueta": "Páginas vistas por visita", "valor": 3, "paso": "any", "min": 0},
            {"id": "peso", "etiqueta": "Peso medio de una página", "valor": 2, "paso": "any", "min": 0, "unidad": "MB"},
            {"id": "cache", "etiqueta": "Ahorro por la caché del navegador", "valor": 30, "paso": 5, "min": 0, "max": 90, "unidad": "%",
             "ayuda": "Las imágenes, estilos y scripts que el visitante ya tiene no se descargan de nuevo. Un 20-40 % es normal."},
            {"id": "bots", "etiqueta": "Tráfico extra de bots y buscadores", "valor": 20, "paso": 5, "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.vis >= 0) || !(v.pag >= 0) || !(v.peso >= 0)) return "Los datos no pueden ser negativos.";
if (!(v.cache >= 0 && v.cache < 100) || !(v.bots >= 0)) return "Revisa los porcentajes: la caché tiene que estar entre 0 y 99 %.";
var mb = v.vis * v.pag * v.peso * (1 - v.cache / 100) * (1 + v.bots / 100);
if (!(mb > 0)) return "Pon las visitas, las páginas por visita y el peso de la página.";
var gb = mb / 1000, dia = gb / 30;
return [["Transferencia al mes (GB)", gb, "num"], ["Transferencia al día (GB)", dia, "num"],
        ["GB por cada 1000 visitas", gb / v.vis * 1000, "num"],
        ["Ancho de banda medio (Mbps)", gb * 8000 / (30 * 86400), "num"],
        ["Ancho de banda en la hora punta (Mbps)", dia * 0.1 * 8000 / 3600, "num"],
        ["Plan recomendado (con el doble de margen, GB/mes)", Math.ceil(gb * 2 / 10) * 10, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada vez que alguien abre una página, el servidor le envía el HTML, las imágenes, los estilos y los scripts. La transferencia mensual es lo que suman todas esas descargas:</p>
<code class="formula">GB al mes = visitas · páginas por visita · peso de la página (MB) · (1 − caché) · (1 + bots) / 1000</code>
<p>La caché del navegador reduce el tráfico porque quien navega por varias páginas no vuelve a descargar el logo ni los estilos. Los bots (Google, otros buscadores, herramientas de SEO) añaden tráfico que no sale en la analítica. Se usan gigabytes decimales (1 GB = 1000 MB), como en la mayoría de los planes de hosting.</p>
<p>El ancho de banda medio reparte esos GB entre todos los segundos del mes. La hora punta supone que en la hora con más visitas llega el 10 % del tráfico del día.</p>
<h2>Ejemplo</h2>
<p>20 000 visitas de 3 páginas de 2 MB son 120 000 MB. Con un 30 % de caché quedan 84 000 MB y con un 20 % de bots, 100 800 MB: unos <strong>101 GB al mes</strong>. Un plan de 200 GB va sobrado.</p>
<h2>Cómo bajar el tráfico</h2>
<p>Comprime las imágenes (WebP o AVIF), sirve los archivos estáticos con una CDN y activa la caché con cabeceras de larga duración. Bajar el peso de la página de 2 MB a 1 MB reduce la transferencia a la mitad y además hace la web más rápida.</p>
""",
        "faq": [
            ("¿Qué es la transferencia mensual de un hosting?", "Es el máximo de datos que tu web puede enviar a los visitantes en un mes. Si te pasas, según el proveedor, te cobran el exceso, te limitan la velocidad o suspenden la web hasta el mes siguiente."),
            ("¿Cuánto pesa una página web normal?", "La mediana de las webs ronda los 2 MB en móvil y algo más en ordenador. Una página optimizada puede quedarse en 0,5-1 MB."),
            ("¿Qué significa «tráfico ilimitado»?", "Que no te cobran por GB, pero casi siempre hay un límite de uso razonable en las condiciones. Para una web pequeña o mediana no suele ser un problema."),
        ],
        "relacionadas": ["ancho-banda-necesario", "coste-nube-almacenamiento", "uptime-disponibilidad", "megabits-a-megabytes"],
    },
    {
        "slug": "tiempo-transferencia-usb",
        "titulo": "Calculadora de tiempo de copia por USB, Thunderbolt o red",
        "titulo_seo": "Cuánto tarda en copiarse un archivo por USB 2.0, 3.0 o Thunderbolt",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto tarda en copiarse un archivo por USB 2.0, USB 3.x, USB4, Thunderbolt, cable de red o wifi, según la velocidad del disco.",
        "palabras": ["cuanto tarda en copiar por usb", "velocidad usb 3.0 real", "tiempo copia usb 2.0", "velocidad thunderbolt", "tiempo transferencia archivos", "copiar 100 gb usb"],
        "intro": "Pon lo que ocupa lo que vas a copiar, la conexión y el disco más lento de los dos (el de origen o el de destino). La copia nunca va más rápida que él.",
        "campos": [
            {"id": "t", "etiqueta": "Tamaño de lo que copias", "valor": 50, "paso": "any", "min": 0},
            {"id": "ut", "etiqueta": "Unidad", "tipo": "opciones", "valor": "gb",
             "opciones": [("mb", "MB"), ("gb", "GB"), ("tb", "TB")]},
            {"id": "con", "etiqueta": "Conexión", "tipo": "opciones", "valor": "u3",
             "opciones": [("u2", "USB 2.0 (480 Mbps)"), ("u3", "USB 3.0 / 3.2 Gen 1 (5 Gbps)"), ("u10", "USB 3.2 Gen 2 (10 Gbps)"), ("u20", "USB 3.2 Gen 2x2 (20 Gbps)"),
                          ("tb", "Thunderbolt 3/4 o USB4 (40 Gbps)"), ("tb5", "Thunderbolt 5 (80 Gbps)"), ("e100", "Red de 100 Mbps"), ("e1", "Red gigabit (1 Gbps)"),
                          ("e25", "Red de 2,5 Gbps"), ("e10", "Red de 10 Gbps"), ("w5", "Wifi 5 (buena señal)"), ("w6", "Wifi 6 (buena señal)")]},
            {"id": "disco", "etiqueta": "Disco o memoria más lenta", "tipo": "opciones", "valor": "hdd",
             "opciones": [("no", "No limita (o no lo sé)"), ("pen2", "Pendrive barato o USB 2.0"), ("sd", "Tarjeta SD o microSD"), ("pen3", "Pendrive USB 3 rápido"),
                          ("hdd", "Disco duro (HDD)"), ("sata", "SSD SATA"), ("nvme", "SSD NVMe")]},
            {"id": "arch", "etiqueta": "Tipo de archivos", "tipo": "opciones", "valor": "grande",
             "opciones": [("grande", "Pocos archivos grandes (vídeos, copias, imágenes de disco)"), ("peq", "Muchos archivos pequeños (fotos, documentos)")]},
        ],
        "calculo": r"""
var mb = v.t * { mb: 1, gb: 1000, tb: 1e6 }[v.ut];
if (!(mb > 0)) return "Pon el tamaño de lo que vas a copiar.";
var c = { u2: [35, 480], u3: [400, 5000], u10: [900, 10000], u20: [1800, 20000], tb: [2800, 40000], tb5: [6000, 80000],
          e100: [11, 100], e1: [112, 1000], e25: [280, 2500], e10: [1100, 10000], w5: [50, 867], w6: [90, 1200] }[v.con];
var d = { no: Infinity, pen2: 20, sd: 60, pen3: 120, hdd: 140, sata: 500, nvme: 2500 }[v.disco];
var vel = Math.min(c[0], d), lim = d < c[0] ? "El disco o la memoria" : "La conexión";
if (v.arch === "peq") vel = vel * 0.5;
var s = mb / vel;
var f = function (x) { x = Math.round(x); if (x < 60) return x + " s"; var h = Math.floor(x / 3600), m = Math.floor(x % 3600 / 60), ss = x % 60; return (h ? h + " h " : "") + m + " min" + (h ? "" : " " + ss + " s"); };
return [["Tiempo estimado", f(s), "texto"], ["Velocidad real de la copia (MB/s)", vel, "num"],
        ["Qué limita la velocidad", lim, "texto"], ["Minutos", s / 60, "num"],
        ["Tiempo con la velocidad teórica de la conexión", f(mb / (c[1] / 8)), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tiempo es el tamaño dividido por la velocidad real de la copia, que es la menor entre la de la conexión y la del disco más lento:</p>
<code class="formula">tiempo (s) = tamaño (MB) / mín(velocidad real de la conexión, velocidad del disco) (MB/s)</code>
<p>La velocidad que anuncian las conexiones está en megabits por segundo y es teórica. Para pasarla a megabytes se divide entre 8, y en la práctica se pierde una parte en el protocolo. La calculadora usa velocidades reales típicas:</p>
<ul>
<li>USB 2.0: unos 35 MB/s. USB 3.0 (5 Gbps): unos 400 MB/s. USB 3.2 Gen 2: unos 900 MB/s.</li>
<li>Thunderbolt 3/4 y USB4: unos 2800 MB/s con un SSD rápido.</li>
<li>Red gigabit: unos 112 MB/s. Wifi: muy variable; con buena señal, 50-90 MB/s.</li>
<li>Disco duro: unos 140 MB/s. SSD SATA: unos 500 MB/s. Pendrive barato: 10-30 MB/s al escribir.</li>
</ul>
<p>Con muchos archivos pequeños la copia va más o menos a la mitad, porque el sistema tiene que crear cada archivo por separado.</p>
<h2>Ejemplo</h2>
<p>50 GB por USB 3.0 a un disco duro externo: la conexión aguanta 400 MB/s, pero el disco solo escribe a 140 MB/s. 50 000 / 140 = 357 s, unos <strong>6 minutos</strong>. Con la velocidad teórica de 5 Gbps (625 MB/s) serían 80 segundos, pero el disco no da para tanto.</p>
""",
        "faq": [
            ("¿Por qué mi USB 3.0 copia tan lento?", "Lo más habitual es que el límite sea el pendrive o el disco, no el puerto. También pasa si lo conectas a un puerto USB 2.0 (suelen ser negros; los 3.0 suelen ser azules) o con un cable antiguo."),
            ("¿Por qué la copia empieza rápida y luego se frena?", "Muchos pendrives y SSD baratos tienen una caché rápida de pocos GB. Cuando se llena, escriben a su velocidad real, que puede ser muy inferior."),
            ("¿Es más rápido comprimir antes de copiar?", "Con miles de archivos pequeños, sí: copiar un único archivo .zip suele ser más rápido que copiar todos por separado, sobre todo en pendrives y por red."),
        ],
        "relacionadas": ["copia-seguridad-tiempo", "tiempo-descarga", "megabits-a-megabytes", "mb-gb"],
    },
    {
        "slug": "expresion-cron",
        "titulo": "Explicador de expresiones cron con próximas ejecuciones",
        "titulo_seo": "Expresión cron explicada: qué significa y cuándo se ejecuta",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Escribe una expresión cron (como */15 9-17 * * 1-5) y verás en español qué significa y las próximas cinco fechas y horas en que se ejecutará.",
        "palabras": ["expresion cron", "crontab explicacion", "cron cada 5 minutos", "generador cron", "crontab sintaxis", "cron proxima ejecucion"],
        "intro": "Escribe los cinco campos separados por espacios: minuto, hora, día del mes, mes y día de la semana. También valen atajos como @daily o @hourly.",
        "campos": [
            {"id": "expr", "etiqueta": "Expresión cron", "tipo": "texto", "valor": "*/15 9-17 * * 1-5", "ejemplo": "0 3 * * 0"},
        ],
        "calculo": r"""
var s = String(v.expr || "").trim().toLowerCase().replace(/\s+/g, " ");
var alias = { "@yearly": "0 0 1 1 *", "@annually": "0 0 1 1 *", "@monthly": "0 0 1 * *", "@weekly": "0 0 * * 0", "@daily": "0 0 * * *", "@midnight": "0 0 * * *", "@hourly": "0 * * * *" };
if (s === "@reboot") return "@reboot no tiene horario: se ejecuta una sola vez cada vez que arranca el equipo.";
if (alias[s]) s = alias[s];
var p = s.split(" ");
if (p.length !== 5) return "Una expresión cron tiene 5 campos separados por espacios: minuto, hora, día del mes, mes y día de la semana. Por ejemplo: */15 9-17 * * 1-5";
var MES = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], DIA = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"];
var NMES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
var NDIA = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"], CDIA = ["dom", "lun", "mar", "mié", "jue", "vie", "sáb"];
var LIM = [[0, 59], [0, 23], [1, 31], [1, 12], [0, 7]], NOM = ["minuto", "hora", "día del mes", "mes", "día de la semana"];
var num = function (x, i) {
  if (i === 3 && MES.indexOf(x) >= 0) return MES.indexOf(x) + 1;
  if (i === 4 && DIA.indexOf(x) >= 0) return DIA.indexOf(x);
  return /^\d+$/.test(x) ? Number(x) : NaN;
};
var leer = function (txt, i) {
  var lo = LIM[i][0], hi = LIM[i][1], set = {}, partes = txt.split(",");
  for (var j = 0; j < partes.length; j++) {
    var a = partes[j], paso = 1, m = a.split("/");
    if (m.length > 2) return null;
    if (m.length === 2) { if (!/^\d+$/.test(m[1]) || Number(m[1]) < 1) return null; paso = Number(m[1]); a = m[0]; }
    var ini, fin;
    if (a === "*") { ini = lo; fin = i === 4 ? 6 : hi; }
    else if (a.indexOf("-") >= 0) { var r = a.split("-"); if (r.length !== 2) return null; ini = num(r[0], i); fin = num(r[1], i); }
    else { ini = num(a, i); fin = m.length === 2 ? (i === 4 ? 6 : hi) : ini; }
    if (isNaN(ini) || isNaN(fin) || ini < lo || fin > hi || ini > fin) return null;
    for (var x = ini; x <= fin; x += paso) set[i === 4 && x === 7 ? 0 : x] = true;
  }
  return set;
};
var S = [];
for (var i = 0; i < 5; i++) { S[i] = leer(p[i], i); if (!S[i]) return "El campo del " + NOM[i] + " («" + p[i] + "») no es válido. Admite *, números del " + LIM[i][0] + " al " + LIM[i][1] + ", rangos (1-5), listas (1,3,5) y pasos (*/10)."; }
var ks = function (o) { return Object.keys(o).map(Number).sort(function (a, b) { return a - b; }); };
var yl = function (a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " y " + a[a.length - 1]; };
var grupos = function (a) { var g = [], k = 0; while (k < a.length) { var q = k; while (q + 1 < a.length && a[q + 1] === a[q] + 1) q++; g.push([a[k], a[q]]); k = q + 1; } return g; };
var frase = function (a, fmt, uno, varios, fmtL) {
  fmtL = fmtL || fmt;
  var g = grupos(a);
  if (g.length === 1 && g[0][1] - g[0][0] >= 2) return "de " + fmt(g[0][0]) + " a " + fmt(g[0][1]);
  var t = []; g.forEach(function (x) { if (x[1] - x[0] >= 2) t.push(fmt(x[0]) + " a " + fmt(x[1])); else for (var y = x[0]; y <= x[1]; y++) t.push(fmtL(y)); });
  return (a.length === 1 ? uno : varios) + yl(t);
};
var star = function (i) { return p[i].charAt(0) === "*"; }, cada = function (i) { var m = /^\*\/(\d+)$/.exec(p[i]); return m ? Number(m[1]) : 0; };
var pad = function (n) { return (n < 10 ? "0" : "") + n; };
var mins = ks(S[0]), hrs = ks(S[1]), partes = [];
if (mins.length === 1 && !star(1) && hrs.length <= 6) partes.push("a las " + yl(hrs.map(function (h) { return pad(h) + ":" + pad(mins[0]); })));
else {
  partes.push(p[0] === "*" ? "cada minuto" : cada(0) ? "cada " + cada(0) + " minutos" : frase(mins, String, "en el minuto ", "en los minutos ") + (p[1] === "*" ? " de cada hora" : ""));
  if (p[1] !== "*") partes.push(cada(1) ? "cada " + cada(1) + " horas" : frase(hrs, String, "a las ", "a las ") + " h");
}
var dom = ks(S[2]), mes = ks(S[3]), dow = ks(S[4]);
var tdom = star(2) ? "" : frase(dom, String, "el día ", "los días ") + (star(3) ? " de cada mes" : " del mes");
var tdow = star(4) ? "" : frase(dow, function (d) { return NDIA[d]; }, "los ", "los ", function (d) { return NDIA[d].replace(/o$/, "os"); });
if (tdom && tdow) partes.push(tdom + " o " + tdow); else if (tdom) partes.push(tdom); else if (tdow) partes.push(tdow); else if (p[1] !== "*") partes.push("todos los días");
if (!star(3)) partes.push(frase(mes, function (m) { return NMES[m - 1]; }, "en ", "en "));
var desc = "Se ejecuta " + partes.join(", ") + ".";
var diaOk = function (d) { var a = S[2][d.getDate()], b = S[4][d.getDay()]; if (star(2) && star(4)) return true; if (star(2)) return !!b; if (star(4)) return !!a; return !!(a || b); };
var d = new Date(); d.setSeconds(0, 0); d.setMinutes(d.getMinutes() + 1);
var prox = [], guarda = 0;
while (prox.length < 5 && guarda < 100000) {
  guarda++;
  if (!S[3][d.getMonth() + 1]) { d.setMonth(d.getMonth() + 1, 1); d.setHours(0, 0, 0, 0); continue; }
  if (!diaOk(d)) { d.setDate(d.getDate() + 1); d.setHours(0, 0, 0, 0); continue; }
  if (!S[1][d.getHours()]) { d.setHours(d.getHours() + 1, 0, 0, 0); continue; }
  if (!S[0][d.getMinutes()]) { d.setMinutes(d.getMinutes() + 1, 0, 0); continue; }
  prox.push(CDIA[d.getDay()] + " " + pad(d.getDate()) + "/" + pad(d.getMonth() + 1) + "/" + d.getFullYear() + " " + pad(d.getHours()) + ":" + pad(d.getMinutes()));
  d.setMinutes(d.getMinutes() + 1);
}
var r = [["Qué significa", desc, "texto"]];
if (!prox.length) r.push(["Próximas ejecuciones", "Ninguna: esa combinación de fechas no existe (por ejemplo, el 31 de febrero)", "texto"]);
for (var k = 0; k < prox.length; k++) r.push([(k + 1) + "ª ejecución (hora de tu equipo)", prox[k], "texto"]);
return r;
""",
        "explicacion": """
<h2>Los cinco campos de cron</h2>
<p>Cron es el programador de tareas de Linux, macOS y muchos servicios en la nube (GitHub Actions, Kubernetes, AWS). Cada línea del crontab empieza con cinco campos:</p>
<code class="formula">minuto (0-59) · hora (0-23) · día del mes (1-31) · mes (1-12) · día de la semana (0-7; 0 y 7 son domingo)</code>
<ul>
<li><strong>*</strong> significa «todos»: * en la hora es cada hora.</li>
<li><strong>Rangos</strong>: 9-17 son las horas de 9 a 17, ambas incluidas.</li>
<li><strong>Listas</strong>: 1,15 son los días 1 y 15.</li>
<li><strong>Pasos</strong>: */15 en los minutos es cada 15 minutos (0, 15, 30 y 45); 0-30/10 es 0, 10, 20 y 30.</li>
<li>Los meses y los días se pueden escribir en inglés abreviado: jan-dec y sun-sat.</li>
</ul>
<p>Hay una regla que confunde a mucha gente: si se fijan a la vez el día del mes y el día de la semana, la tarea se ejecuta cuando se cumple <strong>cualquiera de los dos</strong>, no los dos a la vez. «0 9 1 * 1» se ejecuta el día 1 de cada mes y, además, todos los lunes.</p>
<h2>Ejemplos</h2>
<ul>
<li><strong>*/15 9-17 * * 1-5</strong>: cada 15 minutos, de 9 a 17 h, de lunes a viernes (la última vez, a las 17:45).</li>
<li><strong>0 3 * * 0</strong>: los domingos a las 03:00.</li>
<li><strong>30 8 1 * *</strong>: el día 1 de cada mes a las 08:30.</li>
<li><strong>@daily</strong>: todos los días a medianoche (igual que 0 0 * * *).</li>
</ul>
<p>Las próximas ejecuciones se calculan con la hora de tu dispositivo. El servidor donde corre cron puede tener otra zona horaria (muchos usan UTC).</p>
""",
        "faq": [
            ("¿Cómo pongo una tarea cada 5 minutos?", "Con */5 * * * *. Se ejecuta en los minutos 0, 5, 10… de cada hora."),
            ("¿Cron admite segundos?", "El cron clásico no: la precisión mínima es un minuto. Algunos programas, como Quartz o Spring, usan un sexto campo para los segundos al principio; esta calculadora usa el formato estándar de cinco campos."),
            ("¿Por qué mi tarea no se ejecuta a la hora que espero?", "Lo más habitual es la zona horaria: el servidor puede estar en UTC. También pasa con el cambio de hora: una tarea entre las 2:00 y las 3:00 puede saltarse o repetirse esa noche."),
        ],
        "relacionadas": ["timestamp-unix-a-fecha", "uptime-disponibilidad", "copia-seguridad-tiempo", "diferencia-horaria"],
    },
    {
        "slug": "generador-uuid",
        "titulo": "Generador de UUID v4 aleatorios",
        "titulo_seo": "Generador de UUID v4 online y comprobador de UUID",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Genera UUID v4 aleatorios (GUID) en tu navegador, en minúsculas, mayúsculas o sin guiones, o comprueba la versión de un UUID que ya tienes.",
        "palabras": ["generador uuid", "uuid v4", "generar guid", "uuid aleatorio", "comprobar uuid version", "uuid online"],
        "intro": "Elige cuántos UUID quieres y el formato. Se generan en tu navegador con su generador criptográfico: no se envían a ningún sitio. Cambia cualquier dato para generar otros.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres hacer?", "tipo": "opciones", "valor": "gen",
             "opciones": [("gen", "Generar UUID nuevos"), ("ver", "Comprobar un UUID")]},
            {"id": "n", "etiqueta": "Cuántos", "valor": 5, "paso": 1, "min": 1, "max": 50,
             "segun": {"modo": {"ver": None}}},
            {"id": "fmt", "etiqueta": "Formato", "tipo": "opciones", "valor": "min",
             "opciones": [("min", "Minúsculas con guiones"), ("may", "Mayúsculas con guiones"), ("sin", "Sin guiones"), ("llaves", "Con llaves {…} (estilo GUID de Windows)")],
             "segun": {"modo": {"ver": None}}},
            {"id": "uuid", "etiqueta": "UUID a comprobar", "tipo": "texto", "valor": "0190b4a2-6c1e-7a3b-9f42-1c2d3e4f5a6b", "ejemplo": "550e8400-e29b-41d4-a716-446655440000",
             "segun": {"modo": {"gen": None}}},
        ],
        "calculo": r"""
var hex = function (b) { var s = ""; for (var i = 0; i < b.length; i++) s += (b[i] < 16 ? "0" : "") + b[i].toString(16); return s; };
var conG = function (h) { return h.slice(0, 8) + "-" + h.slice(8, 12) + "-" + h.slice(12, 16) + "-" + h.slice(16, 20) + "-" + h.slice(20); };
if (v.modo === "ver") {
  var t = String(v.uuid || "").trim().toLowerCase().replace(/^urn:uuid:/, "");
  var m = /^[{(]?([0-9a-f]{8})-?([0-9a-f]{4})-?([0-9a-f]{4})-?([0-9a-f]{4})-?([0-9a-f]{12})[)}]?$/.exec(t);
  if (!m) return "Eso no es un UUID: tiene que tener 32 cifras hexadecimales (0-9 y a-f), normalmente en grupos de 8-4-4-4-12.";
  var h = m.slice(1).join("");
  if (/^0+$/.test(h)) return [["Tipo", "UUID nulo (todo ceros): se usa como valor vacío", "texto"], ["Forma normal", conG(h), "texto"]];
  if (/^f+$/.test(h)) return [["Tipo", "UUID máximo (todo f): valor especial", "texto"], ["Forma normal", conG(h), "texto"]];
  var ver = parseInt(h.charAt(12), 16), va = parseInt(h.charAt(16), 16);
  var vari = va < 8 ? "NCS (antigua, reservada)" : va < 12 ? "RFC 9562 (la estándar)" : va < 14 ? "Microsoft (antigua)" : "Reservada para el futuro";
  var nv = { 1: "1: fecha y hora + dirección MAC", 2: "2: seguridad DCE", 3: "3: generado con MD5 a partir de un nombre", 4: "4: aleatorio", 5: "5: generado con SHA-1 a partir de un nombre", 6: "6: fecha y hora reordenadas", 7: "7: fecha y hora Unix + parte aleatoria", 8: "8: formato personalizado" }[ver];
  var r = [["Versión", va >= 8 && va < 12 && nv ? nv : "Desconocida (" + ver + ")", "texto"], ["Variante", vari, "texto"], ["Forma normal", conG(h), "texto"]];
  if (ver === 7 && va >= 8 && va < 12) { var ms = parseInt(h.slice(0, 12), 16); r.push(["Creado el (UTC)", new Date(ms).toISOString().replace("T", " ").slice(0, 19), "texto"]); }
  return r;
}
var n = Math.floor(v.n);
if (!(n >= 1 && n <= 50)) return "Pon entre 1 y 50 UUID.";
var out = [];
for (var k = 0; k < n; k++) {
  var b = new Uint8Array(16);
  if (typeof crypto !== "undefined" && crypto.getRandomValues) crypto.getRandomValues(b); else for (var j = 0; j < 16; j++) b[j] = Math.floor(Math.random() * 256);
  b[6] = (b[6] & 0x0f) | 0x40; b[8] = (b[8] & 0x3f) | 0x80;
  var x = hex(b), u = v.fmt === "sin" ? x : conG(x);
  if (v.fmt === "may") u = u.toUpperCase(); else if (v.fmt === "llaves") u = "{" + u.toUpperCase() + "}";
  out.push(["UUID " + (k + 1), u, "texto"]);
}
return out;
""",
        "explicacion": """
<h2>Qué es un UUID</h2>
<p>Un UUID (identificador único universal; Microsoft lo llama GUID) es un número de 128 bits que se escribe como 32 cifras hexadecimales en grupos de 8-4-4-4-12, por ejemplo <code>550e8400-e29b-41d4-a716-446655440000</code>. Sirve para identificar registros, archivos o mensajes sin tener que coordinarse con nadie para no repetir números.</p>
<h2>Cómo se genera un UUID v4</h2>
<p>La versión 4 es casi entera aleatoria. De los 128 bits, 6 son fijos y el resto (122) se sortean:</p>
<ul>
<li>El primer carácter del tercer grupo es siempre <strong>4</strong> (la versión).</li>
<li>El primer carácter del cuarto grupo es <strong>8, 9, a o b</strong> (la variante estándar, definida en la RFC 9562).</li>
</ul>
<p>Esta página usa <code>crypto.getRandomValues</code>, el generador criptográfico del navegador, así que los UUID no son predecibles.</p>
<h2>Probabilidad de repetir uno</h2>
<p>Con 122 bits aleatorios hay unos 5,3 × 10³⁶ UUID posibles. Para tener un 50 % de probabilidad de que dos coincidan habría que generar unos 2,7 × 10¹⁸, es decir, mil millones por segundo durante 85 años.</p>
<h2>Comprobar un UUID</h2>
<p>En el modo «Comprobar» la calculadora lee la versión y la variante. Si es un UUID v7, también da la fecha en que se creó, porque sus primeros 48 bits son los milisegundos desde 1970.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre UUID y GUID?", "Ninguna en la práctica: GUID es el nombre que usa Microsoft. En Windows se suelen escribir en mayúsculas y entre llaves."),
            ("¿Es mejor usar UUID v4 o v7?", "El v7 empieza por la fecha y hora, así que los nuevos quedan ordenados, lo que va mejor como clave primaria en bases de datos. El v4 no revela cuándo se creó, y es mejor para identificadores públicos."),
            ("¿Puedo usar un UUID como contraseña o token secreto?", "Un UUID v4 bien generado es difícil de adivinar, pero no está pensado para eso. Para tokens de seguridad es mejor usar 128 bits o más de un generador criptográfico codificados en base64 o hexadecimal."),
        ],
        "relacionadas": ["hash-sha256", "codificar-base64", "fortaleza-contrasena", "timestamp-unix-a-fecha"],
    },
    {
        "slug": "codificar-url",
        "titulo": "Codificar y descodificar URL (urlencode y urldecode)",
        "titulo_seo": "Codificar y descodificar URL online: %20, tildes y caracteres especiales",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Codifica texto para usarlo en una URL (espacios como %20, tildes, eñes y símbolos) o descodifica una URL con códigos %XX a texto normal.",
        "palabras": ["urlencode", "urldecode", "codificar url", "descodificar url", "%20", "encodeuricomponent", "caracteres especiales url", "percent encoding"],
        "intro": "Elige si quieres codificar o descodificar y pega el texto. Todo se hace en tu navegador: no se envía a ningún sitio.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres hacer?", "tipo": "opciones", "valor": "cod",
             "opciones": [("cod", "Codificar texto para una URL"), ("dec", "Descodificar una URL a texto")]},
            {"id": "x", "etiqueta": "Texto", "tipo": "texto", "valor": "café con leche & 100% azúcar", "ejemplo": "https://ejemplo.com/buscar?q=año nuevo",
             "segun": {"modo": {"cod": "Texto a codificar", "dec": "URL o texto codificado"}}},
            {"id": "tipo", "etiqueta": "Qué vas a codificar", "tipo": "opciones", "valor": "comp",
             "opciones": [("comp", "Un valor o parámetro (codifica también / ? & = #)"),
                          ("url", "Una URL entera (respeta / ? & = # :)"),
                          ("form", "Datos de formulario (espacios como +)")],
             "segun": {"modo": {"dec": None}}},
        ],
        "calculo": r"""
var s = String(v.x);
if (v.modo === "cod") {
  var out;
  try {
    if (v.tipo === "url") out = encodeURI(s);
    else {
      out = encodeURIComponent(s).replace(/[!'()*]/g, function (c) { return "%" + c.charCodeAt(0).toString(16).toUpperCase(); });
      if (v.tipo === "form") out = out.replace(/%20/g, "+");
    }
  } catch (e) { return "El texto tiene un carácter que no se puede codificar (un emoji partido o un carácter suelto no válido)."; }
  var n = (out.match(/%[0-9A-F]{2}/g) || []).length;
  return [["Texto codificado", out || "(vacío)", "texto"], ["Caracteres antes", s.length, "int"], ["Caracteres después", out.length, "int"], ["Bytes convertidos a %XX", n, "int"]];
}
var t = s.replace(/\+/g, " ");
var res;
try { res = decodeURIComponent(t); }
catch (e) { return "No se puede descodificar: hay un % que no va seguido de dos cifras hexadecimales válidas (como %20) o los códigos no forman texto UTF-8."; }
var r = [["Texto descodificado", res || "(vacío)", "texto"], ["Códigos %XX encontrados", (s.match(/%[0-9A-Fa-f]{2}/g) || []).length, "int"]];
if (s.indexOf("+") >= 0) r.push(["Nota", "Los + se han leído como espacios, como en los formularios. Si el + era un signo más de verdad, estaría codificado como %2B.", "texto"]);
var q = res.indexOf("?");
if (q >= 0) {
  var pares = res.slice(q + 1).split("#")[0].split("&").filter(function (p) { return p; });
  for (var i = 0; i < pares.length && i < 10; i++) { var kv = pares[i].split("="); r.push(["Parámetro «" + kv[0] + "»", kv.slice(1).join("=") || "(vacío)", "texto"]); }
}
return r;
""",
        "explicacion": """
<h2>Por qué hay que codificar las URL</h2>
<p>Una URL solo puede llevar letras sin tilde, números y unos pocos símbolos. Todo lo demás (espacios, tildes, eñes, emojis o símbolos con significado propio como <code>&amp;</code> o <code>?</code>) se escribe con la <strong>codificación por porcentaje</strong>: cada byte del carácter en UTF-8 se convierte en un <code>%</code> seguido de dos cifras hexadecimales.</p>
<code class="formula">espacio → %20 · á → %C3%A1 · ñ → %C3%B1 · &amp; → %26 · € → %E2%82%AC</code>
<p>Las letras con tilde ocupan 2 bytes en UTF-8 (dos códigos %XX) y el euro o muchos emojis, 3 o 4.</p>
<h2>Qué opción elegir</h2>
<ul>
<li><strong>Un valor o parámetro</strong> (como <code>encodeURIComponent</code> de JavaScript o <code>rawurlencode</code> de PHP): codifica también <code>/ ? &amp; = #</code>. Es lo que necesitas para meter un texto dentro de un parámetro, por ejemplo <code>?q=</code>, sin romper la URL.</li>
<li><strong>Una URL entera</strong> (<code>encodeURI</code>): deja tal cual los símbolos que estructuran la URL y solo codifica espacios, tildes y otros caracteres no permitidos.</li>
<li><strong>Datos de formulario</strong> (<code>application/x-www-form-urlencoded</code>, como <code>urlencode</code> de PHP): igual que un parámetro, pero los espacios se escriben como <code>+</code>.</li>
</ul>
<p>Al descodificar, la calculadora convierte los <code>+</code> en espacios y, si el texto es una URL con parámetros, los muestra uno a uno.</p>
""",
        "faq": [
            ("¿Es lo mismo %20 que +?", "Los dos significan un espacio, pero el + solo vale en la parte de los parámetros (después de ?) y en formularios. En la ruta de la URL hay que usar %20."),
            ("¿Codificar una URL la protege o la cifra?", "No. Es solo una forma de escribir los caracteres; cualquiera puede descodificarla. Para ocultar datos hace falta cifrado (HTTPS) y no ponerlos en la URL."),
            ("¿Por qué una ñ se convierte en %C3%B1 y no en un solo código?", "Porque la URL se codifica en UTF-8, y en UTF-8 la ñ ocupa dos bytes (C3 y B1). Cada byte lleva su propio %."),
        ],
        "relacionadas": ["codificar-base64", "hash-sha256", "texto-a-binario", "validar-json"],
    },
    {
        "slug": "validar-json",
        "titulo": "Validador de JSON online (comprobar y minificar)",
        "titulo_seo": "Validar JSON online: encuentra el error y minifica el JSON",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Comprueba si un JSON es válido, dice dónde está el error y qué suele causarlo, y te da el JSON minificado con su tamaño, número de claves y profundidad.",
        "palabras": ["validar json", "json validator", "comprobar json", "minificar json", "json valido", "error json", "json lint"],
        "intro": "Pega el JSON en el campo (puede ir en una sola línea). Se comprueba en tu navegador con el mismo analizador que usan las webs.",
        "campos": [
            {"id": "x", "etiqueta": "JSON", "tipo": "texto", "valor": "{\"nombre\": \"Ana\", \"edad\": 34, \"aficiones\": [\"leer\", \"nadar\"], \"activo\": true}",
             "ejemplo": "{\"clave\": \"valor\"}"},
        ],
        "calculo": r"""
var s = String(v.x).trim();
if (!s) return "Pega un JSON para comprobarlo.";
var obj;
try { obj = JSON.parse(s); }
catch (e) {
  var m = /position (\d+)/.exec(e.message), pos = m ? Number(m[1]) : -1;
  var r = [["Resultado", "JSON NO válido", "texto"], ["Error", e.message, "texto"]];
  if (pos >= 0) r.push(["Cerca de", "carácter " + (pos + 1) + ": …" + s.slice(Math.max(0, pos - 15), pos) + " ⟶ " + s.slice(pos, pos + 15) + "…", "texto"]);
  var pistas = [];
  if (/'[^']*'\s*:/.test(s) || /:\s*'/.test(s)) pistas.push("usa comillas dobles \" en vez de simples '");
  if (/,\s*[}\]]/.test(s)) pistas.push("quita la coma que hay antes de un } o un ]");
  if (/[{,]\s*[A-Za-z_][\w]*\s*:/.test(s)) pistas.push("las claves tienen que ir entre comillas dobles");
  if (/\/\/|\/\*/.test(s)) pistas.push("JSON no admite comentarios");
  if (/\b(undefined|NaN|Infinity)\b/.test(s)) pistas.push("undefined, NaN e Infinity no existen en JSON (usa null)");
  if (pistas.length) r.push(["Posible causa", pistas.join("; "), "texto"]);
  return r;
}
var claves = 0, prof = 0;
var recorre = function (o, d) {
  if (d > prof) prof = d;
  if (Array.isArray(o)) o.forEach(function (x) { recorre(x, d + 1); });
  else if (o && typeof o === "object") Object.keys(o).forEach(function (k) { claves++; recorre(o[k], d + 1); });
};
recorre(obj, 0);
var min = JSON.stringify(obj), bytes = function (t) { return new TextEncoder().encode(t).length; };
var tipo = Array.isArray(obj) ? "lista (array) con " + obj.length + " elementos" : obj === null ? "null" : typeof obj === "object" ? "objeto con " + Object.keys(obj).length + " claves" : typeof obj;
return [["Resultado", "JSON válido", "texto"], ["Raíz", tipo, "texto"], ["Claves en total", claves, "int"], ["Profundidad máxima", prof, "int"],
  ["Tamaño original (bytes)", bytes(s), "int"], ["Tamaño minificado (bytes)", bytes(min), "int"], ["JSON minificado", min, "texto"]];
""",
        "explicacion": """
<h2>Qué comprueba</h2>
<p>La calculadora analiza el texto con <code>JSON.parse</code>, el analizador estándar del navegador, que sigue la especificación de JSON (RFC 8259). Si es válido, cuenta las claves de todos los objetos, mide la profundidad (cuántos niveles de objetos y listas hay uno dentro de otro) y lo devuelve <strong>minificado</strong>: sin espacios ni saltos de línea, que es como ocupa menos al enviarlo por una API.</p>
<h2>Los errores más habituales</h2>
<ul>
<li><strong>Comillas simples</strong>: en JSON las cadenas y las claves van siempre entre comillas dobles: <code>{"a": "b"}</code>, nunca <code>{'a': 'b'}</code>.</li>
<li><strong>Claves sin comillas</strong>: <code>{nombre: "Ana"}</code> vale en JavaScript, pero no en JSON.</li>
<li><strong>Coma final</strong>: <code>[1, 2, 3,]</code> da error.</li>
<li><strong>Comentarios</strong>: JSON no admite <code>//</code> ni <code>/* */</code>.</li>
<li><strong>Valores que no existen</strong>: <code>undefined</code>, <code>NaN</code> o <code>Infinity</code>; usa <code>null</code> o un número.</li>
</ul>
<p>Cuando el JSON no es válido, verás el mensaje del analizador, el punto aproximado donde falla y, si la detecta, la causa más probable.</p>
""",
        "faq": [
            ("¿Puedo pegar un JSON de varias líneas?", "Sí. Al pegarlo en el campo los saltos de línea desaparecen, pero eso no cambia el JSON: los espacios y saltos entre elementos no cuentan."),
            ("¿Se envía mi JSON a algún servidor?", "No. Se comprueba en tu navegador; puedes usarlo con datos privados."),
            ("¿Qué diferencia hay entre JSON y un objeto de JavaScript?", "JSON es un formato de texto más estricto: comillas dobles obligatorias, sin funciones, sin comentarios ni comas finales. Todo JSON válido es JavaScript válido, pero no al revés."),
        ],
        "relacionadas": ["codificar-url", "codificar-base64", "hash-sha256", "expresion-cron"],
    },
    {
        "slug": "bitrate-streaming-obs",
        "titulo": "Bitrate para hacer directos en OBS según la resolución",
        "titulo_seo": "Qué bitrate poner en OBS para emitir en YouTube o Twitch",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula el bitrate de vídeo para emitir en directo según la resolución y los FPS, la velocidad de subida que necesitas y cuánto ocupa una hora grabada.",
        "palabras": ["bitrate obs", "bitrate youtube directo", "bitrate twitch", "que bitrate poner", "velocidad subida streaming", "bitrate 1080p 60fps", "obs configuracion directo"],
        "intro": "Elige la resolución y los fotogramas por segundo de tu emisión. Si emites en una plataforma con límite de bitrate, indícalo.",
        "campos": [
            {"id": "res", "etiqueta": "Resolución", "tipo": "opciones", "valor": "1080",
             "opciones": [("2160", "4K (2160p)"), ("1440", "1440p"), ("1080", "1080p (Full HD)"), ("720", "720p (HD)"), ("480", "480p")]},
            {"id": "fps", "etiqueta": "Fotogramas por segundo", "tipo": "opciones", "valor": 60,
             "opciones": [(30, "30 FPS (o 25)"), (60, "60 FPS (o 50)")]},
            {"id": "plat", "etiqueta": "Plataforma", "tipo": "opciones", "valor": "yt",
             "opciones": [("yt", "YouTube (sin límite práctico)"), ("lim", "Otra con un bitrate máximo (Twitch, Kick…)")]},
            {"id": "lim", "etiqueta": "Bitrate máximo de la plataforma", "valor": 6000, "min": 500, "paso": 100, "unidad": "kbps",
             "ayuda": "Míralo en las instrucciones de emisión de tu plataforma.", "segun": {"plat": {"yt": None}}},
            {"id": "aud", "etiqueta": "Bitrate de audio", "valor": 160, "min": 64, "paso": 32, "unidad": "kbps"},
        ],
        "calculo": r"""
var T = {2160: [42000, 50000], 1440: [21000, 34000], 1080: [14000, 17000], 720: [8000, 8000], 480: [4000, 4000]};
var W = {2160: 3840, 1440: 2560, 1080: 1920, 720: 1280, 480: 854};
var res = Number(v.res), fps = Number(v.fps), fila = T[res];
if (!fila) return "Elige una resolución.";
if (!(v.aud > 0)) return "Pon el bitrate de audio en kbps (lo normal es 128 o 160).";
var yt = fps >= 50 ? fila[1] : fila[0], br = yt, nota = "Recomendación de YouTube para H.264";
if (v.plat === "lim") {
  if (!(v.lim > 0)) return "Pon el bitrate máximo de la plataforma en kbps.";
  br = Math.min(yt, v.lim); nota = br < yt ? "Limitado por la plataforma (YouTube recomendaría " + yt + " kbps)" : "Por debajo del límite de la plataforma";
}
var pix = W[res] * res * fps, bpp = br * 1000 / pix;
var total = br + v.aud, subida = total * 1.35 / 1000;
var gbh = total * 1000 * 3600 / 8 / 1e9;
var cal = bpp >= 0.07 ? "Buena para casi cualquier contenido" : bpp >= 0.04 ? "Correcta; en juegos con mucho movimiento puede pixelarse" : "Justa: con tanto movimiento se verá pixelado. Baja la resolución o los FPS";
var r = [["Bitrate de vídeo (kbps)", br, "int"], ["Origen", nota, "texto"], ["Bitrate total, vídeo + audio (kbps)", total, "int"],
  ["Velocidad de subida mínima con un 35 % de margen (Mbps)", subida, "num"], ["Bits por píxel", bpp, "num"], ["Calidad esperada", cal, "texto"], ["Una hora grabada ocupa (GB)", gbh, "num"]];
if (v.plat === "lim" && bpp < 0.04) {
  var alt = [[720, 60], [720, 30], [480, 30]].filter(function (a) { return br * 1000 / (W[a[0]] * a[0] * a[1]) >= 0.05; })[0];
  if (alt) r.push(["Sugerencia", "Con " + br + " kbps se verá mejor a " + alt[0] + "p y " + alt[1] + " FPS", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>De dónde salen las cifras</h2>
<p>Para YouTube se usa la tabla oficial de <strong>ajustes del codificador para emisiones en directo</strong> de la ayuda de YouTube (consultada en diciembre de 2026) para H.264: 4K a 42/50 Mbps (30/60 FPS), 1440p a 21/34 Mbps, 1080p a 14/17 Mbps, 720p a 8 Mbps y 480p a 4 Mbps. YouTube recomienda un audio de 128 kbps en estéreo.</p>
<p>Otras plataformas, como Twitch o Kick, ponen un <strong>bitrate máximo</strong> a la mayoría de canales. Si eliges esa opción, la calculadora no pasa de tu límite y te avisa si la imagen va a quedarse corta.</p>
<h2>Bits por píxel: la calidad que puedes esperar</h2>
<code class="formula">bits por píxel = bitrate ÷ (ancho × alto × FPS)</code>
<p>Indica cuántos bits le tocan a cada píxel de cada fotograma. Con H.264 y por encima de 0,07 la imagen suele verse limpia; entre 0,04 y 0,07 aguanta bien en charlas o juegos tranquilos, y por debajo aparecen bloques en cuanto hay movimiento. Es una orientación: el resultado real depende del contenido y del preajuste del codificador.</p>
<h2>Velocidad de subida y espacio</h2>
<p>La conexión tiene que subir el bitrate total con margen, porque la velocidad real varía. Se suma un 35 % (lo habitual es dejar entre un 25 y un 50 %). Si además grabas el directo con el mismo bitrate, cada hora ocupa bitrate total × 3600 ÷ 8 bytes.</p>
""",
        "faq": [
            ("¿Qué pasa si pongo más bitrate del que permite mi conexión?", "OBS empieza a perder fotogramas («frames perdidos por la red») y la emisión se corta o se ve a saltos. Haz un test de velocidad y deja al menos un 25 % de margen."),
            ("¿Es mejor 1080p a 30 FPS o 720p a 60 FPS?", "Con un bitrate limitado, en juegos rápidos suele verse mejor 720p a 60 FPS; en charlas, tutoriales o juegos lentos, 1080p a 30 FPS da más nitidez."),
            ("¿Y si uso HEVC o AV1?", "Son codificadores más eficientes: con el mismo bitrate dan más calidad, o la misma calidad con menos bitrate. Solo úsalos si tu plataforma los acepta en directo."),
        ],
        "relacionadas": ["ancho-banda-necesario", "tamano-archivo-video", "megabits-a-megabytes", "fps-a-milisegundos"],
    },
    {
        "slug": "calculadora-ipv6",
        "titulo": "Calculadora de subredes IPv6",
        "titulo_seo": "Calculadora IPv6: prefijo, rango, dirección expandida y subredes /64",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Escribe una dirección IPv6 con su prefijo y obtén la forma expandida y abreviada, la red, el rango de direcciones, cuántas hay y cuántas subredes /64 caben.",
        "palabras": ["calculadora ipv6", "subred ipv6", "prefijo ipv6", "ipv6 expandida", "rango ipv6", "ipv6 /64", "ipv6 /48"],
        "intro": "Escribe la dirección IPv6 y el prefijo (el número tras la barra). También puedes escribirlo junto: 2001:db8::1/48.",
        "campos": [
            {"id": "ip", "etiqueta": "Dirección IPv6", "tipo": "texto", "valor": "2001:db8:abcd:12::1/56", "ejemplo": "2001:db8::1/64"},
            {"id": "pre", "etiqueta": "Prefijo (si no lo has escrito con barra)", "valor": 64, "min": 0, "max": 128, "paso": 1, "unidad": "/"},
        ],
        "calculo": r"""
var s = String(v.ip).trim().toLowerCase(), pre = v.pre;
if (s.indexOf("/") >= 0) { var pp = s.split("/"); s = pp[0].trim(); pre = Number(pp[1]); }
s = s.replace(/^\[|\]$/g, "").split("%")[0];
if (!(pre >= 0 && pre <= 128 && Math.floor(pre) === pre)) return "El prefijo tiene que ser un número entero entre 0 y 128.";
var m4 = /(\d+\.\d+\.\d+\.\d+)$/.exec(s);
if (m4) { var o = m4[1].split(".").map(Number); if (o.some(function (x) { return x > 255; })) return "La parte IPv4 del final no es válida."; s = s.slice(0, -m4[1].length) + (o[0] * 256 + o[1]).toString(16) + ":" + (o[2] * 256 + o[3]).toString(16); }
var partes = s.split("::");
if (partes.length > 2) return "Solo puede haber un :: en una dirección IPv6.";
var lee = function (t) { return t ? t.split(":") : []; };
var a = lee(partes[0]), b = partes.length === 2 ? lee(partes[1]) : [];
var falta = 8 - a.length - b.length;
if (partes.length === 2 ? falta < 1 : falta !== 0) return "Una dirección IPv6 tiene 8 grupos de hasta 4 cifras hexadecimales (o menos con ::).";
var g = a.concat(Array(partes.length === 2 ? falta : 0).fill("0"), b);
for (var i = 0; i < 8; i++) if (!/^[0-9a-f]{1,4}$/.test(g[i])) return "El grupo «" + g[i] + "» no es válido: cada grupo tiene de 1 a 4 cifras hexadecimales (0-9, a-f).";
var n = g.map(function (x) { return parseInt(x, 16); });
var red = [], fin = [];
for (var j = 0; j < 8; j++) {
  var bits = Math.max(0, Math.min(16, pre - 16 * j)), mask = bits === 0 ? 0 : (0xffff << (16 - bits)) & 0xffff;
  red.push(n[j] & mask); fin.push((n[j] & mask) | (~mask & 0xffff));
}
var hex4 = function (x) { return ("000" + x.toString(16)).slice(-4); };
var exp = function (arr) { return arr.map(hex4).join(":"); };
var comp = function (arr) {
  var best = -1, bl = 0;
  for (var k = 0; k < 8; k++) { if (arr[k] !== 0) continue; var q = k; while (q < 8 && arr[q] === 0) q++; if (q - k > bl && q - k >= 2) { best = k; bl = q - k; } k = q; }
  var t = arr.map(function (x) { return x.toString(16); });
  if (best < 0) return t.join(":");
  return t.slice(0, best).join(":") + "::" + t.slice(best + bl).join(":");
};
var e = 128 - pre;
var cant = e <= 53 ? Math.pow(2, e).toLocaleString("es-ES") : "2^" + e + " (unos " + Math.pow(2, e).toExponential(2).replace(".", ",").replace("e+", " × 10^") + ")";
var tipo = n[0] === 0 && n.slice(1, 7).every(function (x) { return x === 0; }) && n[7] === 1 ? "Loopback (::1)" :
  n.every(function (x) { return x === 0; }) ? "Dirección sin especificar (::)" :
  n[0] === 0x2001 && n[1] === 0x0db8 ? "Documentación y ejemplos (2001:db8::/32)" :
  (n[0] & 0xffc0) === 0xfe80 ? "Enlace local (fe80::/10)" : (n[0] & 0xfe00) === 0xfc00 ? "Local única, privada (fc00::/7)" :
  (n[0] & 0xff00) === 0xff00 ? "Multidifusión (ff00::/8)" : (n[0] & 0xe000) === 0x2000 ? "Unidifusión global, pública (2000::/3)" : "Otro rango reservado";
var r = [["Red", comp(red) + "/" + pre, "texto"], ["Dirección abreviada", comp(n), "texto"], ["Dirección expandida", exp(n), "texto"],
  ["Primera dirección", exp(red), "texto"], ["Última dirección", exp(fin), "texto"], ["Direcciones en la subred", cant, "texto"], ["Tipo", tipo, "texto"]];
if (pre <= 64) r.push(["Subredes /64 que caben", 64 - pre <= 53 ? Math.pow(2, 64 - pre).toLocaleString("es-ES") : "2^" + (64 - pre), "texto"]);
else r.push(["Aviso", "Una subred más pequeña que /64 no funciona con la autoconfiguración SLAAC de los dispositivos.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se escribe una IPv6</h2>
<p>Una dirección IPv6 tiene 128 bits, escritos como 8 grupos de 4 cifras hexadecimales separados por dos puntos. Para acortarla se aplican dos reglas (RFC 5952):</p>
<ul>
<li>Se quitan los ceros a la izquierda de cada grupo: <code>0db8</code> → <code>db8</code>.</li>
<li>La secuencia más larga de grupos a cero se sustituye por <code>::</code>, solo una vez.</li>
</ul>
<p>Así, <code>2001:0db8:0000:0000:0000:0000:0000:0001</code> se escribe <code>2001:db8::1</code>.</p>
<h2>El prefijo y el rango</h2>
<p>El prefijo dice cuántos bits del principio son la red. La dirección de red se obtiene poniendo a cero el resto de bits, y la última, poniéndolos a uno. En IPv6 no hay dirección de broadcast: todas las direcciones del rango se pueden usar.</p>
<code class="formula">direcciones = 2^(128 − prefijo) · subredes /64 = 2^(64 − prefijo)</code>
<h2>Tamaños habituales</h2>
<ul>
<li><strong>/64</strong>: una red local. Es el tamaño estándar, el que necesitan los dispositivos para configurarse solos (SLAAC).</li>
<li><strong>/56</strong>: lo que suelen dar los operadores a una casa: 256 redes /64.</li>
<li><strong>/48</strong>: lo habitual para una empresa o sede: 65.536 redes /64.</li>
</ul>
""",
        "faq": [
            ("¿Por qué mi operador me da un /56 o un /64?", "Para que puedas tener una o varias redes en casa. Con un /64 solo tienes una red; con un /56 puedes crear 256, por ejemplo una para invitados o para domótica."),
            ("¿Las direcciones fe80:: salen a internet?", "No. Son de enlace local: todos los dispositivos con IPv6 tienen una y solo sirven dentro de la misma red. Las que salen a internet empiezan normalmente por 2 o 3."),
            ("¿Puedo escribir una IPv4 dentro de una IPv6?", "Sí, en la forma ::ffff:192.168.1.1. La calculadora convierte los cuatro números del final en los dos últimos grupos hexadecimales."),
        ],
        "relacionadas": ["calculadora-subredes-ip", "binario-decimal-hexadecimal", "latencia-distancia", "codificar-url"],
    },
    {
        "slug": "permisos-chmod",
        "titulo": "Calculadora de permisos chmod (Linux)",
        "titulo_seo": "Calculadora chmod: permisos 755, 644 y rwxr-xr-x explicados",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Convierte permisos de Linux entre número (755, 644) y letras (rwxr-xr-x), explica qué puede hacer el dueño, el grupo y los demás y te da el comando chmod.",
        "palabras": ["chmod", "calculadora chmod", "permisos linux", "chmod 755", "chmod 644", "rwxr-xr-x", "permisos unix octal", "chmod 777"],
        "intro": "Escribe los permisos como número (755, 0644, 4755) o como letras (rwxr-xr-x, como los muestra ls -l). Se detecta solo.",
        "campos": [
            {"id": "p", "etiqueta": "Permisos", "tipo": "texto", "valor": "755", "ejemplo": "rw-r--r--"},
            {"id": "f", "etiqueta": "Archivo o carpeta (para el comando)", "tipo": "texto", "valor": "script.sh", "ejemplo": "archivo.txt"},
        ],
        "calculo": r"""
var s = String(v.p).trim(), oct;
var L = ["---", "--x", "-w-", "-wx", "r--", "r-x", "rw-", "rwx"];
if (/^[0-7]{3,4}$/.test(s)) {
  oct = s.length === 3 ? "0" + s : s;
} else {
  var t = s.length === 10 ? s.slice(1) : s;
  if (!/^[r-][w-][xsS-][r-][w-][xsS-][r-][w-][xtT-]$/.test(t)) return "Escribe los permisos como 3 o 4 cifras del 0 al 7 (755) o como 9 letras del tipo rwxr-xr-x.";
  var esp = 0, d = "";
  for (var i = 0; i < 3; i++) {
    var c = t.substr(i * 3, 3), x = c[2], val = (c[0] === "r" ? 4 : 0) + (c[1] === "w" ? 2 : 0) + (/[xst]/.test(x) ? 1 : 0);
    if (/[sStT]/.test(x)) esp += [4, 2, 1][i];
    d += val;
  }
  oct = String(esp) + d;
}
var e = Number(oct[0]), u = oct.slice(1).split("").map(Number);
var sim = u.map(function (x) { return L[x]; });
if (e & 4) sim[0] = sim[0].slice(0, 2) + (u[0] & 1 ? "s" : "S");
if (e & 2) sim[1] = sim[1].slice(0, 2) + (u[1] & 1 ? "s" : "S");
if (e & 1) sim[2] = sim[2].slice(0, 2) + (u[2] & 1 ? "t" : "T");
var desc = function (x) { var a = []; if (x & 4) a.push("leer"); if (x & 2) a.push("escribir"); if (x & 1) a.push("ejecutar o entrar"); return a.length ? a.join(", ") : "nada"; };
var num = e ? oct : oct.slice(1), f = String(v.f || "").trim() || "archivo";
var r = [["Comando", "chmod " + num + " " + (/\s/.test(f) ? "\"" + f + "\"" : f), "texto"], ["En número (octal)", num, "texto"], ["En letras (como ls -l)", sim.join(""), "texto"],
  ["Dueño (u)", desc(u[0]), "texto"], ["Grupo (g)", desc(u[1]), "texto"], ["Otros (o)", desc(u[2]), "texto"],
  ["Forma simbólica", "u=" + L[u[0]].replace(/-/g, "") + ",g=" + L[u[1]].replace(/-/g, "") + ",o=" + L[u[2]].replace(/-/g, ""), "texto"]];
var esps = []; if (e & 4) esps.push("setuid (se ejecuta con los permisos del dueño)"); if (e & 2) esps.push("setgid (con los del grupo; en carpetas, los archivos nuevos heredan el grupo)"); if (e & 1) esps.push("sticky (en carpetas, solo el dueño de cada archivo puede borrarlo)");
if (esps.length) r.push(["Permisos especiales", esps.join("; "), "texto"]);
if (u[2] & 2) r.push(["Cuidado", "Cualquier usuario del sistema puede modificarlo. Casi nunca hace falta: en webs y servidores usa 755 o 644.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo funcionan los permisos</h2>
<p>En Linux, macOS y otros sistemas Unix cada archivo tiene permisos para tres tipos de usuario: el <strong>dueño</strong> (u), el <strong>grupo</strong> (g) y los <strong>demás</strong> (o). Para cada uno hay tres permisos, y cada permiso vale un número:</p>
<code class="formula">leer (r) = 4 · escribir (w) = 2 · ejecutar (x) = 1</code>
<p>Se suman los de cada tipo de usuario: rwx = 4 + 2 + 1 = 7, r-x = 4 + 1 = 5, rw- = 4 + 2 = 6. Así, <strong>755</strong> es rwxr-xr-x: el dueño lo hace todo y los demás pueden leer y ejecutar.</p>
<p>En las carpetas, «ejecutar» significa poder entrar en ellas y acceder a lo que contienen.</p>
<h2>Los más usados</h2>
<ul>
<li><strong>644</strong> (rw-r--r--): archivos normales y páginas web.</li>
<li><strong>755</strong> (rwxr-xr-x): carpetas y programas o scripts.</li>
<li><strong>600</strong> (rw-------): archivos privados, como claves SSH.</li>
<li><strong>777</strong> (rwxrwxrwx): todo para todos. Evítalo: cualquiera puede modificar el archivo.</li>
</ul>
<h2>La cuarta cifra</h2>
<p>Si se escriben 4 cifras, la primera son los permisos especiales: 4 = setuid, 2 = setgid y 1 = sticky. Por ejemplo, la carpeta /tmp tiene 1777. En las letras aparecen como s o t en lugar de la x (en mayúscula si la x no está).</p>
""",
        "faq": [
            ("¿Qué significa chmod 755?", "Que el dueño puede leer, escribir y ejecutar (7), y el grupo y los demás pueden leer y ejecutar (5 y 5). Es lo normal para carpetas y scripts."),
            ("¿Qué permisos pongo en WordPress?", "Lo habitual es 755 para las carpetas y 644 para los archivos, y 600 o 640 para wp-config.php."),
            ("¿Cómo cambio los permisos de una carpeta y todo su contenido?", "Con chmod -R, pero cuidado: aplicaría el mismo número a carpetas y archivos. Mejor usar find: find carpeta -type d -exec chmod 755 {} + y find carpeta -type f -exec chmod 644 {} +."),
        ],
        "relacionadas": ["binario-decimal-hexadecimal", "fortaleza-contrasena", "expresion-cron", "calculadora-subredes-ip"],
    },
    {
        "slug": "contraste-color-wcag",
        "titulo": "Contraste de colores WCAG (AA y AAA)",
        "titulo_seo": "Comprobar el contraste de colores WCAG: ratio y niveles AA y AAA",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la relación de contraste entre el color del texto y el del fondo y te dice si cumple las pautas de accesibilidad WCAG AA y AAA.",
        "palabras": ["contraste de color", "contraste wcag", "comprobar contraste", "contrast ratio", "accesibilidad colores", "wcag aa", "wcag aaa", "contraste texto fondo"],
        "intro": "Escribe los dos colores en hexadecimal (#333333, #fff) o en RGB (51, 51, 51). El orden da igual para el ratio, pero así ves cuál es el texto y cuál el fondo.",
        "campos": [
            {"id": "c1", "etiqueta": "Color del texto", "tipo": "texto", "valor": "#777777", "ejemplo": "#1a1a1a"},
            {"id": "c2", "etiqueta": "Color del fondo", "tipo": "texto", "valor": "#ffffff", "ejemplo": "#ffffff"},
        ],
        "calculo": r"""
var leer = function (s) {
  s = String(s || "").trim().toLowerCase();
  var m = s.match(/^#?([0-9a-f]{3}|[0-9a-f]{6})$/);
  if (m) { var h = m[1]; if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2]; return [0, 2, 4].map(function (i) { return parseInt(h.substr(i, 2), 16); }); }
  var n = s.replace(/^rgba?\(|\)$/g, "").split(/[\s,;]+/).filter(Boolean).map(Number);
  if (n.length >= 3 && n.slice(0, 3).every(function (x) { return x >= 0 && x <= 255 && Math.round(x) === x; })) return n.slice(0, 3);
  return null;
};
var a = leer(v.c1), b = leer(v.c2);
if (!a || !b) return "Escribe los dos colores en hexadecimal (#777777 o #777) o como tres números de 0 a 255 (119, 119, 119).";
var lum = function (c) {
  var l = c.map(function (x) { x = x / 255; return x <= 0.04045 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); });
  return 0.2126 * l[0] + 0.7152 * l[1] + 0.0722 * l[2];
};
var la = lum(a), lb = lum(b), ratio = (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05);
var ok = function (min) { return ratio >= min ? "Cumple" : "No cumple"; };
var hex = function (c) { return "#" + c.map(function (x) { return ("0" + x.toString(16)).slice(-2); }).join(""); };
return [["Relación de contraste", ratio.toFixed(2).replace(".", ",") + " : 1", "texto"],
  ["AA texto normal (4,5 : 1)", ok(4.5), "texto"], ["AA texto grande (3 : 1)", ok(3), "texto"],
  ["AAA texto normal (7 : 1)", ok(7), "texto"], ["AAA texto grande (4,5 : 1)", ok(4.5), "texto"],
  ["Iconos, bordes y controles (3 : 1)", ok(3), "texto"],
  ["Colores leídos", hex(a) + " sobre " + hex(b), "texto"],
  ["Luminancia relativa (texto / fondo)", la.toFixed(4).replace(".", ",") + " / " + lb.toFixed(4).replace(".", ","), "texto"]];
""",
        "explicacion": """
<h2>Qué mide el contraste</h2>
<p>Las pautas de accesibilidad WCAG (del W3C) piden que el texto se distinga bien del fondo para que lo puedan leer personas con baja visión o con la pantalla al sol. La medida es la <strong>relación de contraste</strong>, que va de 1 : 1 (el mismo color) a 21 : 1 (negro sobre blanco).</p>
<h2>La fórmula</h2>
<p>Primero se calcula la luminancia relativa de cada color. Cada componente R, G y B se pasa a un valor de 0 a 1 y se linealiza (si es ≤ 0,04045 se divide entre 12,92; si no, se aplica ((c + 0,055) ÷ 1,055)<sup>2,4</sup>). Después:</p>
<code class="formula">L = 0,2126 · R + 0,7152 · G + 0,0722 · B</code>
<code class="formula">contraste = (L más clara + 0,05) ÷ (L más oscura + 0,05)</code>
<p>El verde pesa mucho más que el azul porque el ojo es más sensible a él.</p>
<h2>Los niveles</h2>
<ul>
<li><strong>AA</strong> (el que exigen la mayoría de normas, como la de accesibilidad de las webs públicas): 4,5 : 1 para texto normal y 3 : 1 para texto grande.</li>
<li><strong>AAA</strong>: 7 : 1 para texto normal y 4,5 : 1 para texto grande.</li>
<li>Texto grande es el de al menos 18 puntos (24 px) o 14 puntos en negrita (unos 18,7 px).</li>
<li>Los iconos, bordes de campos y otros elementos gráficos necesarios necesitan 3 : 1.</li>
</ul>
<p>Ejemplo: el gris #777777 sobre blanco da 4,48 : 1, así que se queda justo por debajo del AA para texto normal. Con #767676 ya llega a 4,54 : 1.</p>
""",
        "faq": [
            ("¿El orden de los colores cambia el resultado?", "No. El ratio es el mismo si inviertes texto y fondo: siempre se divide la luminancia del más claro entre la del más oscuro."),
            ("¿Qué pasa con los colores con transparencia?", "La fórmula necesita el color final que se ve en pantalla. Si el texto es semitransparente, calcula antes el color resultante sobre el fondo y compáralo."),
            ("¿El logotipo tiene que cumplir el contraste?", "No. Las WCAG excluyen los logotipos y el texto decorativo o de elementos desactivados."),
        ],
        "relacionadas": ["ppi-pantalla", "binario-decimal-hexadecimal", "codificar-url", "validar-json"],
    },
    {
        "slug": "decodificar-jwt",
        "titulo": "Decodificar un token JWT",
        "titulo_seo": "Decodificar JWT online: cabecera, datos y fecha de caducidad",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Pega un token JWT y ve su cabecera, sus datos (claims) y si está caducado, con las fechas iat, nbf y exp en hora local. Todo se hace en tu navegador.",
        "palabras": ["decodificar jwt", "jwt decoder", "leer token jwt", "jwt online", "caducidad jwt", "exp jwt", "json web token", "ver datos jwt"],
        "intro": "Pega el token completo (las tres partes separadas por puntos). Se descodifica en tu navegador: el token no se envía a ningún sitio.",
        "campos": [
            {"id": "t", "etiqueta": "Token JWT", "tipo": "texto", "valor": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkFuYSBHYXJjw61hIiwiYWRtaW4iOnRydWUsImlhdCI6MTc2NzIyNTYwMCwiZXhwIjoxNzk4NzYxNjAwfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c", "ejemplo": "eyJhbGciOi..."},
        ],
        "calculo": r"""
var tok = String(v.t || "").trim().replace(/^Bearer\s+/i, "");
var p = tok.split(".");
if (p.length < 2 || !p[0] || !p[1]) return "Un JWT tiene tres partes separadas por puntos: cabecera.datos.firma.";
var ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
var dec = function (s) {
  s = s.replace(/-/g, "+").replace(/_/g, "/").replace(/=+$/, "");
  if (/[^A-Za-z0-9+\/]/.test(s) || s.length % 4 === 1) return null;
  var bytes = [], buf = 0, bits = 0;
  for (var i = 0; i < s.length; i++) { buf = (buf << 6) | ABC.indexOf(s[i]); bits += 6; if (bits >= 8) { bits -= 8; bytes.push((buf >> bits) & 255); } }
  var txt = "";
  for (var j = 0; j < bytes.length; j++) txt += "%" + ("0" + bytes[j].toString(16)).slice(-2);
  try { return JSON.parse(decodeURIComponent(txt)); } catch (e) { return null; }
};
var h = dec(p[0]), d = dec(p[1]);
if (!h || !d || typeof h !== "object" || typeof d !== "object") return "No se ha podido leer: la cabecera o los datos no son JSON en Base64URL. Revisa que el token esté completo.";
var fecha = function (x) { return typeof x === "number" ? new Date(x * 1000).toLocaleString("es-ES") : String(x); };
var r = [["Algoritmo (alg)", String(h.alg || "—") + (h.typ ? " · tipo " + h.typ : ""), "texto"]];
if (String(h.alg).toLowerCase() === "none") r.push(["Cuidado", "El token no lleva firma (alg: none). No debe aceptarse nunca en un servidor.", "texto"]);
var ahora = Date.now() / 1000;
if (typeof d.exp === "number") {
  var rest = d.exp - ahora, abs = Math.abs(rest);
  var dur = abs >= 86400 ? (abs / 86400).toFixed(1).replace(".", ",") + " días" : abs >= 3600 ? (abs / 3600).toFixed(1).replace(".", ",") + " horas" : Math.round(abs / 60) + " minutos";
  r.push(["Estado", rest > 0 ? "Vigente: caduca dentro de " + dur : "Caducado hace " + dur, "texto"], ["Caduca (exp)", fecha(d.exp), "texto"]);
} else r.push(["Estado", "No tiene fecha de caducidad (exp)", "texto"]);
if (d.iat !== undefined) r.push(["Emitido (iat)", fecha(d.iat), "texto"]);
if (d.nbf !== undefined) r.push(["Válido desde (nbf)", fecha(d.nbf) + (typeof d.nbf === "number" && d.nbf > ahora ? " (todavía no es válido)" : ""), "texto"]);
var nom = { iss: "Emisor (iss)", sub: "Sujeto (sub)", aud: "Destinatario (aud)", jti: "Identificador (jti)" };
for (var k in nom) if (d[k] !== undefined) r.push([nom[k], typeof d[k] === "object" ? JSON.stringify(d[k]) : String(d[k]), "texto"]);
r.push(["Cabecera completa", JSON.stringify(h), "texto"], ["Datos completos (payload)", JSON.stringify(d), "texto"],
  ["Firma", p[2] ? "Presente (" + p[2].length + " caracteres). Aquí no se verifica: hace falta la clave." : "Sin firma", "texto"]);
return r;
""",
        "explicacion": """
<h2>Qué es un JWT</h2>
<p>Un JSON Web Token (JWT, norma RFC 7519) es una forma de enviar datos firmados entre un servidor y una aplicación, muy usada para iniciar sesión en APIs. Tiene tres partes separadas por puntos:</p>
<code class="formula">cabecera . datos (payload) . firma</code>
<p>La cabecera y los datos son JSON codificado en <strong>Base64URL</strong> (Base64 con - y _ en lugar de + y /, y sin el relleno =). Por eso cualquiera puede leerlos: un JWT firmado <strong>no está cifrado</strong>.</p>
<h2>Los datos más habituales</h2>
<ul>
<li><strong>exp</strong>: fecha de caducidad, en segundos desde el 1 de enero de 1970 (hora Unix).</li>
<li><strong>iat</strong>: cuándo se emitió. <strong>nbf</strong>: desde cuándo es válido.</li>
<li><strong>iss</strong>, <strong>sub</strong> y <strong>aud</strong>: quién lo emite, para quién es y a qué servicio va dirigido.</li>
</ul>
<p>La calculadora pasa esas fechas a tu hora local y compara exp con la hora de tu dispositivo para decirte si sigue vigente.</p>
<h2>La firma</h2>
<p>La tercera parte es la firma (HMAC con una clave secreta en HS256, o una clave privada en RS256 y ES256). Sirve para que el servidor compruebe que nadie ha cambiado los datos. Esta herramienta no la verifica, porque para eso hace falta la clave.</p>
""",
        "faq": [
            ("¿Es seguro pegar mi token aquí?", "El token se descodifica en tu navegador y no se envía a ningún servidor. Aun así, un token vigente da acceso a tu cuenta mientras no caduque: no lo compartas con nadie."),
            ("¿Puedo cambiar los datos de un JWT?", "Puedes cambiarlos, pero la firma dejará de coincidir y un servidor bien configurado lo rechazará."),
            ("¿Por qué no veo la contraseña dentro?", "Porque no debe ir: los datos de un JWT los puede leer cualquiera. Solo deben llevar identificadores y permisos, nunca contraseñas ni datos sensibles."),
        ],
        "relacionadas": ["codificar-base64", "validar-json", "hash-sha256", "generador-uuid"],
    },
    {
        "slug": "probar-expresion-regular",
        "titulo": "Probar una expresión regular",
        "titulo_seo": "Probar expresiones regulares online (regex): coincidencias y grupos",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Prueba una expresión regular (regex) sobre un texto: cuántas coincidencias hay, dónde están, qué capturan los grupos y cómo queda al reemplazar.",
        "palabras": ["probar expresion regular", "regex tester", "probar regex", "expresiones regulares online", "regex javascript", "validar regex", "grupos de captura", "reemplazar regex"],
        "intro": "Escribe el patrón sin las barras, las banderas (g, i, m, s, u) y el texto. Si pones un reemplazo, verás el texto resultante (usa $1, $2… para los grupos).",
        "campos": [
            {"id": "re", "etiqueta": "Expresión regular", "tipo": "texto", "valor": "(\\d{2})/(\\d{2})/(\\d{4})", "ejemplo": "[a-z]+@[a-z]+\\.es"},
            {"id": "fl", "etiqueta": "Banderas", "tipo": "texto", "valor": "g", "ejemplo": "gi"},
            {"id": "tx", "etiqueta": "Texto de prueba", "tipo": "texto", "valor": "Llegó el 05/01/2027 y se fue el 12/02/2027.", "ejemplo": "Escribe aquí el texto"},
            {"id": "rp", "etiqueta": "Reemplazar por (opcional)", "tipo": "texto", "valor": "$3-$2-$1", "ejemplo": "$3-$2-$1"},
        ],
        "calculo": r"""
var pat = String(v.re || ""), fl = String(v.fl || "").replace(/\s/g, ""), tx = String(v.tx || "");
if (!pat) return "Escribe una expresión regular.";
if (/[^gimsuy]/.test(fl) || /(.).*\1/.test(fl)) return "Las banderas válidas son g, i, m, s, u e y, sin repetir.";
var re;
try { re = new RegExp(pat, fl.indexOf("g") < 0 ? fl + "g" : fl); } catch (e) { return "La expresión no es válida: " + e.message; }
var lista = [], m, n = 0, grupos = null;
while ((m = re.exec(tx)) !== null) {
  n++;
  if (n === 1) grupos = m;
  if (lista.length < 20) lista.push("«" + m[0] + "» (posición " + m.index + ")");
  if (m[0] === "") re.lastIndex++;
  if (n >= 1000) break;
  if (fl.indexOf("g") < 0) break;
}
var r = [["Coincidencias", n, "int"]];
if (n === 0) { r.push(["Resultado", "El patrón no encuentra nada en el texto", "texto"]); return r; }
r.push([fl.indexOf("g") < 0 ? "Primera coincidencia (sin g solo se busca una)" : "Coincidencias encontradas", lista.join(" · ") + (n > 20 ? " · …" : ""), "texto"]);
for (var i = 1; i < grupos.length && i <= 9; i++) r.push(["Grupo " + i + " (primera coincidencia)", grupos[i] === undefined ? "(no participa)" : "«" + grupos[i] + "»", "texto"]);
if (grupos.groups) for (var g in grupos.groups) r.push(["Grupo con nombre «" + g + "»", String(grupos.groups[g]), "texto"]);
if (String(v.rp || "") !== "") r.push(["Texto tras reemplazar", tx.replace(new RegExp(pat, fl), String(v.rp)), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se usa</h2>
<p>Una expresión regular es un patrón para buscar texto. Esta herramienta usa el motor de JavaScript de tu navegador, el mismo que usan las webs y Node.js. Escribe el patrón <strong>sin las barras</strong> del principio y del final: para <code>/\\d+/g</code> pon <code>\\d+</code> en el patrón y <code>g</code> en las banderas.</p>
<h2>Las banderas</h2>
<ul>
<li><strong>g</strong>: busca todas las coincidencias, no solo la primera.</li>
<li><strong>i</strong>: no distingue mayúsculas de minúsculas.</li>
<li><strong>m</strong>: ^ y $ marcan el principio y el final de cada línea.</li>
<li><strong>s</strong>: el punto también coincide con los saltos de línea.</li>
<li><strong>u</strong>: modo Unicode (para emojis y \\p{L}, que coincide con cualquier letra, con tildes incluidas).</li>
</ul>
<h2>Lo más usado</h2>
<ul>
<li><code>\\d</code> un dígito, <code>\\w</code> letra, número o guion bajo, <code>\\s</code> un espacio, <code>.</code> cualquier carácter.</li>
<li><code>+</code> una o más veces, <code>*</code> cero o más, <code>?</code> opcional, <code>{2,4}</code> de 2 a 4 veces.</li>
<li><code>[aeiou]</code> uno de esos caracteres, <code>[^0-9]</code> cualquiera menos un dígito.</li>
<li><code>( )</code> grupo de captura, que en el reemplazo se usa como $1, $2…; <code>(?&lt;año&gt;\\d{4})</code> grupo con nombre.</li>
</ul>
<p>Ejemplo: <code>(\\d{2})/(\\d{2})/(\\d{4})</code> encuentra fechas como 05/01/2027 y, con el reemplazo <code>$3-$2-$1</code>, las pasa a 2027-01-05.</p>
""",
        "faq": [
            ("¿Por qué \\w no encuentra las palabras con tilde?", "Porque en JavaScript \\w solo incluye letras sin tilde del alfabeto inglés. Para cualquier letra usa \\p{L} con la bandera u, o una clase como [a-záéíóúüñ]."),
            ("¿Sirve para Python, PHP o Java?", "La sintaxis básica es casi la misma, pero hay diferencias en detalles como los grupos con nombre o las búsquedas hacia atrás. Lo que funciona aquí funciona igual en JavaScript."),
            ("¿Cómo busco un punto o un paréntesis literal?", "Escápalo con una barra invertida: \\. busca un punto y \\( un paréntesis."),
        ],
        "relacionadas": ["validar-json", "codificar-url", "expresion-cron", "codificar-base64"],
    },
    {
        "slug": "peso-imagen-web",
        "titulo": "Cuánto pesa una imagen según el formato (JPG, PNG, WebP, AVIF)",
        "titulo_seo": "Peso de una imagen: KB en JPG, PNG, WebP y AVIF según la resolución",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Estima cuántos KB o MB ocupa una imagen según sus píxeles y el formato (JPG, PNG, WebP o AVIF), y cuánto ahorras al pasarla a un formato moderno.",
        "palabras": ["peso imagen", "cuanto pesa una imagen", "tamaño imagen kb", "jpg vs webp", "avif vs webp", "optimizar imagenes web", "peso foto mb", "tamaño archivo imagen"],
        "intro": "Pon el ancho y el alto en píxeles, el tipo de imagen y la calidad. El peso real depende del contenido de cada imagen: esto es una estimación con valores típicos.",
        "campos": [
            {"id": "w", "etiqueta": "Ancho", "valor": 1920, "min": 1, "paso": 1, "unidad": "px"},
            {"id": "h", "etiqueta": "Alto", "valor": 1080, "min": 1, "paso": 1, "unidad": "px"},
            {"id": "tipo", "etiqueta": "Tipo de imagen", "tipo": "opciones", "valor": "foto",
             "opciones": [("foto", "Fotografía"), ("grafico", "Captura, logotipo o ilustración plana")]},
            {"id": "q", "etiqueta": "Calidad de compresión", "tipo": "opciones", "valor": "media",
             "opciones": [("alta", "Alta (calidad 90)"), ("media", "Media (calidad 75-80, la normal en webs)"), ("baja", "Baja (calidad 60)")]},
        ],
        "calculo": r"""
var w = Number(v.w), h = Number(v.h);
if (!(w > 0 && h > 0)) return "Escribe el ancho y el alto en píxeles.";
var px = w * h, foto = v.tipo === "foto";
var bppJ = (foto ? { alta: 2.4, media: 1.2, baja: 0.7 } : { alta: 1.5, media: 0.9, baja: 0.6 })[v.q] || 1.2;
var bppP = foto ? 12 : 1.5;
var kb = function (bpp) { return px * bpp / 8 / 1024; };
var f = function (k) { return k >= 1024 ? (k / 1024).toFixed(2).replace(".", ",") + " MB" : Math.round(k).toLocaleString("es-ES") + " KB"; };
var j = kb(bppJ), wb = j * 0.7, av = j * 0.5, pn = kb(bppP);
var r = [["Megapíxeles", px / 1e6, "num"],
  ["JPG", f(j), "texto"], ["WebP", f(wb) + " (unos " + Math.round(100 - wb / j * 100) + " % menos que JPG)", "texto"],
  ["AVIF", f(av) + " (unos " + Math.round(100 - av / j * 100) + " % menos que JPG)", "texto"],
  ["PNG (sin pérdida)", f(pn), "texto"], ["Sin comprimir (24 bits)", f(px * 3 / 1024), "texto"]];
r.push(["Consejo", foto ? (w > 2560 ? "Para una web rara vez hace falta más de 2560 px de ancho: reducirla ahorra más que cambiar de formato." : "Para fotos usa WebP o AVIF; PNG multiplica el peso sin mejorar lo que se ve.")
  : "Para capturas y logotipos usa PNG o WebP sin pérdida (o SVG si es un dibujo vectorial): JPG emborrona los bordes del texto.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se estima</h2>
<p>El peso de una imagen depende del número de píxeles y de cuántos bits necesita cada píxel después de comprimir (bits por píxel, bpp):</p>
<code class="formula">peso (bytes) = ancho × alto × bpp ÷ 8</code>
<p>Sin comprimir, cada píxel en color ocupa 24 bits (3 bytes): una imagen Full HD (1920 × 1080) pesaría unos 6 MB. Los formatos la comprimen mucho más. La calculadora usa valores típicos:</p>
<ul>
<li><strong>Fotos en JPG</strong>: unos 2,4 bpp a calidad alta, 1,2 a calidad media y 0,7 a calidad baja.</li>
<li><strong>WebP</strong>: alrededor de un 30 % menos que JPG con la misma calidad visible.</li>
<li><strong>AVIF</strong>: alrededor de un 50 % menos que JPG.</li>
<li><strong>PNG</strong>: no pierde calidad, pero con fotos ronda los 12 bpp; con capturas y logotipos, de colores planos, se queda en torno a 1,5 bpp.</li>
</ul>
<h2>Ejemplo</h2>
<p>Una foto de 1920 × 1080 (2,07 megapíxeles) a calidad media: 2 073 600 × 1,2 ÷ 8 = 311 040 bytes, unos 304 KB en JPG, 213 KB en WebP y 152 KB en AVIF.</p>
<p>Una foto con mucho detalle (hojas, arena, ruido de ISO alto) puede pesar el doble; un cielo liso o un fondo desenfocado, la mitad.</p>
""",
        "faq": [
            ("¿Qué formato uso en mi web?", "Para fotos, WebP o AVIF, que hoy funcionan en todos los navegadores actuales. Para logotipos e iconos, SVG si es posible, o PNG/WebP sin pérdida."),
            ("¿Cuánto debería pesar una imagen en una web?", "Como referencia, la imagen principal de una página por debajo de 200 KB y las de contenido por debajo de 100 KB. Ajusta el ancho al tamaño en que se muestra."),
            ("¿Por qué mi PNG pesa tanto?", "Porque PNG guarda cada píxel sin pérdida, y en una foto casi todos son distintos. Para fotos es mucho mejor un formato con pérdida."),
        ],
        "relacionadas": ["pixeles-a-centimetros", "espacio-fotos-movil", "trafico-web-hosting", "ppi-pantalla"],
    },
    {
        "slug": "tiempo-render-video",
        "titulo": "Calculadora de tiempo de render de un vídeo",
        "titulo_seo": "¿Cuánto tarda en exportarse un vídeo? Tiempo de render según resolución y fps",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto tardará en exportarse un vídeo según su duración, los fotogramas por segundo, la resolución y la velocidad de render de tu ordenador.",
        "palabras": ["tiempo de render video", "cuanto tarda en exportar un video", "tiempo exportacion premiere", "render 4k tiempo", "fps de render", "tiempo renderizado davinci"],
        "intro": "Pon la duración del vídeo y sus fotogramas por segundo. La velocidad de render es los fotogramas por segundo que procesa tu ordenador al exportar en 1080p: la mayoría de editores la muestran en la barra de progreso, o puedes medirla con un trozo corto.",
        "campos": [
            {"id": "dur", "etiqueta": "Duración del vídeo", "valor": 10, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "fps", "etiqueta": "Fotogramas por segundo del vídeo", "tipo": "opciones", "valor": "30",
             "opciones": [("24", "24 fps"), ("25", "25 fps"), ("30", "30 fps"), ("50", "50 fps"), ("60", "60 fps"), ("120", "120 fps")]},
            {"id": "vel", "etiqueta": "Velocidad de render en 1080p", "valor": 60, "paso": "any", "min": 0, "unidad": "fps"},
            {"id": "res", "etiqueta": "Resolución de exportación", "tipo": "opciones", "valor": "4",
             "opciones": [("0.4444", "720p (1280×720)"), ("1", "1080p (1920×1080)"), ("1.7778", "1440p (2560×1440)"), ("4", "4K (3840×2160)"), ("16", "8K (7680×4320)")]},
            {"id": "pas", "etiqueta": "Pasadas de codificación", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Una pasada (VBR 1 pasada, CBR)"), ("2", "Dos pasadas (VBR 2 pasadas)")]},
        ],
        "calculo": r"""
if (!(v.dur > 0)) return "Pon la duración del vídeo en minutos.";
if (!(v.vel > 0)) return "Pon la velocidad de render en fotogramas por segundo.";
var fr = v.dur * 60 * Number(v.fps), ve = v.vel / Number(v.res), s = fr / ve * Number(v.pas);
var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), ss = Math.round(s % 60);
if (ss == 60) { ss = 0; m++; } if (m == 60) { m = 0; h++; }
return [["Tiempo de exportación", (h ? h + " h " : "") + m + " min " + ss + " s", "texto"],
        ["Tiempo en minutos", s / 60, "num"], ["Fotogramas a renderizar", fr, "int"],
        ["Velocidad efectiva a esa resolución (fps)", ve, "num"],
        ["Veces la duración del vídeo", s / (v.dur * 60), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un vídeo es una serie de fotogramas: 10 minutos a 30 fps son 18.000. El tiempo de exportación es el número de fotogramas dividido por los que tu ordenador procesa cada segundo. Como el trabajo crece con los píxeles de cada fotograma, la velocidad medida en 1080p se divide por el factor de la resolución (4K tiene 4 veces los píxeles de 1080p):</p>
<code class="formula">tiempo = duración · fps / (velocidad en 1080p / factor de resolución) · pasadas</code>
<h2>Ejemplo</h2>
<p>Un vídeo de 10 minutos a 30 fps son 18.000 fotogramas. Si tu equipo renderiza 60 fps en 1080p, en 4K irá a unos 15 fps: 18.000 / 15 = 1.200 s, <strong>20 minutos</strong>. Con codificación de dos pasadas, unos 40.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: los efectos, la corrección de color, la estabilización o los subtítulos animados ralentizan los tramos donde están, y la aceleración por GPU (NVENC, Quick Sync, Apple Silicon) puede hacer que el codificador escale mejor que los píxeles. Mide la velocidad con un fragmento representativo de tu proyecto.</p>
""",
        "faq": [
            ("¿Cómo mido la velocidad de render?", "Exporta 30 segundos del proyecto en 1080p y cronométralo. Divide los fotogramas (30 s × fps) entre los segundos que ha tardado."),
            ("¿Por qué tarda más que la duración del vídeo?", "Porque cada fotograma se decodifica, se le aplican los efectos y se vuelve a comprimir. Si tu equipo va a menos fps que el vídeo, la exportación dura más que el propio vídeo."),
            ("¿Merece la pena exportar en dos pasadas?", "Da algo más de calidad con el mismo tamaño de archivo, pero tarda casi el doble. Para subir a YouTube o redes basta una pasada con buen bitrate."),
        ],
        "relacionadas": ["bitrate-streaming-obs", "fps-a-milisegundos", "tiempo-transferencia-usb"],
    },
    {
        "slug": "calculadora-cidr-rangos",
        "titulo": "Calculadora VLSM: dividir una red en subredes CIDR de distinto tamaño",
        "titulo_seo": "Calculadora VLSM: subredes CIDR según los hosts de cada una",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Divide un rango de IP en subredes CIDR de distintos tamaños (VLSM) según los equipos que necesita cada una: prefijo, rango útil y broadcast.",
        "palabras": ["calculadora vlsm", "dividir red en subredes", "subnetting vlsm", "subredes cidr distintos tamaños", "calcular subredes por hosts", "vlsm ejercicios"],
        "intro": "Escribe la red que quieres repartir (por ejemplo 192.168.1.0/24) y, separados por comas, cuántos equipos necesita cada subred. Las subredes se asignan de mayor a menor, como se hace en VLSM.",
        "campos": [
            {"id": "red", "etiqueta": "Red a dividir", "tipo": "texto", "valor": "192.168.1.0/24", "ejemplo": "10.0.0.0/16"},
            {"id": "hs", "etiqueta": "Equipos de cada subred", "tipo": "texto", "valor": "100, 50, 20, 10", "ejemplo": "100, 50, 20, 10"},
        ],
        "calculo": r"""
var m = String(v.red).trim().match(/^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})\s*\/\s*(\d{1,2})$/);
if (!m) return "Escribe la red con su prefijo, por ejemplo 192.168.1.0/24.";
var o = [1, 2, 3, 4].map(function (k) { return Number(m[k]); }), pre = Number(m[5]);
if (o.some(function (x) { return x > 255; }) || pre > 30) return "La IP o el prefijo no son válidos (prefijo de 0 a 30).";
var hs = String(v.hs).split(/[,;\s]+/).filter(function (x) { return x !== ""; }).map(Number);
if (!hs.length || hs.some(function (x) { return !(x >= 1) || Math.floor(x) != x; })) return "Escribe cuántos equipos necesita cada subred, con números enteros separados por comas.";
var tam = Math.pow(2, 32 - pre), base = (o[0] * 16777216 + o[1] * 65536 + o[2] * 256 + o[3]);
base = base - (base % tam);
function ip(n) { return [Math.floor(n / 16777216) % 256, Math.floor(n / 65536) % 256, Math.floor(n / 256) % 256, n % 256].join("."); }
var orden = hs.map(function (h, i) { return [h, i]; }).sort(function (a, b) { return b[0] - a[0]; });
var pos = base, res = [], usado = 0;
for (var k = 0; k < orden.length; k++) {
  var h = orden[k][0], bits = Math.max(2, Math.ceil(Math.log2(h + 2))), t = Math.pow(2, bits);
  if (pos + t > base + tam) return "No caben: la subred para " + h + " equipos necesita " + t + " direcciones y ya no quedan suficientes en " + ip(base) + "/" + pre + ".";
  res.push(["Subred para " + h + " equipos", ip(pos) + "/" + (32 - bits) + " · útiles " + ip(pos + 1) + " – " + ip(pos + t - 2) + " (" + (t - 2) + ") · broadcast " + ip(pos + t - 1), "texto"]);
  pos += t; usado += t;
}
res.push(["Direcciones usadas", usado + " de " + tam + " (" + (usado / tam * 100).toFixed(1).replace(".", ",") + " %)", "texto"]);
res.push(["Espacio libre", tam - usado > 0 ? ip(pos) + " – " + ip(base + tam - 1) + " (" + (tam - usado) + " direcciones)" : "Ninguno", "texto"]);
return res;
""",
        "explicacion": """
<h2>Qué es VLSM</h2>
<p>VLSM (máscaras de subred de longitud variable) consiste en dar a cada subred solo el tamaño que necesita, en vez de partir la red en trozos iguales. Así no se desperdician direcciones.</p>
<h2>Cómo se calcula</h2>
<p>Cada subred necesita los equipos más 2 direcciones (la de red y la de broadcast), redondeado a la potencia de 2 siguiente. El prefijo es 32 menos el exponente:</p>
<code class="formula">tamaño = 2<sup>b</sup> ≥ equipos + 2 &nbsp;&nbsp; prefijo = 32 − b</code>
<p>Las subredes se colocan de la mayor a la menor, una detrás de otra, para que todas queden alineadas en su límite.</p>
<h2>Ejemplo</h2>
<p>En 192.168.1.0/24 con 100, 50, 20 y 10 equipos: 100 + 2 → 128 direcciones (/25, de .0 a .127); 50 + 2 → 64 (/26, de .128 a .191); 20 + 2 → 32 (/27, de .192 a .223); 10 + 2 → 16 (/28, de .224 a .239). Quedan libres 16 direcciones, de .240 a .255.</p>
""",
        "faq": [
            ("¿Por qué se suman 2 a los equipos?", "Porque la primera dirección de cada subred identifica la red y la última es el broadcast: ninguna de las dos se puede dar a un equipo."),
            ("¿Cuento el router como un equipo?", "Sí. La puerta de enlace ocupa una dirección útil de la subred, igual que impresoras, puntos de acceso o cámaras."),
            ("¿Por qué se ordenan de mayor a menor?", "Para que cada subred empiece en un múltiplo de su tamaño. Si se pusiera antes una pequeña, la grande tendría que saltar hasta el siguiente límite y se perderían direcciones."),
        ],
        "relacionadas": ["calculadora-subredes-ip", "calculadora-ipv6", "ancho-banda-necesario"],
    },
    {
        "slug": "coste-electrico-servidor",
        "titulo": "Calculadora del consumo y coste de luz de un servidor casero o NAS",
        "titulo_seo": "¿Cuánto gasta de luz un NAS o servidor casero al año?",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y el coste de luz al mes y al año de un servidor casero, un NAS o un miniPC encendido todo el día, con su consumo en reposo y en carga.",
        "palabras": ["consumo nas al año", "cuanto gasta un servidor casero", "coste luz servidor 24 horas", "consumo homelab", "nas consumo electrico", "gasto electrico raspberry pi"],
        "intro": "Pon lo que consume el equipo en reposo y trabajando (lo ves con un enchufe medidor o en la ficha técnica), cuántas horas al día está encendido y cuántas de ellas trabaja de verdad. El precio del kWh lo encuentras en tu factura.",
        "campos": [
            {"id": "wr", "etiqueta": "Consumo en reposo", "valor": 30, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "wc", "etiqueta": "Consumo con carga", "valor": 60, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "he", "etiqueta": "Horas encendido al día", "valor": 24, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "hc", "etiqueta": "Horas con carga al día", "valor": 2, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (isNaN(v.wr) || v.wr < 0 || isNaN(v.wc) || v.wc < 0) return "Pon el consumo en vatios en reposo y con carga.";
if (!(v.he > 0) || v.he > 24) return "Pon las horas que está encendido al día (de 0 a 24).";
if (isNaN(v.hc) || v.hc < 0 || v.hc > v.he) return "Las horas con carga no pueden ser más que las horas encendido.";
if (isNaN(v.p) || v.p < 0) return "Pon el precio del kWh de tu factura.";
var wh = v.wr * (v.he - v.hc) + v.wc * v.hc, kwh = wh * 365 / 1000;
return [["Coste al año", kwh * v.p, "eur"], ["Coste al mes", kwh * v.p / 12, "eur"],
        ["Consumo al año (kWh)", kwh, "num"], ["Consumo al día (kWh)", wh / 1000, "num"],
        ["Consumo medio (W)", wh / 24, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman los vatios-hora de cada día (las horas en reposo por su consumo más las horas con carga por el suyo), se pasan a kWh y se multiplican por 365 días y por el precio de la luz:</p>
<code class="formula">kWh/año = [W reposo · (h encendido − h carga) + W carga · h carga] · 365 / 1000<br>coste = kWh/año · precio del kWh</code>
<h2>Ejemplo</h2>
<p>Un NAS que gasta 30 W en reposo y 60 W durante 2 horas al día: 30 · 22 + 60 · 2 = 780 Wh al día, 284,7 kWh al año. A 0,15 €/kWh son <strong>42,71 € al año</strong>, unos 3,56 € al mes.</p>
<h2>Cómo reducirlo</h2>
<ul>
<li>Deja que los discos duros entren en reposo cuando no se usan: cada disco de 3,5" gasta de 5 a 8 W girando.</li>
<li>Un miniPC o una Raspberry Pi gasta de 3 a 15 W, frente a los 50-100 W de un ordenador de sobremesa reciclado.</li>
<li>Si no lo necesitas de noche, programa el apagado y el encendido automático.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto consume un NAS de dos bahías?", "Entre 10 y 25 W con los discos girando y menos de 10 W con los discos en reposo, según el modelo y los discos."),
            ("¿Qué precio de la luz pongo?", "El término de energía de tu factura, con impuestos, dividido entre los kWh. Si tienes discriminación horaria y el servidor está siempre encendido, usa una media de los tres periodos."),
            ("¿La fuente de alimentación influye?", "Sí. Una fuente sobredimensionada trabaja con poca carga y rinde peor. Mide el consumo en el enchufe, que ya incluye esas pérdidas."),
        ],
        "relacionadas": ["consumo-ordenador", "autonomia-sai", "raid-capacidad", "consumo-electrico"],
    },
    {
        "slug": "edpi-sensibilidad-raton",
        "titulo": "Calculadora de eDPI y sensibilidad del ratón entre juegos",
        "titulo_seo": "Calculadora de eDPI y cm/360: pasar la sensibilidad de CS2 a Valorant y Overwatch",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula tu eDPI, los centímetros que mueves el ratón para girar 360° y la sensibilidad equivalente en CS2, Apex, Valorant, Overwatch 2 y Call of Duty.",
        "palabras": ["calculadora edpi", "cm/360", "pasar sensibilidad cs2 a valorant", "sensibilidad valorant overwatch", "convertir sensibilidad raton", "dpi y sensibilidad"],
        "intro": "Pon los DPI de tu ratón, el juego en el que juegas y la sensibilidad que usas en él. Verás tu eDPI, los centímetros de alfombrilla para dar una vuelta completa y la sensibilidad que tienes que poner en los otros juegos para que se sienta igual.",
        "campos": [
            {"id": "dpi", "etiqueta": "DPI del ratón", "valor": 800, "paso": 1, "min": 1, "unidad": "DPI"},
            {"id": "juego", "etiqueta": "Juego en el que tienes esa sensibilidad", "tipo": "opciones", "valor": "cs",
             "opciones": [("cs", "CS2, CS:GO, Apex Legends o TF2"), ("val", "Valorant"), ("ow", "Overwatch 2 o Call of Duty")]},
            {"id": "s", "etiqueta": "Sensibilidad en el juego", "valor": 1.5, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.dpi > 0)) return "Pon los DPI de tu ratón.";
if (!(v.s > 0)) return "Pon la sensibilidad que usas en el juego.";
var yaw = {cs: 0.022, val: 0.07, ow: 0.0066}[v.juego];
if (!yaw) return "Elige el juego.";
var grados = yaw * v.s * v.dpi, cm = 360 / grados * 2.54;
return [["Centímetros para girar 360°", cm, "num"], ["eDPI", v.dpi * v.s, "num"],
        ["Sensibilidad en CS2, Apex o TF2", v.s * yaw / 0.022, "num"],
        ["Sensibilidad en Valorant", v.s * yaw / 0.07, "num"],
        ["Sensibilidad en Overwatch 2 o Call of Duty", v.s * yaw / 0.0066, "num"]];
""",
        "explicacion": """
<h2>Qué es el eDPI</h2>
<p>El eDPI (DPI efectivos) es el producto de los DPI del ratón por la sensibilidad del juego. Sirve para comparar la sensibilidad de dos jugadores del mismo juego aunque usen DPI distintos: 400 DPI con sensibilidad 2 y 800 DPI con sensibilidad 1 dan el mismo eDPI, 800.</p>
<h2>Cómo se pasa de un juego a otro</h2>
<p>Cada juego gira la cámara un número fijo de grados por cada punto que lee del ratón y por cada unidad de sensibilidad. CS2, Apex y TF2 usan 0,022°; Valorant, 0,07°; Overwatch 2 y Call of Duty (desde Modern Warfare de 2019), 0,0066°. Para que se sienta igual, los grados por cuenta tienen que ser los mismos:</p>
<code class="formula">sensibilidad nueva = sensibilidad · grados del juego de origen / grados del juego de destino<br>cm/360 = 360 / (grados · sensibilidad · DPI) · 2,54</code>
<h2>Ejemplo</h2>
<p>Con 800 DPI y sensibilidad 1,5 en CS2: eDPI 1.200 y 360 / (0,022 · 1,5 · 800) = 13,64 pulgadas, <strong>34,64 cm</strong> por vuelta. En Valorant sería 1,5 · 0,022 / 0,07 = 0,471 y en Overwatch 2, 1,5 · 0,022 / 0,0066 = 5.</p>
""",
        "faq": [
            ("¿Qué sensibilidad usan los profesionales?", "En CS2 la mayoría juega entre 25 y 50 cm por vuelta (un eDPI de 700 a 1.100 aproximadamente). En Valorant el eDPI habitual va de 200 a 400. Es una referencia: lo importante es que puedas apuntar con precisión y girar con comodidad."),
            ("¿Es mejor subir los DPI y bajar la sensibilidad?", "El giro es el mismo si el eDPI es el mismo. Unos DPI algo más altos (800 o 1.600) dan movimientos más suaves en sensibilidades bajas, pero lo que cuenta para apuntar son los cm/360."),
            ("¿Afecta la aceleración del ratón?", "Sí. Este cálculo supone la entrada en bruto (raw input) y sin aceleración, tanto en el juego como en Windows."),
        ],
        "relacionadas": ["fps-a-milisegundos", "ppi-pantalla", "latencia-distancia"],
    },
    {
        "slug": "codificar-html-entidades",
        "titulo": "Codificar y descodificar entidades HTML",
        "titulo_seo": "Escapar HTML online: convertir < > & y tildes en entidades y al revés",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Escapa un texto para meterlo en HTML (&lt;, &gt;, &amp;, &quot;) o convierte las entidades HTML, con nombre o numéricas, en texto normal.",
        "palabras": ["entidades html", "escapar html", "html encode", "html decode", "convertir caracteres especiales html", "codigo html tildes"],
        "intro": "Pega el texto y elige si quieres codificarlo (pasar los caracteres especiales a entidades) o descodificarlo (pasar las entidades a caracteres).",
        "campos": [
            {"id": "t", "etiqueta": "Texto", "tipo": "texto", "valor": "<p>Año & \"café\"</p>", "ejemplo": "<p>Año & \"café\"</p>"},
            {"id": "modo", "etiqueta": "Qué quieres hacer", "tipo": "opciones", "valor": "cod",
             "opciones": [("cod", "Codificar solo < > & \" '"), ("todo", "Codificar también tildes, ñ y símbolos"), ("dec", "Descodificar entidades a texto")]},
        ],
        "calculo": r"""
var t = String(v.t);
if (t === "") return "Escribe o pega un texto.";
var nombres = {amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: "\u00a0", copy: "©", reg: "®", trade: "™", euro: "€",
  aacute: "á", eacute: "é", iacute: "í", oacute: "ó", uacute: "ú", Aacute: "Á", Eacute: "É", Iacute: "Í", Oacute: "Ó", Uacute: "Ú",
  ntilde: "ñ", Ntilde: "Ñ", uuml: "ü", Uuml: "Ü", iexcl: "¡", iquest: "¿", ordf: "ª", ordm: "º", deg: "°", middot: "·",
  laquo: "«", raquo: "»", hellip: "…", mdash: "—", ndash: "–", ccedil: "ç", Ccedil: "Ç", agrave: "à", egrave: "è", ograve: "ò"};
var r, n = 0;
if (v.modo === "dec") {
  r = t.replace(/&(#x[0-9a-fA-F]+|#[0-9]+|[A-Za-z]+);/g, function (m, e) {
    var c;
    if (e.charAt(0) === "#") {
      var cp = e.charAt(1) === "x" || e.charAt(1) === "X" ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10);
      c = cp >= 0 && cp <= 0x10FFFF ? String.fromCodePoint(cp) : m;
    } else c = nombres.hasOwnProperty(e) ? nombres[e] : m;
    if (c !== m) n++;
    return c;
  });
  return [["Texto descodificado", r, "texto"], ["Entidades convertidas", n, "int"]];
}
var base = {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"};
r = Array.from(t).map(function (c) {
  if (base[c]) { n++; return base[c]; }
  var cp = c.codePointAt(0);
  if (v.modo === "todo" && cp > 126) { n++; return "&#" + cp + ";"; }
  return c;
}).join("");
return [["Texto codificado", r, "texto"], ["Caracteres convertidos", n, "int"]];
""",
        "explicacion": """
<h2>Para qué sirven las entidades HTML</h2>
<p>En HTML, los signos <code>&lt;</code>, <code>&gt;</code> y <code>&amp;</code> tienen un significado especial: abren etiquetas y entidades. Si quieres que se vean como texto, hay que escribirlos como entidades. Lo mismo pasa con las comillas dentro de un atributo.</p>
<h2>Qué hace cada opción</h2>
<ul>
<li><strong>Codificar solo lo imprescindible</strong>: cambia &amp; por <code>&amp;amp;</code>, &lt; por <code>&amp;lt;</code>, &gt; por <code>&amp;gt;</code>, las comillas dobles por <code>&amp;quot;</code> y el apóstrofo por <code>&amp;#39;</code>. Es lo que necesitas para mostrar código en una página o evitar que un texto rompa el HTML.</li>
<li><strong>Codificar también tildes y símbolos</strong>: además, pasa cualquier carácter que no sea ASCII a su entidad numérica (la «ñ» queda <code>&amp;#241;</code>). Solo hace falta si el archivo no se guarda en UTF-8.</li>
<li><strong>Descodificar</strong>: convierte las entidades numéricas (<code>&amp;#241;</code>, <code>&amp;#xF1;</code>) y las de nombre más usadas (<code>&amp;ntilde;</code>, <code>&amp;euro;</code>, <code>&amp;nbsp;</code>…) en el carácter que representan.</li>
</ul>
<h2>Ejemplo</h2>
<p><code>&lt;p&gt;Año &amp; "café"&lt;/p&gt;</code> codificado queda <code>&amp;lt;p&amp;gt;Año &amp;amp; &amp;quot;café&amp;quot;&amp;lt;/p&amp;gt;</code>: 7 caracteres convertidos.</p>
""",
        "faq": [
            ("¿Escapar HTML protege contra XSS?", "Escapar los cinco caracteres especiales es la defensa básica al meter texto del usuario dentro del contenido de una etiqueta o de un atributo entre comillas. En otros sitios (dentro de un script, de una URL o de un estilo) hacen falta otras codificaciones."),
            ("¿Tengo que escribir las tildes como entidades?", "No, si la página se guarda y se sirve en UTF-8, que es lo normal hoy. Las entidades para tildes solo hacen falta con codificaciones antiguas."),
            ("¿Qué es &nbsp;?", "Un espacio que no permite partir la línea en ese punto. Al descodificarlo se convierte en ese espacio especial, que se ve igual que uno normal."),
        ],
        "relacionadas": ["codificar-url", "codificar-base64", "validar-json"],
    },
    {
        "slug": "convertir-formato-texto",
        "titulo": "Convertir texto a mayúsculas, minúsculas, camelCase o snake_case",
        "titulo_seo": "Convertir texto a mayúsculas, minúsculas, camelCase, snake_case y kebab-case",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Pasa un texto a mayúsculas, minúsculas, tipo título, tipo oración, camelCase, PascalCase, snake_case, kebab-case o CONSTANTE de golpe.",
        "palabras": ["convertir mayusculas minusculas", "camelcase", "snake case", "kebab case", "pasar texto a mayusculas", "tipo titulo"],
        "intro": "Escribe o pega el texto. Verás a la vez todas las formas de escribirlo, para copiar la que necesites.",
        "campos": [
            {"id": "t", "etiqueta": "Texto", "tipo": "texto", "valor": "precio total del pedido", "ejemplo": "precio total del pedido"},
            {"id": "tildes", "etiqueta": "Tildes en los formatos de programación", "tipo": "opciones", "valor": "quitar",
             "opciones": [("quitar", "Quitarlas (á → a, ñ → n)"), ("dejar", "Dejarlas")]},
        ],
        "calculo": r"""
var t = String(v.t).trim();
if (t === "") return "Escribe o pega un texto.";
var limpio = v.tildes === "dejar" ? t : t.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
var pal = limpio.replace(/([a-z0-9])([A-Z])/g, "$1 $2").split(/[^A-Za-z0-9\u00C0-\u024F]+/).filter(function (x) { return x !== ""; }).map(function (x) { return x.toLowerCase(); });
if (!pal.length) return "El texto no tiene letras ni números.";
var cap = function (x) { return x.charAt(0).toUpperCase() + x.slice(1); };
var minus = t.toLowerCase();
var oracion = minus.replace(/(^\s*|[.!?¡¿]\s+)([a-záéíóúüñ])/g, function (m, a, b) { return a + b.toUpperCase(); });
var titulo = minus.replace(/(^|[\s\-(«"])([a-záéíóúüñ])/g, function (m, a, b) { return a + b.toUpperCase(); });
return [["MAYÚSCULAS", t.toUpperCase(), "texto"], ["minúsculas", minus, "texto"],
        ["Tipo oración", oracion, "texto"], ["Tipo Título", titulo, "texto"],
        ["camelCase", pal[0] + pal.slice(1).map(cap).join(""), "texto"],
        ["PascalCase", pal.map(cap).join(""), "texto"],
        ["snake_case", pal.join("_"), "texto"], ["kebab-case", pal.join("-"), "texto"],
        ["CONSTANTE", pal.join("_").toUpperCase(), "texto"]];
""",
        "explicacion": """
<h2>Los formatos</h2>
<ul>
<li><strong>Tipo oración</strong>: mayúscula solo al principio y después de un punto, como se escribe en español.</li>
<li><strong>Tipo Título</strong>: mayúscula en la primera letra de cada palabra. En español solo se usa en nombres propios y marcas; en títulos de libros o artículos la norma es mayúscula solo en la primera palabra.</li>
<li><strong>camelCase</strong>: palabras juntas, la primera en minúscula y las demás con mayúscula inicial (<code>precioTotalDelPedido</code>). Es el habitual para variables en JavaScript y Java.</li>
<li><strong>PascalCase</strong>: como camelCase, pero también la primera en mayúscula. Se usa para clases y componentes.</li>
<li><strong>snake_case</strong>: palabras en minúscula unidas con guion bajo, típico de Python y de bases de datos.</li>
<li><strong>kebab-case</strong>: unidas con guion, como en URL, clases CSS y nombres de archivo.</li>
<li><strong>CONSTANTE</strong>: snake_case en mayúsculas, para constantes y variables de entorno.</li>
</ul>
<h2>Cómo se separan las palabras</h2>
<p>Se corta el texto en los espacios, signos y cambios de minúscula a mayúscula (así <code>precioTotal</code> se reconoce como dos palabras). En los formatos de programación se quitan los signos y, si lo eliges, las tildes y la ñ, porque muchos lenguajes y sistemas no las aceptan en nombres.</p>
""",
        "faq": [
            ("¿Por qué quitar las tildes en camelCase o snake_case?", "Muchos lenguajes, bases de datos y servidores no admiten letras con tilde en nombres de variables, columnas o URL, o dan problemas de codificación. Es más seguro usar solo letras ASCII."),
            ("¿Los títulos en español llevan mayúscula en cada palabra?", "No. La Ortografía de la RAE indica mayúscula solo en la primera palabra del título de libros, películas o artículos. El tipo Título es una costumbre del inglés."),
        ],
        "relacionadas": ["contador-de-palabras", "codificar-url", "codificar-html-entidades"],
    },
    {
        "slug": "tamano-archivo-audio",
        "titulo": "Calculadora del tamaño de un archivo de audio",
        "titulo_seo": "¿Cuánto ocupa un audio? Peso en MB de un MP3, WAV o FLAC según la duración",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto ocupa un archivo de audio en MB según su duración y su calidad: MP3 o AAC por kbps, o WAV sin comprimir según frecuencia, bits y canales.",
        "palabras": ["tamaño archivo audio", "cuanto ocupa un mp3", "peso wav por minuto", "kbps a mb", "tamaño podcast mb", "cuanto pesa una cancion"],
        "intro": "Elige si el audio está comprimido (MP3, AAC, Opus…), en cuyo caso basta con el bitrate en kbps, o sin comprimir (WAV o AIFF), en cuyo caso se calcula con la frecuencia de muestreo, los bits y los canales. Luego pon la duración.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de audio", "tipo": "opciones", "valor": "comp",
             "opciones": [("comp", "Comprimido (MP3, AAC, Opus, OGG) por kbps"), ("pcm", "Sin comprimir (WAV, AIFF)")]},
            {"id": "kbps", "etiqueta": "Bitrate", "valor": 192, "paso": "any", "min": 0, "unidad": "kbps",
             "segun": {"tipo": {"comp": "Bitrate", "pcm": None}}},
            {"id": "hz", "etiqueta": "Frecuencia de muestreo", "valor": 44100, "paso": "any", "min": 0, "unidad": "Hz",
             "segun": {"tipo": {"comp": None, "pcm": "Frecuencia de muestreo"}}},
            {"id": "bits", "etiqueta": "Profundidad de bits", "valor": 16, "paso": 1, "min": 1, "unidad": "bits",
             "segun": {"tipo": {"comp": None, "pcm": "Profundidad de bits"}}},
            {"id": "can", "etiqueta": "Canales", "valor": 2, "paso": 1, "min": 1,
             "segun": {"tipo": {"comp": None, "pcm": "Canales (1 mono, 2 estéreo)"}}},
            {"id": "min", "etiqueta": "Duración", "valor": 4, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.min > 0)) return "Pon la duración en minutos.";
var kbps;
if (v.tipo === "pcm") {
  if (!(v.hz > 0) || !(v.bits > 0) || !(v.can > 0)) return "Pon la frecuencia de muestreo, los bits y los canales.";
  kbps = v.hz * v.bits * v.can / 1000;
} else {
  if (!(v.kbps > 0)) return "Pon el bitrate en kbps.";
  kbps = v.kbps;
}
var bytes = kbps * 1000 / 8 * v.min * 60;
return [["Tamaño (MB)", bytes / 1e6, "num"], ["Tamaño (MiB)", bytes / 1048576, "num"],
        ["Por minuto (MB)", bytes / v.min / 1e6, "num"], ["Bitrate (kbps)", kbps, "num"],
        ["Horas que caben en 1 GB", 1e9 / (kbps * 1000 / 8) / 3600, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El bitrate dice cuántos kilobits ocupa cada segundo de audio. Se pasa a bytes dividiendo entre 8 y se multiplica por los segundos:</p>
<code class="formula">tamaño (bytes) = kbps · 1.000 / 8 · segundos</code>
<p>En el audio sin comprimir el bitrate sale de multiplicar la frecuencia de muestreo, los bits por muestra y los canales:</p>
<code class="formula">kbps = Hz · bits · canales / 1.000</code>
<h2>Ejemplos</h2>
<p>Una canción de 4 minutos en MP3 a 192 kbps: 192.000 / 8 · 240 = 5,76 MB. La misma canción en WAV con calidad de CD (44.100 Hz, 16 bits, estéreo) va a 1.411,2 kbps y ocupa <strong>42,34 MB</strong>, unos 10,6 MB por minuto.</p>
<h2>Bitrates habituales</h2>
<ul>
<li>Podcast o voz: de 64 a 128 kbps en MP3, o de 32 a 64 kbps en Opus.</li>
<li>Música en MP3: 128 kbps aceptable, 192 kbps buena, 320 kbps la máxima del formato.</li>
<li>FLAC (sin pérdidas): suele quedar entre el 50 % y el 70 % del WAV, según la música; usa el bitrate medio que te indique el reproductor.</li>
</ul>
""",
        "faq": [
            ("¿Qué diferencia hay entre MB y MiB?", "1 MB son 1.000.000 de bytes y 1 MiB son 1.048.576 bytes. Windows muestra MiB aunque escriba «MB», por eso allí los archivos parecen un poco más pequeños."),
            ("¿Por qué mi MP3 ocupa algo más de lo calculado?", "Por las etiquetas: la carátula, el título y otros datos ID3 pueden añadir desde unos pocos kB hasta más de 1 MB si la imagen es grande."),
            ("¿Y si el MP3 es de bitrate variable (VBR)?", "Pon el bitrate medio. El tamaño real dependerá de la música, pero la estimación con la media es muy cercana."),
        ],
        "relacionadas": ["tamano-archivo-video", "megabits-a-megabytes", "tiempo-descarga"],
    },
    {
        "slug": "tamano-impresion-pixeles",
        "titulo": "Calculadora de tamaño de impresión según los píxeles y los ppp",
        "titulo_seo": "¿A qué tamaño puedo imprimir una foto? Píxeles, ppp (DPI) y centímetros",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula a cuántos centímetros puedes imprimir una foto según sus píxeles y la resolución en ppp (DPI), y los megapíxeles que necesitas para un tamaño.",
        "palabras": ["tamaño impresion foto", "pixeles a cm", "300 dpi tamaño", "a que tamaño puedo imprimir una foto", "ppp impresion", "megapixeles para imprimir"],
        "intro": "Pon el ancho y el alto de la foto en píxeles (los ves en las propiedades del archivo) y la resolución de impresión en puntos por pulgada. Para fotos que se ven de cerca se usan 300 ppp.",
        "campos": [
            {"id": "w", "etiqueta": "Ancho de la imagen", "valor": 4000, "paso": 1, "min": 1, "unidad": "px"},
            {"id": "h", "etiqueta": "Alto de la imagen", "valor": 3000, "paso": 1, "min": 1, "unidad": "px"},
            {"id": "ppp", "etiqueta": "Resolución de impresión", "tipo": "opciones", "valor": "300",
             "opciones": [("300", "300 ppp: fotos y revistas, vistas de cerca"), ("240", "240 ppp: buena calidad"), ("150", "150 ppp: pósteres vistos a un metro"), ("100", "100 ppp: carteles grandes vistos de lejos")]},
        ],
        "calculo": r"""
if (!(v.w > 0) || !(v.h > 0)) return "Pon el ancho y el alto en píxeles.";
var ppp = Number(v.ppp);
if (!(ppp > 0)) return "Elige la resolución de impresión.";
var cw = v.w / ppp * 2.54, ch = v.h / ppp * 2.54;
var r = function (x) { return x.toFixed(1).replace(".", ","); };
var a4 = Math.min(Math.max(v.w, v.h) / 29.7, Math.min(v.w, v.h) / 21) * 2.54;
return [["Tamaño de impresión", r(cw) + " × " + r(ch) + " cm", "texto"],
        ["Megapíxeles de la imagen", v.w * v.h / 1e6, "num"],
        ["Resolución si la imprimes en A4 (ppp)", a4, "int"],
        ["Tamaño a 150 ppp", r(v.w / 150 * 2.54) + " × " + r(v.h / 150 * 2.54) + " cm", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los ppp (puntos o píxeles por pulgada, DPI en inglés) indican cuántos píxeles se ponen en cada pulgada de papel. Una pulgada son 2,54 cm:</p>
<code class="formula">tamaño (cm) = píxeles / ppp · 2,54</code>
<h2>Ejemplo</h2>
<p>Una foto de 4.000 × 3.000 píxeles (12 megapíxeles) a 300 ppp: 4.000 / 300 · 2,54 = 33,9 cm de ancho y 3.000 / 300 · 2,54 = <strong>25,4 cm</strong> de alto. Si la imprimes en un A4 (29,7 × 21 cm), quedaría a unos 342 ppp, más que suficiente.</p>
<h2>Qué resolución elegir</h2>
<p>Cuanto más lejos se mira una impresión, menos ppp necesita. 300 ppp es lo estándar para fotos y revistas; entre 150 y 200 ppp un póster sigue viéndose bien a un metro; una lona o un cartel que se ve a varios metros puede imprimirse a 100 ppp o menos.</p>
""",
        "faq": [
            ("¿Cuántos megapíxeles necesito para imprimir en A4 a 300 ppp?", "Unos 3.508 × 2.480 píxeles, es decir, unos 8,7 megapíxeles. Cualquier móvil actual los supera."),
            ("¿Cambiar los ppp del archivo mejora la calidad?", "No. Cambiar el valor de ppp sin cambiar los píxeles solo cambia el tamaño al que se imprime. Ampliar los píxeles con un programa tampoco añade detalle real, aunque los escaladores con IA pueden disimularlo."),
            ("¿Qué pasa si la imprimo a menos ppp de los recomendados?", "Se puede imprimir, pero de cerca se notarán los bordes dentados o la falta de nitidez. Para un uso que se ve de lejos suele no importar."),
        ],
        "relacionadas": ["ppi-pantalla", "relacion-de-aspecto", "peso-imagen-web", "espacio-fotos-movil"],
    },
    {
        "slug": "dimensionar-bateria-portatil",
        "titulo": "Calculadora de batería externa (power bank): cuántas cargas da",
        "titulo_seo": "Power bank: cuántas veces carga tu móvil o portátil y qué capacidad necesitas",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántas veces carga una batería externa tu móvil, tablet o portátil, o qué capacidad en mAh necesitas para un número de cargas.",
        "palabras": ["power bank cuantas cargas", "bateria externa capacidad", "mah power bank movil", "cuantas veces carga una bateria externa", "power bank portatil wh", "elegir bateria externa", "20000 mah cuantas cargas"],
        "intro": "Pon la capacidad de la batería externa y la de tu aparato (la del móvil suele venir en mAh y la del portátil en Wh). La calculadora tiene en cuenta las pérdidas al convertir la tensión y al cargar.",
        "campos": [
            {"id": "que", "etiqueta": "¿Qué quieres saber?", "tipo": "opciones", "valor": "cargas",
             "opciones": [("cargas", "Cuántas cargas da mi batería externa"), ("cap", "Qué capacidad necesito")]},
            {"id": "pb", "etiqueta": "Capacidad de la batería externa", "valor": 10000, "paso": "any", "min": 0, "unidad": "mAh",
             "segun": {"que": {"cap": None}}},
            {"id": "n", "etiqueta": "Cargas completas que quieres", "valor": 3, "paso": "any", "min": 0,
             "segun": {"que": {"cargas": None}}},
            {"id": "ud", "etiqueta": "La capacidad de tu aparato viene en", "tipo": "opciones", "valor": "mah",
             "opciones": [("mah", "mAh (móviles, auriculares, relojes)"), ("wh", "Wh (portátiles, tablets)")]},
            {"id": "dmah", "etiqueta": "Batería del aparato", "valor": 4500, "paso": "any", "min": 0, "unidad": "mAh",
             "segun": {"ud": {"wh": None}}},
            {"id": "dv", "etiqueta": "Tensión de la batería del aparato", "valor": 3.85, "paso": "any", "min": 0, "unidad": "V",
             "segun": {"ud": {"wh": None}}},
            {"id": "dwh", "etiqueta": "Batería del aparato", "valor": 50, "paso": "any", "min": 0, "unidad": "Wh",
             "segun": {"ud": {"mah": None}}},
            {"id": "ef", "etiqueta": "Eficiencia de la carga", "valor": 85, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var dev = v.ud === "wh" ? v.dwh : v.dmah * v.dv / 1000;
if (!(dev > 0)) return "Pon la capacidad de la batería de tu aparato.";
var ef = (v.ef > 0 ? v.ef : 85) / 100, V = 3.7;
if (v.que === "cap") {
  if (!(v.n > 0)) return "Pon cuántas cargas quieres.";
  var wh = v.n * dev / ef;
  return [["Capacidad necesaria (mAh a 3,7 V)", wh / V * 1000, "int"], ["Energía de la batería externa (Wh)", wh, "num"], ["Energía que llega al aparato (Wh)", v.n * dev, "num"], ["Batería de tu aparato (Wh)", dev, "num"]];
}
if (!(v.pb > 0)) return "Pon la capacidad de la batería externa.";
var whPb = v.pb * V / 1000, util = whPb * ef;
return [["Cargas completas", util / dev, "num"], ["Energía de la batería externa (Wh)", whPb, "num"], ["Energía útil tras las pérdidas (Wh)", util, "num"], ["Capacidad real aprovechable (mAh a la tensión del aparato)", v.ud === "mah" && v.dv > 0 ? util / v.dv * 1000 : util / V * 1000, "int"], ["Batería de tu aparato (Wh)", dev, "num"]];
""",
        "explicacion": """
<h2>Por qué una batería de 10.000 mAh no da 10.000 mAh</h2>
<p>Las baterías externas indican su capacidad a la tensión de sus celdas de litio, 3,7 V. Para cargar por USB la suben a 5 V o más, y al cargar el aparato también se pierde algo de energía en calor. Por eso conviene comparar en vatios-hora (Wh) y aplicar una eficiencia:</p>
<code class="formula">Wh = mAh · V / 1.000<br>cargas = (mAh<sub>batería externa</sub> · 3,7 / 1.000) · eficiencia / Wh<sub>aparato</sub></code>
<p>La eficiencia real suele estar entre el 60 % y el 90 %; el 85 % es un valor razonable para una batería de calidad con un cable corto. Las baterías de los móviles actuales trabajan a unos 3,85 V; la tensión viene en la batería o en las especificaciones.</p>
<h2>Ejemplo</h2>
<p>Una batería externa de 10.000 mAh guarda 10.000 · 3,7 / 1.000 = 37 Wh. Con un 85 % de eficiencia entrega unos 31,5 Wh. Un móvil de 4.500 mAh a 3,85 V tiene 17,3 Wh, así que se carga <strong>1,8 veces</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Si cargas el móvil mientras lo usas, saldrán menos cargas. Las baterías también pierden capacidad con los años y con el frío. Para viajar en avión, las aerolíneas limitan las baterías externas por su energía en Wh, la cifra que da esta calculadora: consulta las condiciones de tu compañía antes de volar.</p>
""",
        "faq": [
            ("¿Cuántas veces carga el móvil una batería de 20.000 mAh?", "Con un móvil de unos 4.500 mAh y un 85 % de eficiencia, unas 3,6 veces. Con un móvil de 5.000 mAh, unas 3,3."),
            ("¿Puedo cargar un portátil con una batería externa?", "Solo si tiene salida USB-C Power Delivery con potencia suficiente (normalmente 45-100 W) y tu portátil carga por USB-C. Un portátil de 50 Wh necesita al menos unos 16.000 mAh para una carga completa."),
            ("¿Dónde veo los Wh de mi batería externa?", "Suelen venir impresos en la propia batería, junto a los mAh. Si no, multiplica los mAh por 3,7 y divide entre 1.000."),
        ],
        "relacionadas": ["wh-a-mah", "autonomia-bateria-mah", "tiempo-carga-movil", "autonomia-sai"],
    },
    {
        "slug": "calculadora-raid-reconstruccion",
        "titulo": "Calculadora de reconstrucción de un RAID",
        "titulo_seo": "Tiempo de reconstrucción de un RAID y riesgo de error de lectura (URE)",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto tarda en reconstruirse un RAID 1, 5, 6 o 10 tras cambiar un disco y la probabilidad de un error de lectura irrecuperable (URE) en el proceso.",
        "palabras": ["reconstruccion raid tiempo", "raid rebuild time", "cuanto tarda reconstruir raid 5", "ure raid 5", "error lectura irrecuperable", "riesgo raid 5 discos grandes", "rebuild nas"],
        "intro": "Elige el nivel de RAID, pon cuántos discos tiene y su tamaño, y la velocidad a la que se reconstruye. Si el NAS sigue trabajando durante la reconstrucción, baja el porcentaje de velocidad disponible.",
        "campos": [
            {"id": "niv", "etiqueta": "Nivel de RAID", "tipo": "opciones", "valor": "r5",
             "opciones": [("r1", "RAID 1 (espejo)"), ("r5", "RAID 5 (una paridad)"), ("r6", "RAID 6 (doble paridad)"), ("r10", "RAID 10")]},
            {"id": "n", "etiqueta": "Número de discos", "valor": 4, "paso": 1, "min": 2},
            {"id": "tb", "etiqueta": "Tamaño de cada disco", "valor": 8, "paso": "any", "min": 0, "unidad": "TB"},
            {"id": "vel", "etiqueta": "Velocidad de reconstrucción", "valor": 150, "paso": "any", "min": 0, "unidad": "MB/s"},
            {"id": "disp", "etiqueta": "Velocidad disponible (si el equipo sigue en uso)", "valor": 100, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "ure", "etiqueta": "Tasa de error de lectura de los discos (URE)", "tipo": "opciones", "valor": "14",
             "opciones": [("14", "1 por cada 10¹⁴ bits (discos de escritorio)"), ("15", "1 por cada 10¹⁵ bits (discos NAS y empresa)"), ("16", "1 por cada 10¹⁶ bits")]},
        ],
        "calculo": r"""
var n = Math.round(v.n), min = {r1: 2, r5: 3, r6: 4, r10: 4}[v.niv];
if (!(n >= min)) return "Este nivel de RAID necesita al menos " + min + " discos.";
if (v.niv === "r10" && n % 2) return "RAID 10 necesita un número par de discos.";
if (!(v.tb > 0) || !(v.vel > 0)) return "Pon el tamaño de los discos y la velocidad.";
var ef = v.vel * (v.disp > 0 ? v.disp : 100) / 100, s = v.tb * 1e12 / (ef * 1e6);
var leer = (v.niv === "r1" || v.niv === "r10") ? v.tb : (n - 1) * v.tb;
var bits = leer * 8e12, pErr = 1 - Math.exp(-bits / Math.pow(10, Number(v.ure)));
var h = s / 3600, dur = h < 48 ? h.toFixed(1).replace(".", ",") + " horas" : (h / 24).toFixed(1).replace(".", ",") + " días";
var out = [["Tiempo de reconstrucción", dur, "texto"], ["Datos que hay que leer (TB)", leer, "num"], ["Probabilidad de al menos un error de lectura (%)", pErr * 100, "num"]];
out.push(["Qué pasa si hay un error", v.niv === "r6" ? "RAID 6 lo corrige con la segunda paridad: no se pierden datos." : "Sin redundancia durante la reconstrucción: ese bloque se pierde o la reconstrucción falla.", "texto"]);
out.push(["Capacidad útil del RAID (TB)", {r1: v.tb, r5: (n - 1) * v.tb, r6: (n - 2) * v.tb, r10: n / 2 * v.tb}[v.niv], "num"]);
return out;
""",
        "explicacion": """
<h2>Cuánto tarda la reconstrucción</h2>
<p>Cuando falla un disco y se pone uno nuevo, el RAID tiene que escribirlo entero. El límite suele ser la velocidad de escritura secuencial del disco nuevo, y baja si el equipo sigue atendiendo a usuarios:</p>
<code class="formula">tiempo = tamaño del disco / (velocidad · % disponible)</code>
<p>Para rellenar el disco nuevo, un RAID 1 o 10 copia su espejo (lee un disco), y un RAID 5 o 6 recalcula los datos leyendo todos los demás discos.</p>
<h2>El riesgo de error de lectura (URE)</h2>
<p>Los fabricantes indican la tasa de errores de lectura irrecuperables: por ejemplo, 1 por cada 10¹⁴ bits leídos. Si se leen muchos bits, la probabilidad de encontrar al menos uno crece:</p>
<code class="formula">P(error) = 1 − e<sup>−bits leídos / tasa URE</sup></code>
<h2>Ejemplo</h2>
<p>Un RAID 5 de 4 discos de 8 TB que se reconstruye a 150 MB/s: 8·10¹² / 150·10⁶ = 53.333 s, unas <strong>14,8 horas</strong>. Hay que leer 3 discos, 24 TB, que son 1,92·10¹⁴ bits. Con discos de 10¹⁴, la probabilidad teórica de un error es 1 − e<sup>−1,92</sup> = 85 %; con discos de 10¹⁵, del 17,5 %.</p>
<h2>Cómo interpretarlo</h2>
<p>La tasa URE de las hojas de datos es un límite del fabricante, y los discos reales suelen fallar bastante menos, así que la probabilidad real es menor. Aun así, explica por qué con discos grandes se recomienda RAID 6 o RAID 10 en lugar de RAID 5. Y ningún RAID es una copia de seguridad: protege de un fallo de disco, no de un borrado, un ransomware o un incendio.</p>
""",
        "faq": [
            ("¿A qué velocidad se reconstruye un RAID?", "Con discos mecánicos de NAS, entre 100 y 250 MB/s si el equipo está libre. Muchos NAS limitan la prioridad de la reconstrucción para no frenar el uso normal: entonces puede tardar el doble o más."),
            ("¿Un error de lectura durante la reconstrucción hace perder todo el RAID?", "Depende del equipo. Algunas controladoras abortan la reconstrucción; otras siguen y solo se pierde el bloque afectado, que puede caer en un archivo concreto o en espacio vacío."),
            ("¿Qué es mejor, RAID 6 o RAID 10?", "RAID 6 aprovecha más espacio y aguanta dos discos fallidos cualesquiera. RAID 10 reconstruye más rápido y rinde mejor en escrituras, pero si fallan los dos discos de un mismo espejo se pierden datos."),
        ],
        "relacionadas": ["raid-capacidad", "copia-seguridad-tiempo", "almacenamiento-grabador-camaras"],
    },
    {
        "slug": "rgb-a-hsl-cmyk",
        "titulo": "Conversor de colores: HEX, RGB, HSL, HSV y CMYK",
        "titulo_seo": "Convertir colores entre RGB, HSL, CMYK y HEX",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Convierte un color entre HEX, RGB, HSL, HSV y CMYK al instante. Escribe el color en el formato que tengas y copia el resto para CSS, diseño o imprenta.",
        "palabras": ["rgb a hsl", "rgb a cmyk", "cmyk a rgb", "hsl a rgb", "convertir colores", "conversor de colores", "hex a cmyk", "codigo de color"],
        "intro": "Elige el formato que tienes y escribe el color: un código como #3A7BD5, o los números separados por comas o espacios (por ejemplo 58, 123, 213). Verás el mismo color en todos los formatos.",
        "campos": [
            {"id": "fmt", "etiqueta": "Formato del color que tienes", "tipo": "opciones", "valor": "hex",
             "opciones": [("hex", "HEX (#RRGGBB)"), ("rgb", "RGB (0-255)"), ("hsl", "HSL (grados, %, %)"), ("cmyk", "CMYK (%, %, %, %)")]},
            {"id": "col", "etiqueta": "Color", "tipo": "texto", "valor": "#3A7BD5", "ejemplo": "#3A7BD5 · 58, 123, 213 · 215, 65, 53"},
        ],
        "calculo": r"""
var s = String(v.col || "").trim(), r, g, b;
if (v.fmt === "hex") {
  var h = s.replace(/^#/, "");
  if (/^[0-9a-f]{3}$/i.test(h)) h = h.replace(/(.)/g, "$1$1");
  if (!/^[0-9a-f]{6}$/i.test(h)) return "Escribe un código HEX de 6 cifras, como #3A7BD5.";
  r = parseInt(h.slice(0, 2), 16); g = parseInt(h.slice(2, 4), 16); b = parseInt(h.slice(4, 6), 16);
} else {
  var n = (s.match(/-?\d+(?:[.,]\d+)?/g) || []).map(function (x) { return parseFloat(x.replace(",", ".")); });
  var need = v.fmt === "cmyk" ? 4 : 3;
  if (n.length < need) return "Escribe " + need + " números separados por comas o espacios.";
  if (v.fmt === "rgb") {
    if (n.slice(0, 3).some(function (x) { return x < 0 || x > 255; })) return "Cada valor RGB va de 0 a 255.";
    r = n[0]; g = n[1]; b = n[2];
  } else if (v.fmt === "hsl") {
    var H = ((n[0] % 360) + 360) % 360, S = n[1] / 100, L = n[2] / 100;
    if (S < 0 || S > 1 || L < 0 || L > 1) return "La saturación y la luminosidad van de 0 a 100.";
    var C = (1 - Math.abs(2 * L - 1)) * S, X = C * (1 - Math.abs((H / 60) % 2 - 1)), m = L - C / 2;
    var t = H < 60 ? [C, X, 0] : H < 120 ? [X, C, 0] : H < 180 ? [0, C, X] : H < 240 ? [0, X, C] : H < 300 ? [X, 0, C] : [C, 0, X];
    r = (t[0] + m) * 255; g = (t[1] + m) * 255; b = (t[2] + m) * 255;
  } else {
    if (n.slice(0, 4).some(function (x) { return x < 0 || x > 100; })) return "Cada valor CMYK va de 0 a 100.";
    var K = n[3] / 100;
    r = 255 * (1 - n[0] / 100) * (1 - K); g = 255 * (1 - n[1] / 100) * (1 - K); b = 255 * (1 - n[2] / 100) * (1 - K);
  }
}
r = Math.round(r); g = Math.round(g); b = Math.round(b);
var R = r / 255, G = g / 255, B = b / 255, mx = Math.max(R, G, B), mn = Math.min(R, G, B), d = mx - mn, hue = 0;
if (d) hue = mx === R ? 60 * (((G - B) / d) % 6) : mx === G ? 60 * ((B - R) / d + 2) : 60 * ((R - G) / d + 4);
hue = Math.round((hue + 360) % 360);
var l = (mx + mn) / 2, sl = d ? d / (1 - Math.abs(2 * l - 1)) : 0, sv = mx ? d / mx : 0;
var k = 1 - mx, c = mx ? (1 - R - k) / mx : 0, mm = mx ? (1 - G - k) / mx : 0, y = mx ? (1 - B - k) / mx : 0;
function p(x) { return Math.round(x * 100); }
function hx(x) { return (x < 16 ? "0" : "") + x.toString(16).toUpperCase(); }
return [["HEX", "#" + hx(r) + hx(g) + hx(b), "texto"], ["RGB", "rgb(" + r + ", " + g + ", " + b + ")", "texto"], ["HSL", "hsl(" + hue + ", " + p(sl) + " %, " + p(l) + " %)", "texto"],
        ["HSV / HSB", hue + "°, " + p(sv) + " %, " + p(mx) + " %", "texto"], ["CMYK", p(c) + " %, " + p(mm) + " %, " + p(y) + " %, " + p(k) + " %", "texto"]];
""",
        "explicacion": """
<h2>Los formatos de color</h2>
<ul><li><strong>RGB</strong>: cantidad de rojo, verde y azul de 0 a 255. Es como trabajan las pantallas.</li>
<li><strong>HEX</strong>: los mismos tres números en hexadecimal (00 a FF), como se escriben en CSS y en los programas de diseño.</li>
<li><strong>HSL</strong>: tono (0-360°), saturación y luminosidad. Es más intuitivo para crear variantes más claras u oscuras de un color.</li>
<li><strong>HSV o HSB</strong>: tono, saturación y brillo, el que usan los selectores de color de muchos programas.</li>
<li><strong>CMYK</strong>: porcentajes de tinta cian, magenta, amarilla y negra, como se imprime.</li></ul>
<h2>Las fórmulas</h2>
<code class="formula">L = (máx + mín) / 2 &nbsp;·&nbsp; S = (máx − mín) / (1 − |2L − 1|)<br>K = 1 − máx &nbsp;·&nbsp; C = (1 − R − K) / (1 − K), y lo mismo para M e Y</code>
<p>R, G y B se pasan antes a valores de 0 a 1 dividiéndolos entre 255. El tono depende de qué canal es el máximo.</p>
<h2>Ejemplo</h2>
<p>#3A7BD5 es rgb(58, 123, 213). El máximo es el azul (0,835) y el mínimo el rojo (0,227): L = 53 %, S = 65 % y el tono es <strong>215°</strong>. En CMYK: K = 16 %, C = 73 %, M = 42 % e Y = 0 %.</p>
<h2>Cómo interpretarlo</h2>
<p>La conversión a CMYK es la fórmula directa, sin perfil de color. Una imprenta usa perfiles ICC (como FOGRA39) que ajustan las tintas al papel, así que sus valores pueden diferir algo. Además, hay colores de pantalla muy saturados que no se pueden imprimir tal cual.</p>
""",
        "faq": [
            ("¿Por qué el color impreso no se parece al de la pantalla?", "Porque la pantalla emite luz (RGB) y el papel la refleja con tintas (CMYK), y el rango de colores que se pueden imprimir es menor. Los azules y verdes muy vivos son los que más cambian."),
            ("¿Qué diferencia hay entre HSL y HSV?", "En HSL, una luminosidad del 100 % es siempre blanco; en HSV, un brillo del 100 % es el color más puro. Por eso el mismo color tiene valores distintos en cada uno."),
            ("¿Puedo escribir el HEX de 3 cifras?", "Sí: #39F se interpreta como #3399FF."),
        ],
        "relacionadas": ["hex-a-rgb", "contraste-color-wcag", "binario-decimal-hexadecimal"],
    },
    {
        "slug": "consumo-datos-videollamada",
        "titulo": "Calculadora de datos móviles que gasta una videollamada",
        "titulo_seo": "¿Cuántos datos gasta una videollamada? MB por minuto según la calidad",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos megas o gigas gasta una videollamada según la calidad del vídeo, la duración y cuántas haces al mes, y qué parte de tu tarifa consume.",
        "palabras": ["cuantos datos gasta una videollamada", "consumo datos videollamada", "megas videollamada", "datos zoom", "datos whatsapp videollamada", "gigas videollamada hora", "consumo datos teams meet"],
        "intro": "Elige la calidad de la llamada, cuánto dura y cuántas haces al mes. Si pones los gigas de tu tarifa, verás qué parte se llevan las videollamadas. Se cuentan los datos que envías y los que recibes, porque los dos gastan.",
        "campos": [
            {"id": "q", "etiqueta": "Tipo y calidad de la llamada", "tipo": "opciones", "valor": "1.2-1.2",
             "opciones": [("0.08-0.08", "Solo voz (cámara apagada)"), ("0.6-0.6", "Vídeo entre dos, calidad baja (360p)"), ("1.2-1.2", "Vídeo entre dos, HD (720p)"), ("3.8-3.8", "Vídeo entre dos, Full HD (1080p)"),
                          ("1.0-0.6", "Reunión en grupo, calidad baja (360p)"), ("2.6-1.8", "Reunión en grupo, HD (720p)"), ("3.8-3.0", "Reunión en grupo, Full HD (1080p)")]},
            {"id": "min", "etiqueta": "Duración de cada llamada", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "n", "etiqueta": "Llamadas al mes", "valor": 20, "paso": 1, "min": 0},
            {"id": "tarifa", "etiqueta": "Datos de tu tarifa al mes (opcional)", "valor": 50, "paso": "any", "min": 0, "unidad": "GB"},
        ],
        "calculo": r"""
var p = String(v.q).split("-"), sube = parseFloat(p[0]), baja = parseFloat(p[1]);
if (!(v.min > 0)) return "Pon la duración de la llamada en minutos.";
var mbMin = (sube + baja) * 60 / 8;
var llamada = mbMin * v.min, mes = llamada * (v.n > 0 ? v.n : 0) / 1000;
var out = [["Datos por llamada (MB)", llamada, "int"], ["Datos por minuto (MB)", mbMin, "num"], ["Datos por hora (GB)", mbMin * 60 / 1000, "num"],
           ["Datos al mes (GB)", mes, "num"], ["Velocidad necesaria, subida + bajada (Mbps)", sube + baja, "num"]];
if (v.tarifa > 0 && v.n > 0) {
  out.push(["Parte de tu tarifa", mes / v.tarifa * 100, "pct"]);
  out.push(["Horas de videollamada que caben en tu tarifa", v.tarifa * 1000 / (mbMin * 60), "num"]);
}
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una videollamada envía tu imagen y recibe la de los demás a la vez. Se toman las tasas de bits de subida y de bajada que publica Zoom en su guía de consumo de ancho de banda y se pasan a megas:</p>
<code class="formula">MB por minuto = (Mbps de subida + Mbps de bajada) × 60 / 8</code>
<p>Valores usados (subida / bajada): solo voz 0,08 / 0,08 Mbps; entre dos, 360p 0,6 / 0,6, 720p 1,2 / 1,2 y 1080p 3,8 / 3,8; en grupo, 360p 1,0 / 0,6, 720p 2,6 / 1,8 y 1080p 3,8 / 3,0. 1 GB = 1.000 MB.</p>
<h2>Ejemplo</h2>
<p>Una videollamada HD entre dos personas de 60 minutos: (1,2 + 1,2) × 60 / 8 = 18 MB por minuto, es decir, <strong>1.080 MB</strong> (unos 1,08 GB). Con 20 al mes son 21,6 GB, el 43 % de una tarifa de 50 GB.</p>
<h2>Cómo interpretarlo</h2>
<p>Son valores máximos aproximados con la imagen a pantalla completa. Si la conexión es mala, la aplicación baja la calidad y gasta menos; con la ventana pequeña o en la vista de galería también suele bajar. WhatsApp, Google Meet o Teams gastan cantidades parecidas para la misma calidad. Compartir pantalla sin vídeo gasta muy poco.</p>
""",
        "faq": [
            ("¿Cuántos datos gasta una videollamada de WhatsApp?", "Depende de la calidad que fije la conexión, pero en el móvil suele moverse entre la calidad baja y la HD: entre 9 y 18 MB por minuto, es decir, de unos 540 MB a 1 GB por hora."),
            ("¿Cómo gasto menos datos?", "Apaga la cámara cuando no haga falta (la voz sola gasta unos 1,2 MB por minuto), activa el modo de ahorro de datos de la aplicación o baja la resolución del vídeo en sus ajustes."),
            ("¿Qué velocidad de internet necesito?", "Para HD entre dos, al menos 1,2 Mbps de subida y otros tantos de bajada; para reuniones en grupo en HD, unos 2,6 Mbps de subida y 1,8 de bajada. Mejor tener margen."),
        ],
        "relacionadas": ["ancho-banda-necesario", "bitrate-streaming-obs", "tiempo-descarga"],
    },
    {
        "slug": "duracion-bateria-portatil",
        "titulo": "Calculadora de horas de batería de un portátil",
        "titulo_seo": "¿Cuántas horas dura la batería de mi portátil? Según los Wh y el consumo",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántas horas dura la batería de un portátil según su capacidad en Wh (o mAh), su estado de salud y el consumo en vatios de lo que haces.",
        "palabras": ["duracion bateria portatil", "horas bateria portatil", "autonomia portatil", "wh bateria portatil", "cuanto dura la bateria del portatil", "mah a wh portatil", "consumo portatil vatios"],
        "intro": "Pon la capacidad de la batería (viene en la etiqueta o en las especificaciones, en Wh o en mAh), su salud y el consumo según lo que hagas. Si no sabes el consumo, elige un uso típico.",
        "campos": [
            {"id": "ud", "etiqueta": "La capacidad viene en", "tipo": "opciones", "valor": "wh",
             "opciones": [("wh", "Vatios hora (Wh)"), ("mah", "Miliamperios hora (mAh)")]},
            {"id": "cap", "etiqueta": "Capacidad de la batería", "valor": 56, "paso": "any", "min": 0,
             "segun": {"ud": {"wh": "Capacidad de la batería (Wh)", "mah": "Capacidad de la batería (mAh)"}}},
            {"id": "volt", "etiqueta": "Tensión nominal de la batería", "valor": 11.55, "paso": "any", "min": 0, "unidad": "V",
             "segun": {"ud": {"wh": None, "mah": "Tensión nominal de la batería"}}},
            {"id": "salud", "etiqueta": "Salud de la batería", "valor": 90, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "uso", "etiqueta": "Qué haces con el portátil", "tipo": "opciones", "valor": "10",
             "opciones": [("6", "Leer, escribir, ofimática con brillo bajo (unos 6 W)"), ("10", "Navegar y ver vídeos (unos 10 W)"), ("18", "Videollamadas o muchas pestañas (unos 18 W)"), ("35", "Edición de fotos o programar compilando (unos 35 W)"), ("60", "Juegos (unos 60 W)"), ("otro", "Sé el consumo en vatios")]},
            {"id": "w", "etiqueta": "Consumo del portátil", "valor": 12, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"uso": {"6": None, "10": None, "18": None, "35": None, "60": None, "otro": "Consumo del portátil"}}},
        ],
        "calculo": r"""
if (!(v.cap > 0)) return "Pon la capacidad de la batería.";
var wh = v.ud === "mah" ? v.cap * v.volt / 1000 : v.cap;
if (!(wh > 0)) return "Pon la tensión nominal de la batería (suele ser 7,7 V, 11,4 V, 11,55 V o 15,4 V).";
var s = Math.min(Math.max(v.salud, 1), 100) / 100;
var w = v.uso === "otro" ? v.w : parseFloat(v.uso);
if (!(w > 0)) return "Pon el consumo en vatios.";
var util = wh * s, h = util / w;
var hh = Math.floor(h), mm = Math.round((h - hh) * 60); if (mm === 60) { hh++; mm = 0; }
return [["Duración estimada (horas)", h, "horas"], ["En horas y minutos", hh + " h " + mm + " min", "texto"],
        ["Hasta quedar al 20 % (horas)", h * 0.8, "horas"], ["Energía disponible (Wh)", util, "num"], ["Capacidad de fábrica (Wh)", wh, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La capacidad en vatios hora dice cuánta energía guarda la batería. Dividida entre lo que consume el portátil en vatios, da las horas:</p>
<code class="formula">horas = Wh × salud / consumo (W) &nbsp;·&nbsp; Wh = mAh × V / 1.000</code>
<p>La salud es el porcentaje de capacidad que conserva la batería frente a la nueva: en Windows aparece en el informe <code>powercfg /batteryreport</code> (capacidad completa frente a capacidad de diseño) y en Mac en Ajustes &gt; Batería &gt; Estado. Los consumos de cada uso son valores típicos de portátiles de 13 a 15 pulgadas.</p>
<h2>Ejemplo</h2>
<p>Un portátil con batería de 56 Wh al 90 % de salud, navegando y viendo vídeos (unos 10 W): 56 × 0,9 / 10 = <strong>5,04 horas</strong>, unas 5 horas. Hasta quedar al 20 % serían unas 4 horas.</p>
<h2>Cómo interpretarlo</h2>
<p>El consumo real cambia mucho con el brillo de la pantalla, el procesador y lo que haya abierto: un portátil para juegos con gráfica dedicada puede pasar de 100 W. Para saber el tuyo, mira la tasa de descarga en el informe de batería de Windows o en aplicaciones como HWiNFO o coconutBattery. Las cifras del fabricante suelen medirse con brillo bajo y poca carga, por eso son más optimistas.</p>
""",
        "faq": [
            ("¿Cómo paso los mAh de la batería a Wh?", "Multiplica los mAh por la tensión nominal y divide entre 1.000. Una batería de 4.800 mAh a 11,55 V tiene 4.800 × 11,55 / 1.000 = 55,4 Wh."),
            ("¿Por qué mi portátil dura menos que lo que dice el fabricante?", "Porque las pruebas de los fabricantes usan brillo bajo y tareas ligeras, y porque la batería pierde capacidad con los ciclos: tras 2 o 3 años es normal que esté entre el 80 % y el 90 %."),
            ("¿Cuántos Wh puedo llevar en el avión?", "Las baterías de portátiles normales están por debajo de 100 Wh y pueden viajar en cabina sin permiso. Entre 100 y 160 Wh hace falta la aprobación de la aerolínea."),
        ],
        "relacionadas": ["dimensionar-bateria-portatil", "autonomia-bateria-mah", "consumo-ordenador", "autonomia-sai"],
    },
    {
        "slug": "tiempo-transmision-puerto-serie",
        "titulo": "Calculadora de tiempo de transmisión por puerto serie (UART) según los baudios",
        "titulo_seo": "Tiempo de envío por puerto serie: baudios, bits de trama y bytes por segundo",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto tarda en enviarse un archivo por puerto serie (UART, RS-232, RS-485) según los baudios, los bits de datos, la paridad y la parada.",
        "palabras": ["tiempo transmision puerto serie", "baudios a bytes por segundo", "uart velocidad", "9600 baudios cuanto tarda", "8n1 bytes por segundo", "rs232 velocidad transferencia", "calculadora baudios"],
        "intro": "Pon la velocidad en baudios, la configuración de la trama (como 8N1) y lo que quieres enviar. Verás los bytes por segundo reales y el tiempo de envío.",
        "campos": [
            {"id": "baud", "etiqueta": "Velocidad", "valor": 9600, "paso": "any", "min": 0, "unidad": "baudios"},
            {"id": "datos", "etiqueta": "Bits de datos", "tipo": "opciones", "valor": "8", "opciones": [("5", "5"), ("6", "6"), ("7", "7"), ("8", "8"), ("9", "9")]},
            {"id": "par", "etiqueta": "Paridad", "tipo": "opciones", "valor": "0", "opciones": [("0", "Sin paridad (N)"), ("1", "Par o impar (E / O)")]},
            {"id": "stop", "etiqueta": "Bits de parada", "tipo": "opciones", "valor": "1", "opciones": [("1", "1"), ("1.5", "1,5"), ("2", "2")]},
            {"id": "tam", "etiqueta": "Cantidad a enviar", "valor": 1, "paso": "any", "min": 0},
            {"id": "uni", "etiqueta": "Unidad", "tipo": "opciones", "valor": "1024", "opciones": [("1", "Bytes (caracteres)"), ("1024", "KB (1.024 bytes)"), ("1048576", "MB (1.048.576 bytes)")]},
        ],
        "calculo": r"""
if (!(v.baud > 0)) return "Pon la velocidad en baudios.";
if (!(v.tam > 0)) return "Pon cuánto quieres enviar.";
var bits = 1 + parseFloat(v.datos) + parseFloat(v.par) + parseFloat(v.stop);
var bytes = v.tam * parseFloat(v.uni), bps = v.baud / bits, t = bytes / bps;
function dur(s) { if (s < 1) return (s * 1000).toFixed(1).replace(".", ",") + " ms"; if (s < 60) return s.toFixed(2).replace(".", ",") + " s"; var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), ss = Math.round(s % 60); return (h ? h + " h " : "") + m + " min " + ss + " s"; }
var conf = v.datos + (v.par === "0" ? "N" : "E/O") + v.stop.replace(".", ",");
return [["Tiempo de envío", dur(t), "texto"], ["Bytes por segundo", bps, "num"], ["Bits por trama (" + conf + ")", bits, "num"],
        ["Tiempo por byte (ms)", 1000 / bps, "num"], ["Eficiencia (bits útiles / bits enviados)", parseFloat(v.datos) / bits * 100, "pct"], ["Bytes enviados", bytes, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una comunicación serie asíncrona (UART) cada byte viaja dentro de una trama: un bit de inicio, los bits de datos, un bit de paridad opcional y uno o dos bits de parada. Con la configuración más común, 8N1, cada byte ocupa 10 bits.</p>
<code class="formula">Bytes por segundo = baudios / bits por trama<br>Tiempo = bytes / bytes por segundo</code>
<p>En UART cada símbolo es un bit, así que los baudios coinciden con los bits por segundo de la línea.</p>
<h2>Ejemplo</h2>
<p>A 9.600 baudios con 8N1 se envían 9.600 / 10 = <strong>960 bytes por segundo</strong>. Un archivo de 1 KB (1.024 bytes) tarda 1.024 / 960 = 1,07 s. A 115.200 baudios serían 11.520 bytes por segundo.</p>
<h2>Cómo interpretarlo</h2>
<p>Es el mínimo teórico con la línea siempre ocupada. Si el programa hace pausas entre bytes, usa un protocolo con acuses (como XMODEM o Modbus) o el receptor controla el flujo, el tiempo real será mayor.</p>
""",
        "faq": [
            ("¿Qué significa 8N1?", "8 bits de datos, sin paridad (N, de none) y 1 bit de parada. Junto con el bit de inicio, son 10 bits por byte."),
            ("¿Baudios y bits por segundo son lo mismo?", "En un puerto serie UART sí, porque cada símbolo transporta un bit. En módems y radios con modulaciones más complejas, un baudio puede llevar varios bits."),
            ("¿Qué velocidades son habituales?", "9.600 y 115.200 baudios son las más usadas; también 19.200, 38.400 y 57.600. Arduino y muchos módulos usan 9.600 o 115.200 por defecto."),
        ],
        "relacionadas": ["tiempo-transferencia-usb", "copia-seguridad-tiempo", "latencia-distancia", "bitrate-streaming-obs"],
    },
    {
        "slug": "pulsaciones-por-minuto-mecanografia",
        "titulo": "Calculadora de pulsaciones por minuto (mecanografía) con errores",
        "titulo_seo": "Pulsaciones por minuto: calcula tus ppm y palabras por minuto netas con los errores",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula tus pulsaciones por minuto (ppm) y palabras por minuto, brutas y netas descontando los errores, y tu precisión al escribir.",
        "palabras": ["pulsaciones por minuto", "calcular ppm mecanografia", "palabras por minuto", "ppm netas errores", "velocidad escribir teclado", "test mecanografia oposiciones", "wpm a ppm"],
        "intro": "Pon cuántas pulsaciones (caracteres, incluidos los espacios) escribiste, el tiempo y los errores. Puedes ajustar cuántas pulsaciones resta cada error.",
        "campos": [
            {"id": "p", "etiqueta": "Pulsaciones escritas (caracteres con espacios)", "valor": 1200, "paso": 1, "min": 0},
            {"id": "min", "etiqueta": "Minutos", "valor": 5, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "seg", "etiqueta": "Segundos", "valor": 0, "paso": "any", "min": 0, "unidad": "s"},
            {"id": "err", "etiqueta": "Errores", "valor": 6, "paso": 1, "min": 0},
            {"id": "pen", "etiqueta": "Pulsaciones que resta cada error", "valor": 5, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var t = (v.min || 0) + (v.seg || 0) / 60;
if (!(v.p > 0) || !(t > 0)) return "Pon las pulsaciones y el tiempo.";
if (!(v.err >= 0) || !(v.pen >= 0)) return "Los errores y la penalización no pueden ser negativos.";
var bruto = v.p / t, neto = Math.max(v.p - v.err * v.pen, 0) / t;
var prec = Math.max(v.p - v.err, 0) / v.p * 100;
var nivel = neto < 150 ? "Principiante" : neto < 250 ? "Intermedio" : neto < 350 ? "Rápido" : "Muy rápido";
return [["Pulsaciones netas por minuto", neto, "int"], ["Pulsaciones brutas por minuto", bruto, "int"],
        ["Palabras netas por minuto", neto / 5, "num"], ["Palabras brutas por minuto", bruto / 5, "num"],
        ["Precisión", prec, "pct"], ["Nivel orientativo", nivel, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las pulsaciones por minuto (ppm) son los caracteres escritos, contando espacios y signos, divididos entre los minutos. Para las palabras por minuto se toma la convención internacional de que una palabra son 5 pulsaciones.</p>
<code class="formula">ppm brutas = pulsaciones / minutos<br>ppm netas = (pulsaciones − errores × penalización) / minutos</code>
<p>Con la penalización por defecto, cada error resta una palabra (5 pulsaciones), que es el criterio habitual de las pruebas de palabras por minuto netas.</p>
<h2>Ejemplo</h2>
<p>1.200 pulsaciones en 5 minutos son 240 ppm brutas (48 palabras por minuto). Con 6 errores: (1.200 − 30) / 5 = <strong>234 ppm netas</strong>, 46,8 palabras por minuto, con una precisión del 99,5 %.</p>
<h2>Oposiciones</h2>
<p>Cada convocatoria fija su propia forma de corregir: unas restan un número de pulsaciones por error, otras eliminan la palabra o la línea, y piden un mínimo de ppm netas. Pon en el último campo la penalización que diga tus bases para calcularlo igual.</p>
""",
        "faq": [
            ("¿Cuántas pulsaciones por minuto es bueno?", "Un adulto que escribe a menudo suele estar entre 150 y 250 ppm. Por encima de 300 ppm netas se considera una velocidad alta, propia de mecanógrafos entrenados."),
            ("¿Cómo paso de palabras por minuto a pulsaciones?", "Multiplica por 5: 60 palabras por minuto son unas 300 pulsaciones por minuto."),
            ("¿Cuentan los espacios como pulsaciones?", "Sí. Se cuentan todas las teclas que producen un carácter, incluidos los espacios y los signos de puntuación."),
        ],
        "relacionadas": ["convertir-formato-texto", "edpi-sensibilidad-raton", "fps-a-milisegundos"],
    },
    {
        "slug": "ciclos-carga-bateria-vida",
        "titulo": "Cuántos años durará la batería del móvil o del portátil según los ciclos de carga",
        "titulo_seo": "Ciclos de carga de la batería: cuántos años dura el móvil o el portátil",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula en cuántos años la batería de tu móvil o portátil bajará al 80 % de su capacidad según los ciclos de carga y cuánto la usas al día.",
        "palabras": ["ciclos de carga bateria", "cuanto dura la bateria del movil", "salud bateria 80", "vida util bateria portatil", "ciclos bateria iphone", "cuando cambiar bateria movil", "ciclo de carga que es"],
        "intro": "Pon los ciclos que aguanta tu batería hasta el 80 % (lo indica el fabricante), qué porcentaje de batería gastas al día y los años que tiene. Verás cuánto le queda.",
        "campos": [
            {"id": "ciclos", "etiqueta": "Ciclos hasta el 80 % de capacidad", "valor": 1000, "paso": 1, "min": 1},
            {"id": "uso", "etiqueta": "Batería que gastas al día", "valor": 80, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "edad", "etiqueta": "Años que tiene ya la batería", "valor": 2, "paso": "any", "min": 0, "unidad": "años"},
        ],
        "calculo": r"""
if (!(v.ciclos > 0) || !(v.uso > 0)) return "Pon los ciclos de la batería y cuánta batería gastas al día.";
if (!(v.edad >= 0)) return "Los años no pueden ser negativos.";
var cd = v.uso / 100, anios = v.ciclos / (cd * 365), hechos = cd * 365 * v.edad;
var salud = 100 - 20 * hechos / v.ciclos;
var out = [["Años hasta llegar al 80 %", anios, "anios"], ["Ciclos al año", cd * 365, "int"], ["Ciclos hechos hasta ahora", hechos, "int"],
           ["Capacidad estimada ahora", Math.max(salud, 0), "pct"]];
out.push(["Años que le quedan hasta el 80 %", anios - v.edad > 0 ? (anios - v.edad).toFixed(1).replace(".", ",") + " años" : "Ya está por debajo del 80 %: es buen momento para cambiar la batería.", "texto"]);
return out;
""",
        "explicacion": """
<h2>Qué es un ciclo de carga</h2>
<p>Un ciclo de carga es gastar el equivalente al 100 % de la batería, aunque sea en varias veces: usar el 60 % un día y el 40 % al siguiente es un ciclo. Los fabricantes indican cuántos ciclos aguanta la batería antes de bajar al 80 % de su capacidad original, que es cuando se suele recomendar cambiarla.</p>
<code class="formula">Años hasta el 80 % = ciclos / (batería gastada al día / 100 × 365)</code>
<p>La capacidad actual se estima suponiendo que baja de forma lineal del 100 % al 80 % a lo largo de esos ciclos.</p>
<h2>Ejemplo</h2>
<p>Una batería de 1.000 ciclos en la que gastas el 80 % al día hace 0,8 × 365 = 292 ciclos al año: llegará al 80 % en 1.000 / 292 = <strong>3,4 años</strong>. Con 2 años lleva 584 ciclos y tendrá alrededor de un 88 % de capacidad.</p>
<h2>Cuántos ciclos aguanta cada batería</h2>
<p>Muchos móviles de gama media y los iPhone anteriores al 15 están pensados para unos 500 ciclos; los iPhone 15 y posteriores y la mayoría de portátiles recientes, para unos 1.000. Las baterías de litio-ferrofosfato (LFP) llegan a 2.000 o más. Consulta la ficha de tu modelo.</p>
<p>Es una estimación: el calor, cargar a menudo al 100 % y dejar la batería a 0 la desgastan antes. Mantenerla entre el 20 % y el 80 % y lejos del calor alarga su vida.</p>
""",
        "faq": [
            ("¿Cargar el móvil varias veces al día gasta más ciclos?", "No. Lo que cuenta es la energía total: cargar del 50 % al 100 % dos veces es un solo ciclo."),
            ("¿Dónde veo la salud de la batería?", "En iPhone, en Ajustes > Batería > Estado y carga. En Android depende del fabricante; muchos lo muestran en los ajustes de batería o en la app de mantenimiento. En portátiles con Windows, el comando powercfg /batteryreport da los ciclos y la capacidad."),
            ("¿Por qué el 80 %?", "Porque a partir de ahí la autonomía se nota claramente más corta y la batería puede apagarse con picos de consumo. Es el umbral que usan casi todos los fabricantes."),
        ],
        "relacionadas": ["duracion-bateria-portatil", "dimensionar-bateria-portatil", "vida-util-ssd", "autonomia-sai"],
    },
{
        "slug": "dpi-escaneo-tamano-archivo",
        "titulo": "Calculadora de tamaño de un escaneo según los ppp (dpi)",
        "titulo_seo": "Tamaño de un documento escaneado: píxeles y MB según dpi y color",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los píxeles y lo que ocupa sin comprimir un documento o una foto escaneada según el tamaño del papel, la resolución en ppp (dpi) y el modo de color.",
        "palabras": ["tamaño escaneo dpi", "cuanto ocupa un escaneo", "resolucion escaner", "ppp escanear", "300 dpi a4 pixeles", "dpi a pixeles", "escanear documento tamaño archivo"],
        "intro": "Elige el tamaño del papel (o pon el tuyo en milímetros), la resolución del escáner en puntos por pulgada y el modo de color.",
        "campos": [
            {"id": "papel", "etiqueta": "Tamaño del papel", "tipo": "opciones", "valor": "a4",
             "opciones": [("a4", "A4 (210 × 297 mm)"), ("a5", "A5 (148 × 210 mm)"), ("a3", "A3 (297 × 420 mm)"),
                          ("carta", "Carta (216 × 279 mm)"), ("foto", "Foto 10 × 15 cm"), ("otro", "Otro tamaño")]},
            {"id": "an", "etiqueta": "Ancho", "valor": 100, "paso": "any", "min": 0, "unidad": "mm",
             "segun": {"papel": {"a4": None, "a5": None, "a3": None, "carta": None, "foto": None}}},
            {"id": "al", "etiqueta": "Alto", "valor": 150, "paso": "any", "min": 0, "unidad": "mm",
             "segun": {"papel": {"a4": None, "a5": None, "a3": None, "carta": None, "foto": None}}},
            {"id": "ppp", "etiqueta": "Resolución", "valor": 300, "paso": 1, "min": 1, "unidad": "ppp (dpi)"},
            {"id": "color", "etiqueta": "Modo de color", "tipo": "opciones", "valor": "24",
             "opciones": [("24", "Color (24 bits)"), ("48", "Color de alta profundidad (48 bits)"),
                          ("8", "Escala de grises (8 bits)"), ("1", "Blanco y negro (1 bit)")]},
        ],
        "calculo": r"""
var tam = {a4: [210, 297], a5: [148, 210], a3: [297, 420], carta: [215.9, 279.4], foto: [101.6, 152.4]}[v.papel];
var w = tam ? tam[0] : v.an, h = tam ? tam[1] : v.al;
if (!(w > 0) || !(h > 0)) return "Pon el ancho y el alto del papel.";
if (!(v.ppp > 0)) return "Pon la resolución en ppp.";
var bits = Number(v.color), px = Math.round(w / 25.4 * v.ppp), py = Math.round(h / 25.4 * v.ppp);
var bytes = px * py * bits / 8;
var out = [["Tamaño en píxeles", px.toLocaleString("es-ES") + " × " + py.toLocaleString("es-ES"), "texto"],
           ["Megapíxeles", px * py / 1e6, "num"],
           ["Tamaño sin comprimir (MB)", bytes / 1e6, "num"],
           ["Tamaño sin comprimir (MiB, como lo cuenta Windows)", bytes / 1048576, "num"]];
if (bits >= 8) out.push(["JPEG de calidad alta, aproximado (MB)", bytes / 10 / 1e6, "num"]);
else out.push(["PDF o TIFF comprimido (CCITT G4), aproximado (MB)", bytes / 15 / 1e6, "num"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una pulgada son 25,4 mm. El escáner toma tantos puntos por cada pulgada como diga su resolución, así que los píxeles de cada lado son:</p>
<code class="formula">Píxeles = milímetros / 25,4 × ppp<br>Bytes sin comprimir = píxeles de ancho × píxeles de alto × bits por píxel / 8</code>
<p>En color normal cada píxel ocupa 24 bits (3 bytes), en escala de grises 8 bits (1 byte) y en blanco y negro puro 1 bit. El tamaño sin comprimir es lo que ocupa un TIFF o un BMP sin compresión y lo que el escáner tiene que mover.</p>
<h2>Ejemplo</h2>
<p>Un A4 a 300 ppp: 210 / 25,4 × 300 = 2.480 píxeles de ancho y 297 / 25,4 × 300 = 3.508 de alto, unos 8,7 megapíxeles. En color ocupa 2.480 × 3.508 × 3 = 26,1 MB sin comprimir. En JPEG de buena calidad se queda en unos 2,6 MB, aunque depende mucho de lo que haya en la página.</p>
<h2>Qué resolución usar</h2>
<p>Para documentos de texto bastan 200–300 ppp en grises o blanco y negro. Para fotos que vas a imprimir al mismo tamaño, 300 ppp; si las quieres ampliar, 600 ppp o más. Las cifras comprimidas son orientativas: un documento con mucho blanco se comprime mucho más que una foto con detalle.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre ppp y dpi?", "Ninguna: ppp (puntos por pulgada) es la traducción de dpi (dots per inch). En escáneres también se ve ppi (píxeles por pulgada)."),
            ("¿Por qué Windows me dice un tamaño menor?", "Porque cuenta en mebibytes (1 MiB = 1.048.576 bytes) aunque escriba MB. Por eso la calculadora muestra las dos cifras."),
            ("¿Escanear a 1200 ppp mejora un documento?", "Para texto, no se nota y el archivo ocupa 16 veces más que a 300 ppp. Solo vale la pena para negativos, diapositivas o fotos pequeñas que vas a ampliar."),
        ],
        "relacionadas": ["tamano-impresion-pixeles", "peso-imagen-web", "ppi-pantalla", "espacio-fotos-movil"],
    },
    {
        "slug": "crc32-checksum",
        "titulo": "Calculadora de CRC32 de un texto (checksum)",
        "titulo_seo": "Calcular CRC32 online: checksum de un texto en hexadecimal y Adler-32",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula el CRC32 de un texto (codificado en UTF-8) en hexadecimal y en decimal, y su Adler-32, para comprobar que no ha cambiado.",
        "palabras": ["crc32", "calcular crc32", "crc32 online", "checksum texto", "suma de verificacion", "adler32", "crc32 hexadecimal"],
        "intro": "Escribe o pega el texto. Se codifica en UTF-8 (como en casi todos los programas) y se calcula su CRC32 estándar (el de ZIP, PNG y Ethernet).",
        "campos": [
            {"id": "txt", "etiqueta": "Texto", "tipo": "texto", "valor": "123456789", "ejemplo": "Escribe el texto del que quieres el CRC32"},
        ],
        "calculo": r"""
var s = String(v.txt == null ? "" : v.txt);
var b = new TextEncoder().encode(s), crc = 0xFFFFFFFF, i, k;
for (i = 0; i < b.length; i++) {
  crc ^= b[i];
  for (k = 0; k < 8; k++) crc = (crc & 1) ? (crc >>> 1) ^ 0xEDB88320 : crc >>> 1;
}
crc = (crc ^ 0xFFFFFFFF) >>> 0;
var a = 1, d = 0;
for (i = 0; i < b.length; i++) { a = (a + b[i]) % 65521; d = (d + a) % 65521; }
var adler = ((d * 65536) + a) >>> 0;
var hx = function (n) { var h = n.toString(16).toUpperCase(); while (h.length < 8) h = "0" + h; return h; };
return [["CRC32 (hexadecimal)", hx(crc), "texto"], ["CRC32 (decimal)", String(crc), "texto"],
        ["Adler-32 (hexadecimal)", hx(adler), "texto"], ["Bytes del texto en UTF-8", b.length, "int"]];
""",
        "explicacion": """
<h2>Qué es el CRC32</h2>
<p>El CRC32 (comprobación de redundancia cíclica de 32 bits) es una «huella» corta de unos datos. Si cambia un solo bit, el CRC32 cambia. Lo usan los archivos ZIP y PNG, las tramas de Ethernet y muchos protocolos para detectar errores de transmisión o de copia.</p>
<p>Esta calculadora usa la variante estándar (IEEE 802.3): polinomio 0x04C11DB7 en forma reflejada (0xEDB88320), valor inicial 0xFFFFFFFF y XOR final con 0xFFFFFFFF. Es la que da <code>crc32</code> de zlib, de PHP o de Python.</p>
<h2>Ejemplo</h2>
<p>El texto de prueba clásico «123456789» da el CRC32 <strong>CBF43926</strong>, que es el valor de referencia con el que se comprueba cualquier implementación. Su Adler-32 es 091E01DE.</p>
<h2>Para qué sirve y para qué no</h2>
<p>Sirve para detectar errores accidentales: un archivo corrupto, un texto mal copiado o un cambio sin querer. <strong>No sirve como seguridad</strong>: es fácil fabricar dos textos con el mismo CRC32. Para comprobar que nadie ha manipulado algo, usa un hash criptográfico como SHA-256.</p>
<p>Ojo con los saltos de línea y los espacios: «hola» y «hola » (con espacio) tienen CRC32 distintos, igual que un texto con saltos de línea de Windows (CRLF) o de Linux (LF).</p>
""",
        "faq": [
            ("¿Por qué otro programa me da un CRC32 distinto?", "Puede usar otra variante (CRC-32C, CRC-32/BZIP2…), otra codificación del texto (Latin-1 en lugar de UTF-8) o incluir un salto de línea al final. Prueba con «123456789»: el CRC32 estándar es CBF43926."),
            ("¿Qué diferencia hay entre CRC32 y Adler-32?", "Los dos son sumas de verificación de 32 bits. Adler-32 es más rápido de calcular, pero detecta peor los errores en textos cortos. zlib usa Adler-32 y ZIP usa CRC32."),
            ("¿Puedo calcular el CRC32 de un archivo aquí?", "Esta calculadora trabaja con texto. Para un archivo, usa la orden crc32 en Linux o macOS, o 7-Zip en Windows (botón derecho, CRC SHA)."),
        ],
        "relacionadas": ["hash-sha256", "codificar-base64", "validar-json", "convertir-formato-texto"],
    },
{
        "slug": "tamano-base-datos-filas",
        "titulo": "Calculadora de tamaño de una tabla de base de datos",
        "titulo_seo": "Cuánto ocupa una tabla de base de datos según filas y columnas (PostgreSQL y MySQL)",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Estima cuánto ocupa una tabla de PostgreSQL o MySQL (InnoDB) según el número de filas, las columnas de cada tipo, la longitud media del texto y los índices.",
        "palabras": ["tamaño base de datos", "cuanto ocupa una tabla", "tamaño tabla postgresql", "tamaño tabla mysql", "estimar tamaño base de datos", "bytes por fila", "tamaño indice base de datos"],
        "intro": "Pon cuántas filas tendrá la tabla, cuántas columnas hay de cada tipo, la longitud media de los textos y cuántos índices tiene. Es una estimación para planificar el disco.",
        "campos": [
            {"id": "filas", "etiqueta": "Número de filas", "valor": 1000000, "paso": 1, "min": 0},
            {"id": "motor", "etiqueta": "Base de datos", "tipo": "opciones", "valor": "pg",
             "opciones": [("pg", "PostgreSQL"), ("my", "MySQL o MariaDB (InnoDB)")]},
            {"id": "ni", "etiqueta": "Columnas de enteros (int) o booleanos", "valor": 2, "paso": 1, "min": 0,
             "ayuda": "Cuenta cada booleano como un entero: es una aproximación por arriba."},
            {"id": "nb", "etiqueta": "Columnas de 8 bytes (bigint, double, fecha y hora)", "valor": 3, "paso": 1, "min": 0},
            {"id": "nt", "etiqueta": "Columnas de texto (varchar, text)", "valor": 2, "paso": 1, "min": 0},
            {"id": "lt", "etiqueta": "Longitud media de cada texto", "valor": 30, "paso": "any", "min": 0, "unidad": "caracteres",
             "ayuda": "Los acentos y la ñ ocupan 2 bytes en UTF-8; si hay muchos, súmalos aparte."},
            {"id": "idx", "etiqueta": "Índices además de la clave primaria", "valor": 2, "paso": 1, "min": 0},
        ],
        "calculo": r"""
if (!(v.filas >= 0)) return "Pon el número de filas.";
if (!(v.ni >= 0) || !(v.nb >= 0) || !(v.nt >= 0) || !(v.lt >= 0) || !(v.idx >= 0)) return "Los números de columnas y la longitud no pueden ser negativos.";
var pg = v.motor === "pg";
var cab = pg ? 28 : 20;
var fila = cab + 4 * v.ni + 8 * v.nb + v.nt * (v.lt + (pg ? 1 : 2));
var tabla = v.filas * fila / 0.9;
var porIdx = pg ? 24 : 30;
var indices = v.filas * porIdx / 0.9 * (v.idx + (pg ? 1 : 0));
var mb = function (b) { return b / 1048576; };
var out = [["Bytes por fila (aprox.)", fila, "int"], ["Tamaño de la tabla (MB)", mb(tabla), "num"],
           ["Tamaño de los índices (MB)", mb(indices), "num"], ["Total (MB)", mb(tabla + indices), "num"],
           ["Total (GB)", (tabla + indices) / 1073741824, "num"]];
out.push(["Nota", pg ? "En PostgreSQL la clave primaria es un índice aparte y ya está incluida en los índices." : "En InnoDB la tabla se guarda dentro de la clave primaria, así que no se cuenta como índice aparte.", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se estima</h2>
<p>Cada fila ocupa la suma de sus columnas más una cabecera fija del motor. Los tamaños aproximados son:</p>
<ul>
<li><strong>int</strong>: 4 bytes; <strong>bigint, double y timestamp</strong>: 8 bytes.</li>
<li><strong>Texto</strong>: los bytes del texto más 1 byte de longitud en PostgreSQL (textos cortos) o 1–2 en InnoDB.</li>
<li><strong>Cabecera por fila</strong>: unos 28 bytes en PostgreSQL (23 de cabecera alineados a 24 más 4 del puntero de la página) y unos 20 en InnoDB (5 de cabecera más 13 de los campos ocultos de transacción).</li>
</ul>
<code class="formula">Tabla ≈ filas × bytes por fila / 0,9<br>Cada índice ≈ filas × (24 a 30 bytes) / 0,9</code>
<p>El 0,9 representa el espacio libre que dejan las páginas (el factor de relleno). Los índices se calculan para una clave numérica de 8 bytes; un índice sobre una columna de texto ocupa más.</p>
<h2>Ejemplo</h2>
<p>Un millón de filas en PostgreSQL con 2 enteros, 3 columnas de 8 bytes y 2 textos de 30 caracteres: 28 + 8 + 24 + 2 × 31 = 122 bytes por fila. La tabla ocupa 1.000.000 × 122 / 0,9 = 135,6 millones de bytes, unos <strong>129 MB</strong>. La clave primaria y los dos índices suman unos 76 MB, así que el total ronda los 206 MB.</p>
<h2>Cómo interpretarlo</h2>
<p>Es un orden de magnitud para dimensionar el disco o el plan de la nube. El tamaño real depende del alineamiento de las columnas, de los valores nulos (que casi no ocupan), de las filas borradas que aún no se han limpiado y de la compresión. Para la cifra exacta, crea la tabla con datos de prueba y mira <code>pg_total_relation_size</code> en PostgreSQL o <code>information_schema.tables</code> en MySQL.</p>
""",
        "faq": [
            ("¿Cuánto ocupa un millón de filas?", "Depende de las columnas: con unas pocas columnas numéricas y algo de texto, entre 100 y 300 MB contando los índices. Con textos largos (descripciones, JSON) puede llegar a varios GB."),
            ("¿Por qué la base de datos ocupa más que lo calculado?", "Por las filas borradas o actualizadas que todavía no se han limpiado (VACUUM en PostgreSQL, OPTIMIZE TABLE en MySQL), los registros de transacciones y los índices sobre columnas de texto."),
            ("¿Los valores nulos ocupan espacio?", "Casi nada: PostgreSQL usa un bit por columna en la cabecera y no guarda el valor. Si muchas columnas son nulas, la tabla ocupará menos de lo calculado."),
        ],
        "relacionadas": ["coste-nube-almacenamiento", "raid-capacidad", "copia-seguridad-tiempo", "trafico-web-hosting"],
    },
    {
        "slug": "mtu-paquetes-sobrecarga",
        "titulo": "Calculadora de MTU: paquetes y sobrecarga de cabeceras",
        "titulo_seo": "MTU y MSS: cuántos paquetes y cuánta cabecera tiene un envío por red",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos paquetes hacen falta para enviar unos datos según la MTU, el tamaño útil de cada paquete (MSS), los bytes de cabecera y la eficiencia real.",
        "palabras": ["mtu", "mss", "calcular mtu", "sobrecarga cabeceras tcp", "cuantos paquetes", "eficiencia ethernet", "mtu 1500", "overhead tcp ip"],
        "intro": "Pon cuántos datos vas a enviar, la MTU de la red (1500 bytes en Ethernet normal) y el protocolo. Verás cuántos paquetes salen y qué parte del tráfico son cabeceras.",
        "campos": [
            {"id": "datos", "etiqueta": "Datos que se envían", "valor": 100, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de los datos", "tipo": "opciones", "valor": "1000000",
             "opciones": [("1000", "kB (miles de bytes)"), ("1000000", "MB (millones de bytes)"), ("1000000000", "GB (miles de millones de bytes)")]},
            {"id": "mtu", "etiqueta": "MTU", "valor": 1500, "paso": 1, "min": 68, "unidad": "bytes",
             "ayuda": "1500 en Ethernet y wifi; 1492 con PPPoE (fibra de muchos operadores); 9000 con tramas jumbo."},
            {"id": "cab", "etiqueta": "Protocolo", "tipo": "opciones", "valor": "40",
             "opciones": [("40", "TCP sobre IPv4 (40 bytes)"), ("52", "TCP sobre IPv4 con marcas de tiempo (52 bytes)"),
                          ("60", "TCP sobre IPv6 (60 bytes)"), ("72", "TCP sobre IPv6 con marcas de tiempo (72 bytes)"),
                          ("28", "UDP sobre IPv4 (28 bytes)"), ("48", "UDP sobre IPv6 (48 bytes)")]},
        ],
        "calculo": r"""
if (!(v.datos > 0)) return "Pon cuántos datos se envían.";
var cab = Number(v.cab);
if (!(v.mtu > cab)) return "La MTU tiene que ser mayor que las cabeceras (" + cab + " bytes).";
var bytes = v.datos * Number(v.u), mss = Math.floor(v.mtu) - cab;
var paq = Math.ceil(bytes / mss);
var cabTot = paq * cab, eth = paq * 38, cable = bytes + cabTot + eth;
return [["Carga útil por paquete (MSS)", mss, "int"], ["Paquetes necesarios", paq, "int"],
        ["Bytes de cabeceras IP y TCP/UDP", cabTot, "int"], ["Bytes de Ethernet (trama, preámbulo y pausa)", eth, "int"],
        ["Bytes totales en el cable", cable, "int"], ["Eficiencia (datos útiles / total)", bytes / cable * 100, "pct"],
        ["Sobrecarga sobre los datos", (cable - bytes) / bytes * 100, "pct"]];
""",
        "explicacion": """
<h2>MTU y MSS</h2>
<p>La <strong>MTU</strong> (unidad máxima de transmisión) es el tamaño máximo de un paquete IP en una red: 1500 bytes en Ethernet. Dentro de esos bytes van las cabeceras (20 de IPv4 o 40 de IPv6, más 20 de TCP u 8 de UDP) y el resto son datos. Esa parte útil se llama <strong>MSS</strong> en TCP.</p>
<code class="formula">MSS = MTU − cabeceras IP y TCP/UDP<br>Paquetes = datos / MSS (redondeando hacia arriba)</code>
<p>Además, cada paquete viaja dentro de una trama Ethernet que añade 38 bytes en el cable: 14 de cabecera, 4 de comprobación (FCS), 8 de preámbulo y 12 de pausa entre tramas.</p>
<h2>Ejemplo</h2>
<p>Enviar 100 MB por TCP sobre IPv4 con MTU 1500: el MSS es 1500 − 40 = 1460 bytes, así que hacen falta 100.000.000 / 1460 = <strong>68.494 paquetes</strong>. Cada uno ocupa 1500 + 38 = 1538 bytes en el cable, y la eficiencia es 1460 / 1538 = <strong>94,9 %</strong>. Por eso un enlace de 1 Gbit/s da como mucho unos 949 Mbit/s de datos útiles por TCP.</p>
<h2>Cómo interpretarlo</h2>
<p>Las marcas de tiempo de TCP (activadas por defecto en Linux y macOS) añaden 12 bytes por paquete. Con PPPoE la MTU baja a 1492 y con una VPN puede bajar más; si un paquete supera la MTU de algún tramo, se fragmenta o se pierde, y eso da cortes raros. Las tramas jumbo (MTU 9000) reducen la sobrecarga en redes locales, pero todos los equipos del camino tienen que admitirlas.</p>
""",
        "faq": [
            ("¿Qué MTU debo poner en mi router?", "Normalmente 1500. Si tu operador usa PPPoE, 1492. Solo conviene bajarla si hay problemas con una VPN o webs que no cargan del todo."),
            ("¿Qué diferencia hay entre MTU y MSS?", "La MTU es el tamaño total del paquete IP; el MSS es solo la parte de datos que cabe en un segmento TCP, sin las cabeceras IP y TCP."),
            ("¿Por qué no llego a la velocidad contratada en un test?", "En parte por las cabeceras: con MTU 1500, alrededor del 5 % del tráfico son cabeceras de IP, TCP y Ethernet, así que 1000 Mbit/s se quedan en unos 940–950 Mbit/s útiles."),
        ],
        "relacionadas": ["calculadora-subredes-ip", "latencia-distancia", "tiempo-descarga", "tiempo-transferencia-usb"],
    },
    {
        "slug": "complemento-a-dos",
        "titulo": "Calculadora de complemento a dos",
        "titulo_seo": "Complemento a dos: convertir números con signo a binario en 8, 16 o 32 bits",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Convierte un número decimal con signo a binario en complemento a dos (8, 16 o 32 bits) y al revés, con el valor hexadecimal y los pasos.",
        "palabras": ["complemento a dos", "complemento a 2", "binario con signo", "numero negativo en binario", "complemento a uno", "convertir complemento a dos a decimal"],
        "intro": "Elige si quieres pasar de decimal a binario o de binario a decimal, escribe el número y el número de bits.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres hacer", "tipo": "opciones", "valor": "dec",
             "opciones": [("dec", "Decimal a complemento a dos"), ("bin", "Complemento a dos a decimal")]},
            {"id": "num", "etiqueta": "Número", "tipo": "texto", "valor": "-5", "ejemplo": "-5 o 11111011",
             "segun": {"modo": {"dec": "Número decimal (puede ser negativo)", "bin": "Número binario (ceros y unos)"}}},
            {"id": "bits", "etiqueta": "Número de bits", "tipo": "opciones", "valor": "8",
             "opciones": [("4", "4 bits"), ("8", "8 bits"), ("16", "16 bits"), ("32", "32 bits")]},
        ],
        "calculo": r"""
var b = Number(v.bits), M = Math.pow(2, b), lim = M / 2;
var s = String(v.num).replace(/\s+/g, "");
var agrupa = function (t) { return t.replace(/(\d{4})(?=\d)/g, "$1 "); };
var n, u;
if (v.modo === "dec") {
  if (!/^[-+]?\d+$/.test(s)) return "Escribe un número entero, como -5 o 100.";
  n = Number(s);
  if (n < -lim || n > lim - 1) return "Con " + b + " bits solo caben números de " + (-lim) + " a " + (lim - 1) + ".";
  u = n < 0 ? n + M : n;
} else {
  if (!/^[01]+$/.test(s)) return "Escribe un número binario solo con ceros y unos.";
  if (s.length > b) return "El número tiene " + s.length + " bits; elige un tamaño de " + s.length + " bits o más.";
  u = parseInt(s, 2);
  n = u >= lim ? u - M : u;
}
var bin = u.toString(2); while (bin.length < b) bin = "0" + bin;
var hex = u.toString(16).toUpperCase(); while (hex.length < b / 4) hex = "0" + hex;
var out = [["Valor decimal con signo", n, "int"], ["Binario en complemento a dos", agrupa(bin), "texto"],
           ["Hexadecimal", "0x" + hex, "texto"], ["Mismo patrón leído sin signo", u, "int"]];
if (n < 0) {
  var pos = (-n).toString(2); while (pos.length < b) pos = "0" + pos;
  var inv = pos.replace(/[01]/g, function (c) { return c === "0" ? "1" : "0"; });
  out.push(["Paso 1: valor absoluto en binario", agrupa(pos), "texto"]);
  out.push(["Paso 2: invertir los bits (complemento a uno)", agrupa(inv), "texto"]);
  out.push(["Paso 3: sumar 1", agrupa(bin), "texto"]);
}
out.push(["Rango con " + b + " bits", (-lim) + " a " + (lim - 1), "texto"]);
return out;
""",
        "explicacion": """
<h2>Qué es el complemento a dos</h2>
<p>Es la forma en que casi todos los ordenadores guardan los números enteros con signo. El bit de la izquierda indica el signo (0 positivo, 1 negativo) y la suma funciona igual para positivos y negativos, sin circuitos especiales.</p>
<h2>Cómo se calcula un número negativo</h2>
<ol>
<li>Escribe el valor absoluto en binario con todos los bits.</li>
<li>Invierte cada bit (los 0 pasan a 1 y al revés): es el complemento a uno.</li>
<li>Suma 1.</li>
</ol>
<code class="formula">Con n bits: patrón de −x = 2ⁿ − x</code>
<p>Para leer un binario en complemento a dos: si el primer bit es 0, es positivo y se lee normal; si es 1, se resta 2ⁿ al valor sin signo.</p>
<h2>Ejemplo</h2>
<p>−5 en 8 bits: 5 es 0000 0101; invertido, 1111 1010; sumando 1, <strong>1111 1011</strong> (0xFB). Comprobación: 2⁸ − 5 = 251, que en binario es 1111 1011. Al revés, 1111 1011 leído sin signo es 251, y 251 − 256 = −5.</p>
<h2>Rangos</h2>
<p>Con n bits caben los números de −2ⁿ⁻¹ a 2ⁿ⁻¹ − 1: de −128 a 127 con 8 bits, de −32.768 a 32.767 con 16 y de −2.147.483.648 a 2.147.483.647 con 32. Hay un negativo más que positivos porque el cero ocupa un hueco de los «positivos».</p>
""",
        "faq": [
            ("¿Por qué se usa complemento a dos y no un bit de signo?", "Porque con complemento a dos solo hay un cero y la suma y la resta usan el mismo circuito que para números sin signo. Con un simple bit de signo habría +0 y −0 y sumar sería más complicado."),
            ("¿Qué pasa si me salgo del rango?", "Se produce un desbordamiento: en 8 bits, 127 + 1 da −128. Muchos lenguajes no avisan, así que hay que vigilar los tipos de las variables."),
            ("¿Cómo se pasa de 8 a 16 bits?", "Se copia el bit de signo hacia la izquierda (extensión de signo): −5 en 8 bits es 1111 1011 y en 16 bits es 1111 1111 1111 1011."),
        ],
        "relacionadas": ["binario-decimal-hexadecimal", "texto-a-binario", "permisos-chmod", "crc32-checksum"],
    },
    {
        "slug": "tiempo-carga-pagina-web",
        "titulo": "Calculadora de tiempo de carga de una página web",
        "titulo_seo": "Cuánto tarda en cargar una web según su peso, la conexión y la latencia",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Estima cuánto tarda en cargar una página web según lo que pesa, el número de archivos, la velocidad de la conexión, la latencia y el protocolo HTTP.",
        "palabras": ["tiempo de carga web", "cuanto tarda en cargar una web", "velocidad de carga pagina", "peso pagina web", "latencia carga web", "optimizar velocidad web"],
        "intro": "Pon lo que pesa la página (lo ves en las herramientas de desarrollo del navegador, pestaña Red), cuántos archivos carga y la conexión del visitante.",
        "campos": [
            {"id": "peso", "etiqueta": "Peso total de la página", "valor": 2.5, "paso": "any", "min": 0, "unidad": "MB"},
            {"id": "pet", "etiqueta": "Número de archivos (peticiones)", "valor": 70, "paso": 1, "min": 1},
            {"id": "vel", "etiqueta": "Velocidad de descarga del visitante", "valor": 50, "paso": "any", "min": 0, "unidad": "Mbit/s",
             "ayuda": "Un móvil con 4G normal da unos 20–50 Mbit/s; una fibra, 100 o más."},
            {"id": "rtt", "etiqueta": "Latencia (ida y vuelta)", "valor": 40, "paso": "any", "min": 0, "unidad": "ms",
             "ayuda": "Fibra en la misma región: 10–30 ms; 4G: 40–70 ms; servidor en otro continente: 100–200 ms."},
            {"id": "http", "etiqueta": "Protocolo", "tipo": "opciones", "valor": "2",
             "opciones": [("2", "HTTP/2 o HTTP/3 (lo habitual hoy)"), ("1", "HTTP/1.1 (servidores antiguos)")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon lo que pesa la página.";
if (!(v.vel > 0)) return "Pon la velocidad de la conexión.";
if (!(v.pet >= 1)) return "La página carga al menos un archivo.";
if (!(v.rtt >= 0)) return "La latencia no puede ser negativa.";
var desc = v.peso * 8 / v.vel;
var conex = 3 * v.rtt / 1000;
var rondas = v.http === "2" ? Math.min(3, Math.ceil(v.pet)) : 1 + Math.ceil((Math.ceil(v.pet) - 1) / 6);
var esp = rondas * v.rtt / 1000;
var tot = desc + conex + esp;
var maxPeso = Math.max(0, (3 - conex - esp) * v.vel / 8);
return [["Tiempo estimado de carga (s)", tot, "num"], ["Descarga de los datos (s)", desc, "num"],
        ["Conexión: DNS, TCP y cifrado (s)", conex, "num"], ["Esperas de las peticiones (s)", esp, "num"],
        ["Rondas de peticiones", rondas, "int"], ["Peso máximo para cargar en 3 s (MB)", maxPeso, "num"]];
""",
        "explicacion": """
<h2>Cómo se estima</h2>
<p>El tiempo de carga tiene dos partes: <strong>descargar los bytes</strong>, que depende de la velocidad, y <strong>esperar respuestas</strong>, que depende de la latencia (el tiempo de ida y vuelta, RTT).</p>
<code class="formula">Descarga (s) = peso (MB) × 8 / velocidad (Mbit/s)<br>Conexión ≈ 3 × RTT (DNS, TCP y TLS 1.3)<br>Esperas = rondas × RTT</code>
<p>Con <strong>HTTP/2 o HTTP/3</strong> todos los archivos van por una sola conexión a la vez, así que se cuentan unas 3 rondas: el HTML, luego el CSS y el JavaScript, y luego las imágenes y fuentes que estos piden. Con <strong>HTTP/1.1</strong> el navegador abre como mucho 6 conexiones por dominio, así que los archivos se piden de 6 en 6.</p>
<h2>Ejemplo</h2>
<p>Una página de 2,5 MB con 70 archivos, en un 4G de 50 Mbit/s y 40 ms de latencia: la descarga son 2,5 × 8 / 50 = 0,4 s; la conexión, 3 × 40 = 120 ms, y las 3 rondas, otros 120 ms. En total, unos <strong>0,64 segundos</strong>. Con HTTP/1.1 serían 13 rondas (520 ms) y la carga subiría a algo más de 1 segundo.</p>
<h2>Cómo interpretarlo</h2>
<p>Es un mínimo teórico de red: no cuenta lo que tarda el servidor en generar la página ni lo que tarda el navegador en ejecutar el JavaScript y pintar, que en móviles modestos puede ser más que la descarga. Tampoco cuenta el arranque lento de TCP, que penaliza los archivos grandes en conexiones con mucha latencia. Lo que muestra bien es qué pesa más en tu caso: si la descarga domina, reduce el peso (imágenes en WebP o AVIF); si dominan las esperas, reduce archivos y usa una CDN cercana.</p>
""",
        "faq": [
            ("¿Cuánto debería tardar en cargar una web?", "Google recomienda que el elemento principal se vea en menos de 2,5 segundos (el indicador LCP). Por encima de 3 segundos en móvil, muchos visitantes se van."),
            ("¿Qué pesa más, la velocidad o la latencia?", "En fibra rápida, casi siempre la latencia y el número de rondas; en móviles lentos, el peso de la página. Una CDN reduce la latencia; comprimir imágenes reduce el peso."),
            ("¿Dónde veo el peso de mi página?", "En el navegador: pulsa F12, abre la pestaña Red (Network) y recarga. Abajo aparecen el número de peticiones y los MB transferidos."),
        ],
        "relacionadas": ["peso-imagen-web", "trafico-web-hosting", "latencia-distancia", "velocidad-internet-necesaria"],
    },
    {
        "slug": "consumo-impresora-3d",
        "titulo": "Calculadora de coste de una impresión 3D",
        "titulo_seo": "Cuánto cuesta imprimir en 3D: filamento, luz y desgaste de la impresora",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula lo que cuesta una pieza impresa en 3D: el filamento según los gramos, la electricidad de las horas de impresión, el desgaste y un margen por fallos.",
        "palabras": ["coste impresion 3d", "cuanto cuesta imprimir en 3d", "precio impresion 3d", "consumo impresora 3d", "calculadora filamento", "coste filamento pla", "cuanta luz gasta una impresora 3d"],
        "intro": "Pon los gramos y las horas que te da el programa laminador (Cura, PrusaSlicer, Bambu Studio…), el precio de tu bobina y el de tu luz.",
        "campos": [
            {"id": "g", "etiqueta": "Filamento de la pieza", "valor": 50, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "pb", "etiqueta": "Precio de la bobina", "valor": 20, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "gb", "etiqueta": "Peso de la bobina", "valor": 1000, "paso": "any", "min": 1, "unidad": "g"},
            {"id": "h", "etiqueta": "Horas de impresión", "valor": 4, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "w", "etiqueta": "Consumo medio de la impresora", "valor": 120, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Una impresora de filamento doméstica gasta de media unos 80–150 W con PLA; con la cama a más temperatura (ABS, PETG), más."},
            {"id": "kwh", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh",
             "ayuda": "Mira el precio del kWh en tu factura."},
            {"id": "des", "etiqueta": "Desgaste y mantenimiento por hora", "valor": 0.05, "paso": "any", "min": 0, "unidad": "€/h",
             "ayuda": "Boquillas, correas, cama… Si no lo sabes, deja 0,05 € o pon 0."},
            {"id": "fallo", "etiqueta": "Margen por impresiones fallidas", "valor": 10, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.g >= 0) || !(v.pb >= 0) || !(v.gb > 0)) return "Revisa los gramos y el precio y peso de la bobina.";
if (!(v.h >= 0) || !(v.w >= 0) || !(v.kwh >= 0) || !(v.des >= 0) || !(v.fallo >= 0)) return "Los valores no pueden ser negativos.";
var fil = v.g * v.pb / v.gb, kwh = v.w * v.h / 1000, luz = kwh * v.kwh, des = v.des * v.h;
var sub = fil + luz + des, tot = sub * (1 + v.fallo / 100);
return [["Coste total de la pieza (€)", tot, "eur"], ["Filamento (€)", fil, "eur"], ["Electricidad (€)", luz, "eur"],
        ["Desgaste (€)", des, "eur"], ["Margen por fallos (€)", tot - sub, "eur"],
        ["Energía consumida (kWh)", kwh, "num"], ["Coste por hora de impresión (€/h)", v.h > 0 ? tot / v.h : 0, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Filamento = gramos × precio de la bobina / gramos de la bobina<br>Luz = vatios × horas / 1000 × precio del kWh<br>Total = (filamento + luz + desgaste) × (1 + % de fallos)</code>
<p>El laminador te dice los gramos y el tiempo de cada pieza. El consumo de la impresora no es el de la etiqueta de la fuente (que suele ser 250–350 W), sino la media real: la cama y el fusor consumen mucho al calentar y luego solo a ratos para mantener la temperatura.</p>
<h2>Ejemplo</h2>
<p>Una pieza de 50 g de PLA de una bobina de 1 kg que cuesta 20 €, impresa en 4 horas a 120 W con la luz a 0,15 €/kWh: filamento 50 × 20 / 1000 = 1,00 €; luz 0,48 kWh × 0,15 = 0,07 €; desgaste 4 × 0,05 = 0,20 €. Suma 1,27 € y, con un 10 % por fallos, <strong>1,40 €</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>En la mayoría de piezas, el filamento es lo que más pesa y la luz casi no cuenta. En impresiones muy largas y ligeras (piezas grandes con poco relleno) la luz y el desgaste ganan importancia. Si vendes piezas, añade además tu tiempo de preparación y acabado, que no está en este cálculo.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta una impresora 3D?", "Una impresora de filamento doméstica gasta de media unos 0,1 kWh por hora con PLA. Una impresión de 10 horas consume alrededor de 1 kWh, unos céntimos de euro."),
            ("¿Cuánto cuesta un gramo de filamento?", "Con una bobina de 1 kg a 20 €, 2 céntimos por gramo. Los filamentos técnicos (nailon, fibra de carbono) pueden costar el doble o el triple."),
            ("¿Qué margen de fallos pongo?", "Con una impresora bien ajustada, un 5–10 %. Para piezas grandes, con soportes complicados o materiales difíciles como el ABS, mejor un 15–20 %."),
        ],
        "relacionadas": ["consumo-ordenador", "coste-electrico-servidor", "tiempo-render-video", "autonomia-sai"],
    },
    {
        "slug": "resistencia-led",
        "titulo": "Calculadora de resistencia para un LED",
        "titulo_seo": "Qué resistencia poner a un LED: valor en ohmios y potencia",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la resistencia que necesita un LED o varios en serie según la tensión de la fuente, la del LED y la corriente, con el valor comercial y los vatios.",
        "palabras": ["resistencia led", "que resistencia poner a un led", "calculadora resistencia led", "resistencia led 5v", "resistencia led 12v", "led arduino resistencia", "resistencia limitadora led"],
        "intro": "Pon la tensión de la fuente o la pila, la tensión del LED (depende del color) y la corriente que quieres que pase. Si conectas varios LED en serie, indícalo.",
        "campos": [
            {"id": "vs", "etiqueta": "Tensión de alimentación", "valor": 5, "paso": "any", "min": 0, "unidad": "V"},
            {"id": "vf", "etiqueta": "Tensión del LED (caída directa)", "valor": 2, "paso": "any", "min": 0, "unidad": "V",
             "ayuda": "Valores típicos: rojo 1,8–2,2 V; amarillo y naranja 2,0–2,2 V; verde 2,0–3,3 V; azul y blanco 2,8–3,6 V. Mira la hoja de datos de tu LED."},
            {"id": "ma", "etiqueta": "Corriente del LED", "valor": 20, "paso": "any", "min": 0, "unidad": "mA",
             "ayuda": "La mayoría de LED de 3 y 5 mm aguantan 20 mA; con 5–10 mA ya lucen bastante."},
            {"id": "n", "etiqueta": "LED en serie", "valor": 1, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.vs > 0) || !(v.vf > 0)) return "Pon la tensión de alimentación y la del LED.";
if (!(v.ma > 0)) return "Pon la corriente del LED.";
var n = Math.floor(v.n);
if (!(n >= 1)) return "Pon al menos un LED.";
var caida = v.vs - n * v.vf;
if (!(caida > 0)) return "La alimentación (" + v.vs + " V) no llega para " + n + " LED de " + v.vf + " V en serie: necesitas más de " + (n * v.vf) + " V.";
var i = v.ma / 1000, r = caida / i;
var e12 = [1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2, 10];
var dec = Math.pow(10, Math.floor(Math.log(r) / Math.LN10 + 1e-9)), m = r / dec, rc = 10 * dec;
for (var k = 0; k < e12.length; k++) { if (e12[k] >= m - 1e-9) { rc = e12[k] * dec; break; } }
rc = Math.round(rc * 1000) / 1000;
var ireal = caida / rc, p = ireal * ireal * rc;
var pots = [[0.125, "1/8 W"], [0.25, "1/4 W"], [0.5, "1/2 W"], [1, "1 W"], [2, "2 W"], [5, "5 W"]], pr = "más de 5 W: reduce la corriente o usa otra fuente";
for (var j = 0; j < pots.length; j++) { if (pots[j][0] >= 2 * p) { pr = pots[j][1]; break; } }
return [["Resistencia exacta (Ω)", r, "num"], ["Resistencia comercial (serie E12) (Ω)", rc, "num"],
        ["Corriente real con esa resistencia (mA)", ireal * 1000, "num"], ["Potencia que disipa la resistencia (W)", p, "num"],
        ["Potencia mínima recomendada de la resistencia", pr, "texto"], ["Potencia de cada LED (W)", v.vf * ireal, "num"]];
""",
        "explicacion": """
<h2>Por qué hace falta una resistencia</h2>
<p>Un LED no limita su propia corriente: si lo conectas directamente a una fuente con más tensión que la suya, la corriente se dispara y se quema en segundos. La resistencia en serie absorbe la tensión que sobra y fija la corriente.</p>
<code class="formula">R = (V alimentación − n × V LED) / I<br>Potencia en la resistencia = I² × R</code>
<p>Se usa la ley de Ohm con la tensión que queda después de los LED. El resultado se redondea al valor comercial inmediatamente <strong>superior</strong> de la serie E12 (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82 y sus múltiplos), para que la corriente quede igual o un poco por debajo de la elegida. Para la potencia, se recomienda una resistencia que aguante al menos el doble de lo que disipa.</p>
<h2>Ejemplo</h2>
<p>Un LED rojo de 2 V a 20 mA con una fuente de 5 V (un Arduino, por ejemplo): R = (5 − 2) / 0,020 = <strong>150 Ω</strong>, que es un valor comercial. Disipa 0,02² × 150 = 0,06 W, así que basta una resistencia de 1/8 W o la típica de 1/4 W.</p>
<h2>Cómo interpretarlo</h2>
<p>La tensión del LED varía entre unidades y con la temperatura, así que la corriente real puede variar algo. Con 12 V o más, la resistencia disipa bastante: conectar varios LED en serie aprovecha mejor la energía. Para LED de potencia (1 W o más) se usa un driver de corriente constante, no una resistencia.</p>
""",
        "faq": [
            ("¿Qué resistencia pongo a un LED con 5 V?", "Para un LED rojo o amarillo a 20 mA, 150 Ω; para uno blanco o azul de unos 3,2 V, 90 Ω exactos, es decir, 100 Ω comercial. Con 220 Ω lucen algo menos pero duran más."),
            ("¿Y con 12 V?", "Un LED blanco de 3,2 V a 20 mA necesita (12 − 3,2) / 0,02 = 440 Ω, es decir, 470 Ω comercial. Disipa unos 0,16 W, así que mejor una de 1/2 W para ir con margen."),
            ("¿Puedo poner varios LED en paralelo con una sola resistencia?", "No es recomendable: como sus tensiones no son idénticas, uno se lleva más corriente que los demás y se estropea antes. Pon una resistencia para cada LED o conéctalos en serie."),
        ],
        "relacionadas": ["ley-de-ohm", "codigo-colores-resistencias", "resistencias-serie-paralelo", "divisor-de-tension"],
    },
    {
        "slug": "tasa-compresion-zip",
        "titulo": "Calculadora de compresión de archivos ZIP: tamaño y ahorro",
        "titulo_seo": "Tasa de compresión de un ZIP: cuánto ocupa comprimido y porcentaje de ahorro",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la tasa de compresión y el porcentaje de ahorro de un archivo ZIP, o estima cuánto ocupará comprimido según el tipo de archivo.",
        "palabras": ["tasa de compresion", "cuanto ocupa un zip", "porcentaje de compresion", "ratio de compresion calculadora", "comprimir archivo cuanto reduce", "zip reduce tamaño"],
        "intro": "Pon el tamaño original y el comprimido para saber cuánto has ahorrado, o pon solo el original y el tipo de archivo para estimar cuánto ocupará el ZIP.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres hacer?", "tipo": "opciones", "valor": "real",
             "opciones": [("real", "Calcular la compresión con los dos tamaños"), ("est", "Estimar el tamaño comprimido")]},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "MB",
             "opciones": [("KB", "KB"), ("MB", "MB"), ("GB", "GB")]},
            {"id": "o", "etiqueta": "Tamaño original", "valor": 100, "paso": "any", "min": 0},
            {"id": "c", "etiqueta": "Tamaño comprimido", "valor": 25, "paso": "any", "min": 0,
             "segun": {"modo": {"est": None}}},
            {"id": "tipo", "etiqueta": "Tipo de archivo", "tipo": "opciones", "valor": "75",
             "opciones": [("75", "Texto, código, CSV, JSON o HTML (ahorro ~75 %)"), ("90", "Registros (logs) muy repetitivos (~90 %)"),
                          ("50", "Programas y ejecutables (~50 %)"), ("60", "Imágenes BMP o TIFF sin comprimir (~60 %)"),
                          ("15", "Audio WAV sin comprimir (~15 %)"), ("10", "Documentos de Office o PDF (~10 %)"),
                          ("2", "JPG, PNG, MP3, MP4 u otro ZIP (~2 %)")],
             "segun": {"modo": {"real": None}}},
        ],
        "calculo": r"""
if (!(v.o > 0)) return "Pon el tamaño original.";
var c;
if (v.modo === "real") { if (!(v.c > 0)) return "Pon el tamaño comprimido."; c = v.c; }
else c = v.o * (1 - Number(v.tipo) / 100);
var ah = (1 - c / v.o) * 100;
var out = [["Ahorro de espacio (%)", ah, "pct"], ["Tasa de compresión (original : comprimido)", v.o / c, "num"],
           ["Tamaño comprimido (" + v.u + ")", c, "num"], ["Espacio ahorrado (" + v.u + ")", v.o - c, "num"],
           ["El ZIP ocupa del original (%)", c / v.o * 100, "pct"]];
if (c > v.o) out.push(["Aviso", "El comprimido ocupa más que el original: el archivo ya estaba comprimido", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La tasa de compresión compara el tamaño original con el comprimido. El ahorro es la parte del tamaño que desaparece.</p>
<code class="formula">Tasa = tamaño original / tamaño comprimido<br>Ahorro (%) = (1 − comprimido / original) × 100</code>
<p>Para estimar, la calculadora usa ahorros típicos del formato ZIP (algoritmo Deflate) con cada tipo de archivo. Los ficheros con mucha repetición, como el texto y los registros, se comprimen muchísimo. Los que ya están comprimidos (JPG, PNG, MP3, MP4, DOCX o XLSX, que por dentro son un ZIP) apenas se reducen.</p>
<h2>Ejemplo</h2>
<p>Una carpeta de 100 MB de archivos CSV que queda en un ZIP de 25 MB tiene una tasa de compresión de 100 / 25 = <strong>4 : 1</strong> y un ahorro del <strong>75 %</strong>: se han ganado 75 MB.</p>
<h2>Cómo interpretarlo</h2>
<p>Las estimaciones son orientativas: cada archivo se comprime distinto según su contenido. Formatos como 7z o zstd con alta compresión suelen ahorrar algo más que el ZIP en texto, a cambio de tardar más. Si quieres enviar fotos o vídeos, comprimirlos en ZIP solo sirve para juntarlos en un archivo: para que ocupen menos hay que bajar su calidad o resolución.</p>
""",
        "faq": [
            ("¿Por qué mi ZIP ocupa casi lo mismo?", "Porque los archivos ya estaban comprimidos: fotos JPG, vídeos MP4, música MP3 o documentos de Office. El ZIP no puede sacar más repetición de ellos."),
            ("¿Qué significa una tasa de 4 : 1?", "Que el archivo comprimido ocupa la cuarta parte del original, es decir, un ahorro del 75 %."),
            ("¿Se pierde calidad al comprimir en ZIP?", "No: el ZIP es una compresión sin pérdidas y, al descomprimir, recuperas los archivos exactamente iguales."),
        ],
        "relacionadas": ["tiempo-transferencia-usb", "coste-nube-almacenamiento", "peso-imagen-web", "copia-seguridad-tiempo"],
    },
    {
        "slug": "tiempo-carga-bateria-powerbank",
        "titulo": "Calculadora de batería externa: cuántas cargas da al móvil",
        "titulo_seo": "Cuántas cargas da una batería externa (powerbank) según los mAh",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántas veces carga una batería externa tu móvil según los mAh y la tensión de las dos baterías, las pérdidas y el tiempo de cada carga.",
        "palabras": ["cuantas cargas da un powerbank", "bateria externa 10000 mah cuantas cargas", "powerbank mah calculadora", "wh de un powerbank", "bateria externa cargas movil", "20000 mah cuantas cargas"],
        "intro": "Pon los mAh de la batería externa y los de tu móvil. Los mAh no se pueden dividir sin más: la calculadora pasa todo a Wh y descuenta las pérdidas.",
        "campos": [
            {"id": "pb", "etiqueta": "Capacidad de la batería externa", "valor": 10000, "paso": "any", "min": 0, "unidad": "mAh"},
            {"id": "vpb", "etiqueta": "Tensión de las celdas de la batería externa", "valor": 3.7, "paso": "any", "min": 0, "unidad": "V",
             "ayuda": "Casi todas usan celdas de litio de 3,6–3,7 V; viene en la etiqueta junto a los mAh o los Wh."},
            {"id": "mo", "etiqueta": "Batería del móvil", "valor": 5000, "paso": "any", "min": 0, "unidad": "mAh"},
            {"id": "vmo", "etiqueta": "Tensión de la batería del móvil", "valor": 3.85, "paso": "any", "min": 0, "unidad": "V",
             "ayuda": "La mayoría de los móviles actuales tienen 3,85–3,89 V."},
            {"id": "ren", "etiqueta": "Rendimiento total de la carga", "valor": 70, "paso": "any", "min": 1, "max": 100, "unidad": "%",
             "ayuda": "Se pierde energía al subir la tensión a 5–9 V, en el cable y al cargar el móvil. Lo normal es un 60–80 %."},
            {"id": "w", "etiqueta": "Potencia de carga", "valor": 20, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "La menor entre la salida de la batería externa y lo que admite tu móvil."},
        ],
        "calculo": r"""
if (!(v.pb > 0) || !(v.vpb > 0)) return "Pon la capacidad y la tensión de la batería externa.";
if (!(v.mo > 0) || !(v.vmo > 0)) return "Pon la capacidad y la tensión de la batería del móvil.";
if (!(v.ren > 0) || v.ren > 100) return "El rendimiento tiene que estar entre 1 % y 100 %.";
if (!(v.w > 0)) return "Pon la potencia de carga.";
var whp = v.pb * v.vpb / 1000, whm = v.mo * v.vmo / 1000, util = whp * v.ren / 100;
return [["Cargas completas del móvil", util / whm, "num"], ["Energía de la batería externa (Wh)", whp, "num"],
        ["Energía útil que llega al móvil (Wh)", util, "num"], ["Energía de la batería del móvil (Wh)", whm, "num"],
        ["mAh que llegan a la batería del móvil", util / v.vmo * 1000, "int"],
        ["Tiempo orientativo de una carga de 0 a 100 % (min)", whm / 0.9 / v.w * 1.25 * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los mAh solo se pueden comparar si las dos baterías tienen la misma tensión. Por eso se pasa todo a energía (Wh), que es lo que de verdad se traspasa, y se descuentan las pérdidas: la batería externa sube la tensión de sus celdas a 5 V o más para el cable USB y el móvil la vuelve a bajar para cargar su batería.</p>
<code class="formula">Wh = mAh × V / 1000<br>Cargas = Wh de la batería externa × rendimiento / Wh del móvil</code>
<p>El tiempo de carga es orientativo: se calcula con la potencia indicada, un 90 % de rendimiento en el cargador del móvil y un 25 % más de tiempo porque el último tramo, del 80 al 100 %, se carga más despacio.</p>
<h2>Ejemplo</h2>
<p>Una batería externa de 10 000 mAh a 3,7 V guarda 37 Wh. Con un 70 % de rendimiento llegan al móvil unos 25,9 Wh. Un móvil de 5000 mAh a 3,85 V tiene 19,25 Wh, así que la batería externa da <strong>unas 1,35 cargas completas</strong>, no las 2 que saldrían dividiendo los mAh.</p>
<h2>Cómo interpretarlo</h2>
<p>Si vas a viajar en avión, fíjate en los Wh de la batería externa: las aerolíneas ponen sus límites en Wh y en dónde llevarla, y las normas están cambiando; consúltalo con tu aerolínea antes de volar. Las baterías pierden capacidad con los años y con el frío, así que una batería vieja dará menos cargas.</p>
""",
        "faq": [
            ("¿Cuántas cargas da un powerbank de 10 000 mAh?", "Unas 1,3 o 1,5 cargas de un móvil de 5000 mAh, y unas 2 de un móvil de 3500 mAh. Nunca las que salen dividiendo los mAh, por las pérdidas y la diferencia de tensión."),
            ("¿Y uno de 20 000 mAh?", "Con las mismas condiciones, unas 2,7 cargas de un móvil de 5000 mAh."),
            ("¿Cómo paso de mAh a Wh?", "Multiplica los mAh por la tensión de las celdas y divide entre 1000: 10 000 mAh a 3,7 V son 37 Wh."),
        ],
        "relacionadas": ["ciclos-carga-bateria-vida", "duracion-bateria-portatil", "dimensionar-bateria-portatil", "autonomia-sai"],
    },
    {
        "slug": "coste-energia-mineria-gpu",
        "titulo": "Calculadora de consumo y coste eléctrico de una tarjeta gráfica 24 horas",
        "titulo_seo": "Consumo y coste de la luz de una tarjeta gráfica (GPU) encendida 24 horas",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y lo que cuesta en la factura de la luz tener una o varias tarjetas gráficas trabajando 24 horas, minando o con IA, y el beneficio.",
        "palabras": ["consumo tarjeta grafica 24 horas", "coste electrico mineria", "cuanto gasta minar", "consumo gpu kwh", "rentabilidad mineria luz", "coste luz gpu ia"],
        "intro": "Pon cuántas tarjetas gráficas tienes, cuánto consume cada una a plena carga y el precio de la luz. Si sabes lo que ganas al día, la calculadora te dice el beneficio.",
        "campos": [
            {"id": "n", "etiqueta": "Número de tarjetas gráficas", "valor": 1, "paso": 1, "min": 1},
            {"id": "w", "etiqueta": "Consumo de cada tarjeta a plena carga", "valor": 250, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Mírala con el programa de la tarjeta o un medidor de enchufe. Una gráfica de gama media consume 150–250 W; una de gama alta, 300–450 W."},
            {"id": "resto", "etiqueta": "Consumo del resto del equipo", "valor": 80, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Placa, procesador, discos y ventiladores: 50–120 W en un equipo normal."},
            {"id": "ef", "etiqueta": "Eficiencia de la fuente de alimentación", "valor": 90, "paso": "any", "min": 50, "max": 100, "unidad": "%",
             "ayuda": "80 Plus Bronze: ~85 %; Gold: ~90 %; Platinum: ~92 %."},
            {"id": "h", "etiqueta": "Horas al día", "valor": 24, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "ing", "etiqueta": "Ingresos al día (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.n >= 1) || !(v.w >= 0) || !(v.resto >= 0) || v.n * v.w + v.resto <= 0) return "Pon el consumo de las tarjetas y del resto del equipo.";
if (!(v.ef >= 50) || v.ef > 100) return "La eficiencia de la fuente tiene que estar entre 50 % y 100 %.";
if (!(v.h > 0) || v.h > 24) return "Las horas al día tienen que estar entre 0 y 24.";
if (!(v.p >= 0)) return "Pon el precio de la luz.";
var pared = (v.n * v.w + v.resto) / (v.ef / 100), kd = pared * v.h / 1000, cd = kd * v.p;
var out = [["Consumo en el enchufe (W)", pared, "int"], ["Energía al día (kWh)", kd, "num"], ["Energía al mes, 30 días (kWh)", kd * 30, "num"],
           ["Energía al año (kWh)", kd * 365, "int"], ["Coste al día", cd, "eur"], ["Coste al mes", cd * 30, "eur"], ["Coste al año", cd * 365, "eur"]];
if (v.ing > 0) out.push(["Beneficio al día", v.ing - cd, "eur"], ["Beneficio al mes", (v.ing - cd) * 30, "eur"],
                        ["La luz se come de los ingresos (%)", cd / v.ing * 100, "pct"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suma lo que consumen las tarjetas gráficas y el resto del ordenador, y se divide entre la eficiencia de la fuente, porque la fuente pierde una parte en calor: lo que marca el enchufe es más que lo que consumen las piezas.</p>
<code class="formula">Consumo en el enchufe (W) = (tarjetas × W por tarjeta + resto) / eficiencia<br>kWh al día = W × horas / 1000 · Coste = kWh × precio</code>
<h2>Ejemplo</h2>
<p>Una tarjeta de 250 W y un equipo de 80 W con una fuente del 90 %: (250 + 80) / 0,9 = 367 W en el enchufe. En 24 horas son 8,8 kWh, es decir, <strong>1,32 € al día</strong> a 0,15 €/kWh: unos 40 € al mes y 482 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>Si tus ingresos por minar o alquilar la tarjeta no superan con margen el coste de la luz, no compensa: además del consumo, la tarjeta se desgasta y el calor puede subir el gasto en aire acondicionado en verano. Bajar el límite de potencia de la tarjeta (undervolt) suele reducir mucho el consumo perdiendo poco rendimiento. Usa el precio del kWh de tu factura, con impuestos; si tienes tarifa por horas, pon el precio medio de las horas en que funciona.</p>
""",
        "faq": [
            ("¿Cuánto gasta una tarjeta gráfica encendida todo el día?", "Una gráfica de 250 W con el resto del equipo, unos 8–9 kWh al día: a 0,15 €/kWh, de 1,2 a 1,4 € diarios y unos 40 € al mes."),
            ("¿Cómo sé lo que consume mi tarjeta?", "Los programas de la tarjeta (o herramientas como HWiNFO) muestran el consumo en vatios. Lo más fiable es un medidor de enchufe, que mide todo el equipo."),
            ("¿Compensa minar en casa?", "Depende de lo que ganes al día frente al precio de tu luz. Pon tus ingresos en la calculadora: si la luz se come casi todo, no compensa el desgaste de la tarjeta."),
        ],
        "relacionadas": ["consumo-ordenador", "coste-electrico-servidor", "fuente-alimentacion-pc", "precio-por-token-ia"],
    },
    {
        "slug": "consumo-aparatos-en-espera",
        "titulo": "Calculadora del consumo de los aparatos en espera (stand-by)",
        "titulo_seo": "Cuánto gastan el router, la tele y los aparatos en modo espera al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros al año que gastan el router, la tele, el decodificador, la consola y los cargadores enchufados en modo espera.",
        "palabras": ["consumo stand by", "cuanto gasta un aparato en espera", "consumo router al año", "consumo fantasma electricidad", "gasto tele en standby", "consumo modo espera"],
        "intro": "Pon los vatios que consumen tus aparatos cuando no los usas (vienen en la etiqueta o en el manual, o puedes medirlos con un enchufe medidor) y el precio de tu luz.",
        "campos": [
            {"id": "rou", "etiqueta": "Router y ONT de fibra (encendidos todo el día)", "valor": 12, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "tv", "etiqueta": "Televisores en espera", "valor": 1, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "dec", "etiqueta": "Decodificador o reproductor en espera", "valor": 6, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "con", "etiqueta": "Consola en reposo", "valor": 3, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "pc", "etiqueta": "Ordenador, monitor e impresora apagados", "valor": 3, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "coc", "etiqueta": "Microondas, horno y otros aparatos con reloj", "valor": 3, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "car", "etiqueta": "Cargadores y altavoces enchufados", "valor": 2, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "hor", "etiqueta": "Horas al día que los aparatos están en espera", "valor": 20, "paso": "any", "min": 0, "max": 24, "unidad": "h",
             "ayuda": "Las horas que no los usas. El router se cuenta siempre 24 horas."},
            {"id": "pre", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh",
             "ayuda": "Mira el precio del kWh en tu factura, con impuestos."},
        ],
        "calculo": r"""
if (!(v.hor >= 0) || v.hor > 24) return "Las horas en espera tienen que estar entre 0 y 24.";
var otros = v.tv + v.dec + v.con + v.pc + v.coc + v.car;
if (!(otros >= 0) || !(v.rou >= 0)) return "Los vatios no pueden ser negativos.";
var kRou = v.rou * 24 * 365 / 1000;
var kOtr = otros * v.hor * 365 / 1000;
var k = kRou + kOtr;
return [["Consumo al año en espera (kWh)", k, "num"],
        ["Coste al año (€)", k * v.pre, "eur"],
        ["Coste al mes (€)", k * v.pre / 12, "eur"],
        ["Del router (kWh/año)", kRou, "num"],
        ["Del resto de aparatos en espera (kWh/año)", kOtr, "num"],
        ["Ahorro al año apagando con regleta los aparatos en espera (€)", kOtr * v.pre, "eur"],
        ["Potencia total en espera (W)", v.rou + otros, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un aparato que consume 1 vatio durante una hora gasta 1 vatio-hora. Se multiplican los vatios de cada aparato por las horas al día que pasa en espera y por los 365 días del año, y se pasa a kilovatios-hora dividiendo entre 1000:</p>
<code class="formula">kWh al año = vatios × horas al día × 365 / 1000<br>Coste = kWh × precio del kWh</code>
<p>El router y la ONT de fibra se cuentan las 24 horas, porque casi nunca se apagan.</p>
<h2>Ejemplo</h2>
<p>Con los valores de ejemplo, el router gasta 12 × 24 × 365 / 1000 = 105 kWh al año. El resto suma 18 W que, durante 20 horas al día, son 131 kWh. En total, <strong>236 kWh al año</strong>, unos 35 € con la luz a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>Los aparatos modernos gastan muy poco en espera, normalmente menos de 1 W; los que más gastan son los decodificadores, los equipos antiguos y los que tienen pantalla o luces encendidas. Para saber el consumo real, un enchufe medidor cuesta poco y te da el dato exacto. Conectar la tele, el decodificador y la consola a una regleta con interruptor y apagarla por la noche elimina casi todo ese gasto.</p>
""",
        "faq": [
            ("¿Cuánto gasta un router al año?", "Un router con ONT de fibra de unos 10–15 W gasta entre 90 y 130 kWh al año encendido todo el día: unos 13–20 € con la luz a 0,15 €/kWh."),
            ("¿Cuánto gasta una tele en modo espera?", "Una tele moderna, menos de 1 W: unos 7 kWh al año, alrededor de 1 €. Las antiguas o con funciones de encendido rápido pueden gastar bastante más."),
            ("¿Merece la pena desenchufar los aparatos?", "Para los aparatos modernos, el ahorro es pequeño, pero entre todos los de una casa puede suponer de 20 a 50 € al año. Una regleta con interruptor lo hace cómodo."),
        ],
        "relacionadas": ["consumo-ordenador", "consumo-impresora-3d", "coste-electrico-servidor", "autonomia-sai"],
    },
    {
        "slug": "almacenamiento-nas-anios",
        "titulo": "Calculadora de capacidad de un NAS: cuántos TB necesito",
        "titulo_seo": "Cuántos TB necesita mi NAS según lo que guardo cada mes, los años y el RAID",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la capacidad útil que necesitas en tu NAS y el tamaño de cada disco según lo que ya tienes, lo que guardas cada mes, los años y el tipo de RAID.",
        "palabras": ["cuantos tb necesito nas", "capacidad nas calculadora", "tamaño discos nas raid 5", "nas para fotos cuantos tb", "dimensionar nas", "discos nas raid 1"],
        "intro": "Pon lo que ya ocupan tus datos, lo que añades cada mes y para cuántos años quieres que te dure el NAS. Elige el RAID y cuántos discos tendrá.",
        "campos": [
            {"id": "act", "etiqueta": "Datos que ya tienes", "valor": 2, "paso": "any", "min": 0, "unidad": "TB"},
            {"id": "mes", "etiqueta": "Datos nuevos cada mes", "valor": 100, "paso": "any", "min": 0, "unidad": "GB",
             "ayuda": "Un móvil que hace muchas fotos y vídeos genera de 20 a 50 GB al mes; una cámara de fotos o de vídeo, bastante más."},
            {"id": "an", "etiqueta": "Años que quieres que te dure", "valor": 5, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "lib", "etiqueta": "Espacio libre que quieres dejar", "valor": 20, "paso": "any", "min": 0, "max": 90, "unidad": "%",
             "ayuda": "Conviene no llenar el NAS más del 80 %: va más lento y no queda sitio para instantáneas."},
            {"id": "raid", "etiqueta": "Tipo de RAID", "tipo": "opciones", "valor": "r5",
             "opciones": [("r0", "Sin RAID o JBOD (sin protección)"), ("r1", "RAID 1: espejo de 2 discos"), ("r5", "RAID 5 o SHR: aguanta 1 disco roto"),
                          ("r6", "RAID 6 o SHR-2: aguanta 2 discos rotos"), ("r10", "RAID 10: espejos por parejas")]},
            {"id": "n", "etiqueta": "Número de discos", "valor": 4, "paso": 1, "min": 1,
             "segun": {"raid": {"r0": "Número de discos", "r1": None, "r5": "Número de discos", "r6": "Número de discos", "r10": "Número de discos"}}},
        ],
        "calculo": r"""
if (!(v.act >= 0) || !(v.mes >= 0) || !(v.an >= 0)) return "Los datos no pueden ser negativos.";
if (!(v.lib >= 0) || v.lib >= 100) return "El espacio libre tiene que estar entre 0 y 99 %.";
var n = v.raid === "r1" ? 2 : Math.round(v.n);
var dd;
if (v.raid === "r0") { if (n < 1) return "Pon al menos 1 disco."; dd = n; }
else if (v.raid === "r1") dd = 1;
else if (v.raid === "r5") { if (n < 3) return "El RAID 5 necesita al menos 3 discos."; dd = n - 1; }
else if (v.raid === "r6") { if (n < 4) return "El RAID 6 necesita al menos 4 discos."; dd = n - 2; }
else { if (n < 4 || n % 2) return "El RAID 10 necesita un número par de discos, al menos 4."; dd = n / 2; }
var datos = v.act + v.mes * 12 * v.an / 1000;
if (!(datos > 0)) return "Pon los datos que tienes o los que añades cada mes.";
var util = datos / (1 - v.lib / 100);
var porDisco = util / dd;
var T = [1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30];
var t = T.filter(function (x) { return x >= porDisco - 1e-9; })[0];
var r = [["Capacidad útil que necesitas (TB)", util, "num"],
         ["Datos dentro de " + String(v.an).replace(".", ",") + " años (TB)", datos, "num"],
         ["Capacidad mínima de cada disco (TB)", porDisco, "num"]];
if (t) {
  r.push(["Discos recomendados", n + " discos de " + t + " TB", "texto"]);
  r.push(["Capacidad útil con esos discos (TB)", dd * t, "num"]);
  r.push(["Lo que mostrará el sistema (TiB, aprox.)", dd * t * 1e12 / Math.pow(2, 40), "num"]);
} else {
  r.push(["Discos recomendados", "Ni con discos de 30 TB te llega: pon más discos", "texto"]);
}
r.push(["Discos que puedes perder sin perder datos", v.raid === "r0" ? 0 : (v.raid === "r6" ? 2 : 1), "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calculan los datos que tendrás al final del periodo, y se añade el margen de espacio libre:</p>
<code class="formula">Datos futuros (TB) = datos actuales + GB al mes × 12 × años / 1000<br>Capacidad útil = datos futuros / (1 − espacio libre)</code>
<p>Después se reparte entre los discos que guardan datos. Con <strong>RAID 1</strong>, solo cuenta un disco (el otro es una copia); con <strong>RAID 5</strong>, todos menos uno; con <strong>RAID 6</strong>, todos menos dos; con <strong>RAID 10</strong>, la mitad. El resultado se redondea al tamaño de disco comercial más cercano por arriba.</p>
<h2>Ejemplo</h2>
<p>Con 2 TB actuales y 100 GB nuevos al mes durante 5 años tendrás 2 + 6 = 8 TB. Dejando un 20 % libre necesitas 10 TB útiles. En un RAID 5 de 4 discos guardan datos 3, así que cada disco necesita 3,33 TB: <strong>4 discos de 4 TB</strong>, que dan 12 TB útiles.</p>
<h2>Cómo interpretarlo</h2>
<p>Los fabricantes miden en TB decimales (1 TB = 10¹² bytes), pero muchos sistemas muestran TiB (2⁴⁰ bytes), un 9 % menos: por eso un disco de 4 TB aparece como 3,64. El RAID protege frente a un disco roto, pero no es una copia de seguridad: un borrado, un virus o un incendio afectan a todos los discos. Guarda una copia de lo importante fuera del NAS.</p>
""",
        "faq": [
            ("¿Qué RAID elegir para un NAS de casa?", "Con 2 discos, RAID 1. Con 3 o 4, RAID 5 o SHR es el equilibrio habitual entre espacio y protección. Con 6 o más discos grandes, RAID 6, que aguanta dos discos rotos."),
            ("¿Por qué mi disco de 4 TB aparece como 3,64 TB?", "El fabricante cuenta 1 TB como un billón de bytes, y el sistema lo muestra en TiB, que son 1 099 511 627 776 bytes. Es la misma capacidad medida con otra unidad."),
            ("¿Cuántos TB necesito para fotos?", "Una foto de móvil ocupa de 3 a 5 MB y una RAW de cámara, de 25 a 60 MB. 100 000 fotos de móvil caben en unos 400 GB."),
        ],
        "relacionadas": ["raid-capacidad", "calculadora-raid-reconstruccion", "copia-seguridad-tiempo", "coste-nube-almacenamiento"],
    },
    {
        "slug": "profundidad-color-bits",
        "titulo": "Calculadora de profundidad de color: colores posibles y tamaño de la imagen",
        "titulo_seo": "Profundidad de color en bits: cuántos colores y cuánto ocupa una imagen sin comprimir",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos colores puede mostrar una imagen según los bits de color (8, 10, 12 o 16 por canal) y cuánto ocupa sin comprimir según su resolución.",
        "palabras": ["profundidad de color bits", "cuantos colores 8 bits", "10 bits colores", "color de 24 bits", "tamaño imagen sin comprimir", "bits por pixel"],
        "intro": "Elige los canales y los bits por canal, y pon la resolución de la imagen para saber cuánto ocupa sin comprimir.",
        "campos": [
            {"id": "can", "etiqueta": "Canales", "tipo": "opciones", "valor": "3",
             "opciones": [("3", "RGB (color)"), ("4", "RGBA (color con transparencia)"), ("1", "Escala de grises")]},
            {"id": "b", "etiqueta": "Bits por canal", "tipo": "opciones", "valor": "8",
             "opciones": [("1", "1 bit"), ("2", "2 bits"), ("4", "4 bits"), ("5", "5 bits"), ("6", "6 bits"), ("8", "8 bits"),
                          ("10", "10 bits"), ("12", "12 bits"), ("14", "14 bits (RAW)"), ("16", "16 bits")]},
            {"id": "w", "etiqueta": "Ancho de la imagen", "valor": 1920, "paso": 1, "min": 1, "unidad": "px"},
            {"id": "h", "etiqueta": "Alto de la imagen", "valor": 1080, "paso": 1, "min": 1, "unidad": "px"},
            {"id": "fps", "etiqueta": "Fotogramas por segundo (si es vídeo)", "valor": 0, "paso": "any", "min": 0,
             "ayuda": "Déjalo en 0 si es una imagen fija."},
        ],
        "calculo": r"""
var c = Number(v.can), b = Number(v.b);
if (!(v.w >= 1) || !(v.h >= 1)) return "Pon el ancho y el alto de la imagen en píxeles.";
var cc = c === 4 ? 3 : c;
var bpp = b * c;
var col = Math.pow(2, b * cc);
var bytes = v.w * v.h * bpp / 8;
var r = [["Colores posibles", col, "int"],
         ["Tonos por canal", Math.pow(2, b), "int"],
         ["Bits por píxel", bpp, "int"],
         ["Tamaño sin comprimir (MB)", bytes / 1e6, "num"],
         ["Tamaño sin comprimir (MiB)", bytes / Math.pow(2, 20), "num"]];
if (c === 4) r.push(["Niveles de transparencia", Math.pow(2, b), "int"]);
if (v.fps > 0) {
  r.push(["Vídeo sin comprimir (Mbit/s)", bytes * 8 * v.fps / 1e6, "num"]);
  r.push(["Vídeo sin comprimir (GB por minuto)", bytes * v.fps * 60 / 1e9, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada canal (rojo, verde y azul) puede tener 2<sup>bits</sup> tonos. El número de colores es la combinación de los tres canales de color; el canal alfa (transparencia) no añade colores, pero sí ocupa espacio:</p>
<code class="formula">Tonos por canal = 2<sup>bits</sup><br>Colores = 2<sup>bits × canales de color</sup><br>Bytes = ancho × alto × bits por canal × canales / 8</code>
<h2>Ejemplo</h2>
<p>Una imagen RGB de 8 bits por canal (el «color de 24 bits») tiene 256 tonos por canal y 2²⁴ = <strong>16 777 216 colores</strong>. Si mide 1920 × 1080 píxeles, ocupa sin comprimir 1920 × 1080 × 24 / 8 = 6 220 800 bytes, unos 6,2 MB (5,93 MiB). Con 10 bits por canal se pasa a más de 1070 millones de colores.</p>
<h2>Cómo interpretarlo</h2>
<p>Más bits no hacen la imagen más grande en píxeles, sino que dan más tonos intermedios: los degradados del cielo salen sin escalones (el efecto «banding»). Las pantallas HDR usan 10 bits; las fotos RAW, 12 o 14 bits; la edición profesional, 16. Los archivos reales ocupan mucho menos que el tamaño sin comprimir gracias a formatos como JPEG, PNG, HEIC o los códecs de vídeo.</p>
""",
        "faq": [
            ("¿Cuántos colores tiene una imagen de 8 bits?", "Si son 8 bits por canal en RGB, 16,7 millones de colores. Si son 8 bits en total, como un GIF con paleta, solo 256 colores."),
            ("¿Qué diferencia hay entre 8 y 10 bits?", "Con 8 bits por canal hay 256 tonos por color y 16,7 millones de colores; con 10 bits, 1024 tonos y unos 1073 millones de colores. Se nota sobre todo en degradados suaves y en HDR."),
            ("¿Cuánto ocupa una foto RAW?", "Sin comprimir, una foto de 24 megapíxeles a 14 bits ocupa unos 42 MB solo con los datos del sensor (un canal por píxel). Con compresión sin pérdida, suele quedarse en 25–30 MB."),
        ],
        "relacionadas": ["peso-imagen-web", "tamano-impresion-pixeles", "rgb-a-hsl-cmyk", "dpi-escaneo-tamano-archivo"],
    },
    {
        "slug": "coste-carga-dispositivos-anual",
        "titulo": "Calculadora de lo que cuesta cargar el móvil, la tablet y el portátil al año",
        "titulo_seo": "Cuánto cuesta cargar el móvil, la tablet y el portátil al año en la factura de la luz",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto gastas de luz al año cargando el móvil, la tablet y el portátil según la capacidad de la batería, las cargas a la semana y el precio del kWh.",
        "palabras": ["cuanto cuesta cargar el movil al año", "consumo cargar movil", "coste cargar portatil", "cuanta luz gasta cargar el movil", "kwh cargar tablet", "gasto electrico cargar dispositivos"],
        "intro": "Pon la capacidad de la batería de cada aparato en Wh y cuántas cargas completas haces a la semana. Si no usas alguno, deja sus cargas en 0.",
        "campos": [
            {"id": "wm", "etiqueta": "Batería del móvil", "valor": 18, "paso": "any", "min": 0, "unidad": "Wh",
             "ayuda": "Si solo sabes los mAh, multiplícalos por 3,85 y divide entre 1.000: 4.700 mAh son unos 18 Wh."},
            {"id": "cm", "etiqueta": "Cargas completas del móvil a la semana", "valor": 7, "paso": "any", "min": 0},
            {"id": "wt", "etiqueta": "Batería de la tablet", "valor": 30, "paso": "any", "min": 0, "unidad": "Wh"},
            {"id": "ct", "etiqueta": "Cargas completas de la tablet a la semana", "valor": 2, "paso": "any", "min": 0},
            {"id": "wp", "etiqueta": "Batería del portátil", "valor": 55, "paso": "any", "min": 0, "unidad": "Wh",
             "ayuda": "Viene en la etiqueta de la batería o en la ficha técnica: un ultraligero tiene unos 40–60 Wh y uno grande, 70–100 Wh."},
            {"id": "cp", "etiqueta": "Cargas completas del portátil a la semana", "valor": 4, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.wm >= 0) || !(v.wt >= 0) || !(v.wp >= 0) || !(v.cm >= 0) || !(v.ct >= 0) || !(v.cp >= 0)) return "Las baterías y las cargas no pueden ser negativas.";
if (!(v.p >= 0)) return "Pon el precio de la luz.";
var ef = 0.8;
function kwh(w, c) { return w * c * 52 / ef / 1000; }
var m = kwh(v.wm, v.cm), t = kwh(v.wt, v.ct), q = kwh(v.wp, v.cp), tot = m + t + q;
if (!(tot > 0)) return "Pon al menos un aparato con cargas.";
return [["Coste total al año", tot * v.p, "eur"], ["Consumo total al año (kWh)", tot, "num"],
        ["Móvil: coste al año", m * v.p, "eur"], ["Tablet: coste al año", t * v.p, "eur"], ["Portátil: coste al año", q * v.p, "eur"],
        ["Coste de una carga del móvil (céntimos)", v.wm / ef / 1000 * v.p * 100, "num"],
        ["Coste de una carga del portátil (céntimos)", v.wp / ef / 1000 * v.p * 100, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La capacidad de la batería en vatios hora (Wh) es la energía que guarda. Para llenarla hay que sacar algo más del enchufe, porque el cargador y la propia batería se calientan: se supone que llega a la batería el 80 % de lo que se consume.</p>
<code class="formula">kWh al año = Wh de la batería × cargas a la semana × 52 / 0,8 / 1.000<br>Coste = kWh × precio del kWh</code>
<h2>Ejemplo</h2>
<p>Un móvil de 18 Wh cargado cada día, una tablet de 30 Wh dos veces por semana y un portátil de 55 Wh cuatro veces: 6.552 + 3.120 + 11.440 = 21.112 Wh, que con las pérdidas son 26,4 kWh al año. A 0,15 €/kWh, <strong>menos de 4 € al año</strong> entre los tres. Cargar el móvil una vez cuesta unos 0,3 céntimos.</p>
<h2>Cómo interpretarlo</h2>
<p>Cargar aparatos con batería gasta muy poco comparado con un frigorífico o un calefactor. Lo que más pesa es el portátil si lo usas enchufado muchas horas, porque entonces consume la potencia de trabajo y no solo la carga: para eso usa la calculadora de consumo de un ordenador. Un cargador enchufado sin nada conectado gasta muy poco, normalmente menos de 0,1 W, pero desenchufarlo no cuesta nada.</p>
""",
        "faq": [
            ("¿Cuánto cuesta cargar el móvil una vez?", "Menos de medio céntimo: una batería de 18 Wh necesita unos 22 Wh del enchufe, que a 0,15 €/kWh son 0,3 céntimos."),
            ("¿Cómo paso los mAh de la batería a Wh?", "Multiplica los mAh por la tensión de la batería (unos 3,85 V en los móviles) y divide entre 1.000. Una batería de 5.000 mAh tiene unos 19 Wh."),
            ("¿Gasta luz el cargador enchufado sin el móvil?", "Muy poca: la normativa europea de diseño ecológico limita el consumo sin carga de los cargadores pequeños a 0,1 W, así que no llega a 15 céntimos al año."),
        ],
        "relacionadas": ["tiempo-carga-movil", "consumo-aparatos-en-espera", "consumo-ordenador", "ciclos-carga-bateria-vida"],
    },
    {
        "slug": "minutos-grabacion-tarjeta-sd",
        "titulo": "Calculadora de minutos de vídeo en una tarjeta SD",
        "titulo_seo": "Cuántos minutos de vídeo caben en una tarjeta SD de cámara de coche o deportiva",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos minutos u horas de vídeo caben en una tarjeta microSD o SD de una cámara de coche o deportiva según la capacidad, la calidad y las cámaras.",
        "palabras": ["cuantas horas graba una tarjeta sd", "minutos de video en 64 gb", "tarjeta sd dashcam cuantas horas", "capacidad tarjeta gopro minutos", "cuanto graba una microsd de 128 gb", "bitrate camara coche"],
        "intro": "Pon la capacidad de la tarjeta, elige la calidad de grabación o escribe el bitrate de tu cámara (viene en la ficha técnica), y si es una cámara de coche con delantera y trasera.",
        "campos": [
            {"id": "gb", "etiqueta": "Capacidad de la tarjeta", "valor": 64, "paso": "any", "min": 0, "unidad": "GB"},
            {"id": "cal", "etiqueta": "Calidad de grabación", "tipo": "opciones", "valor": "12",
             "opciones": [("12", "Cámara de coche 1080p (unos 12 Mbps)"), ("18", "Cámara de coche 1440p o 2K (unos 18 Mbps)"),
                          ("30", "Cámara de coche 4K (unos 30 Mbps)"), ("45", "Cámara deportiva 1080p o 2,7K (unos 45 Mbps)"),
                          ("60", "Cámara deportiva 4K normal (unos 60 Mbps)"), ("100", "Cámara deportiva 4K o 5K de alta calidad (unos 100 Mbps)"),
                          ("otro", "Otro bitrate (escríbelo)")]},
            {"id": "br", "etiqueta": "Bitrate de tu cámara", "valor": 20, "paso": "any", "min": 0, "unidad": "Mbps",
             "segun": {"cal": {"12": None, "18": None, "30": None, "45": None, "60": None, "100": None}}},
            {"id": "nc", "etiqueta": "Cámaras que graban en la tarjeta", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Una"), ("2", "Dos: delantera y trasera con la misma calidad"), ("1.5", "Dos: delantera y trasera a menos calidad (la trasera a la mitad)")]},
        ],
        "calculo": r"""
if (!(v.gb > 0)) return "Pon la capacidad de la tarjeta.";
var mbps = v.cal === "otro" ? v.br : Number(v.cal);
if (!(mbps > 0)) return "Pon el bitrate de tu cámara.";
var tot = mbps * Number(v.nc);
var seg = v.gb * 1e9 * 0.97 * 8 / (tot * 1e6), min = seg / 60;
var h = Math.floor(min / 60), mm = Math.round(min - h * 60);
if (mm === 60) { h++; mm = 0; }
return [["Minutos de grabación", min, "int"], ["Tiempo en horas y minutos", h + " h " + mm + " min", "texto"],
        ["Espacio por minuto de vídeo (MB)", tot * 60 / 8, "int"], ["Espacio por hora de vídeo (GB)", tot * 3600 / 8 / 1000, "num"],
        ["Bitrate total que se graba (Mbps)", tot, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>bitrate</strong> es cuántos megabits por segundo ocupa el vídeo. Como un byte son 8 bits, un vídeo de 12 Mbps ocupa 1,5 MB cada segundo y 90 MB cada minuto. La capacidad de la tarjeta, en gigabytes del fabricante (mil millones de bytes), se divide entre lo que ocupa cada segundo:</p>
<code class="formula">Segundos = GB × 1.000.000.000 × 0,97 × 8 / (Mbps × 1.000.000 × cámaras)</code>
<p>Se descuenta un 3 % del espacio para el sistema de archivos y los archivos de la cámara. Los bitrates de cada calidad son valores típicos: cada modelo graba con el suyo, y si lo sabes, escríbelo en «Otro bitrate».</p>
<h2>Ejemplo</h2>
<p>Una tarjeta de 64 GB en una cámara de coche 1080p a 12 Mbps: 64 × 10⁹ × 0,97 × 8 / 12 × 10⁶ = 41.387 segundos, unos <strong>690 minutos, 11 horas y media</strong>. Con cámara delantera y trasera a la misma calidad, la mitad: unas 5 horas y 45 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Las cámaras de coche graban en bucle: cuando la tarjeta se llena, borran lo más antiguo, salvo los vídeos bloqueados por un golpe. Si necesitas guardar más de un día de trayectos, usa una tarjeta más grande. Elige tarjetas de alta resistencia (High Endurance) para cámaras de coche y, para 4K, que sean al menos de clase V30 o U3, que garantizan 30 MB/s de escritura.</p>
""",
        "faq": [
            ("¿Cuántas horas graba una tarjeta de 32 GB en una cámara de coche?", "A 1080p con unos 12 Mbps, casi 6 horas. Con cámara trasera a la misma calidad, unas 3 horas."),
            ("¿Cuántos minutos de vídeo 4K caben en 128 GB?", "Con una cámara deportiva a 60 Mbps, unos 275 minutos, más de 4 horas y media. A 100 Mbps, unas 2 horas y 45 minutos."),
            ("¿Qué tarjeta necesito para grabar en 4K?", "Una con clase de velocidad V30 o U3, que asegura 30 MB/s de escritura continua. Para bitrates de 100 Mbps o más, mejor V60."),
        ],
        "relacionadas": ["tamano-archivo-video", "espacio-fotos-movil", "bitrate-streaming-obs", "almacenamiento-grabador-camaras"],
    },
    {
        "slug": "coste-por-pagina-impresora",
        "titulo": "Calculadora de coste por página de una impresora",
        "titulo_seo": "Coste por página impresa según el precio y el rendimiento de la tinta o el tóner",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto cuesta cada página en blanco y negro y en color según el precio y el rendimiento de los cartuchos o el tóner, el papel y lo que imprimes.",
        "palabras": ["coste por pagina impresora", "cuanto cuesta imprimir una hoja", "rendimiento cartucho paginas", "coste por copia toner", "impresora tinta o laser que sale mas barata", "precio por pagina color"],
        "intro": "Pon el precio y las páginas que rinde el cartucho o tóner negro (viene en la caja: es el rendimiento ISO), y lo mismo del color si imprimes en color. Si tu impresora tiene un cartucho por color, suma el precio de los tres y pon el rendimiento de uno.",
        "campos": [
            {"id": "pn", "etiqueta": "Precio del cartucho o tóner negro", "valor": 20, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "rn", "etiqueta": "Páginas que rinde el negro (rendimiento ISO)", "valor": 400, "paso": 1, "min": 1},
            {"id": "pc", "etiqueta": "Precio del color (todos los colores juntos)", "valor": 30, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "rc", "etiqueta": "Páginas que rinde el color (rendimiento ISO)", "valor": 300, "paso": 1, "min": 1},
            {"id": "fc", "etiqueta": "Páginas que imprimes en color", "valor": 20, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "cob", "etiqueta": "Qué sueles imprimir", "tipo": "opciones", "valor": "5",
             "opciones": [("5", "Texto normal, como la norma ISO (5 % de la hoja con tinta)"), ("10", "Documentos densos, tablas o algún gráfico (10 %)"),
                          ("20", "Mucha imagen o gráficos (20 %)"), ("50", "Fotos o páginas casi llenas (50 %)")]},
            {"id": "pp", "etiqueta": "Precio de un paquete de 500 hojas", "valor": 5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pm", "etiqueta": "Páginas que imprimes al mes", "valor": 100, "paso": 1, "min": 0},
        ],
        "calculo": r"""
if (!(v.pn >= 0) || !(v.pc >= 0) || !(v.pp >= 0)) return "Los precios no pueden ser negativos.";
if (!(v.rn > 0) || !(v.rc > 0)) return "Pon las páginas que rinde cada cartucho.";
if (!(v.fc >= 0 && v.fc <= 100)) return "El porcentaje de páginas en color tiene que estar entre 0 y 100.";
var k = Number(v.cob) / 5, papel = v.pp / 500;
var tn = v.pn / v.rn * k, tc = v.pc / v.rc * k;
var bn = tn + papel, col = tn + tc + papel, f = v.fc / 100, med = (1 - f) * bn + f * col;
return [["Coste medio por página (céntimos)", med * 100, "num"], ["Página en blanco y negro (céntimos)", bn * 100, "num"],
        ["Página en color (céntimos)", col * 100, "num"], ["Papel por hoja (céntimos)", papel * 100, "num"],
        ["Coste al mes", med * v.pm, "eur"], ["Coste al año", med * v.pm * 12, "eur"],
        ["Cartuchos negros al año", v.pm * 12 * k / v.rn, "num"], ["Cartuchos de color al año", v.pm * 12 * f * k / v.rc, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El rendimiento que anuncian los fabricantes se mide con las normas ISO/IEC 24711 (tinta) e ISO/IEC 19752 (tóner monocromo), con páginas de prueba que tienen alrededor de un <strong>5 % de la hoja cubierta</strong>. Si tus páginas llevan más tinta, el cartucho dura proporcionalmente menos:</p>
<code class="formula">Tinta por página = precio del cartucho / páginas que rinde × (cobertura / 5 %)<br>Página en color = tinta negra + tinta de color + papel<br>Coste medio = (1 − % color) × página negra + % color × página en color</code>
<p>En las páginas en color se cuenta también la tinta negra, porque casi siempre llevan texto. El papel se reparte entre las 500 hojas del paquete.</p>
<h2>Ejemplo</h2>
<p>Un cartucho negro de 20 € que rinde 400 páginas cuesta 5 céntimos por página; con papel a 1 céntimo la hoja, cada página en blanco y negro sale a <strong>6 céntimos</strong>. Con el color a 30 € para 300 páginas, cada página en color cuesta 16 céntimos. Si el 20 % de tus 100 páginas al mes son en color, la media es de 8 céntimos: <strong>8 € al mes, 96 € al año</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Compara impresoras por el coste por página, no por el precio de la impresora: una barata con cartuchos pequeños puede salir mucho más cara en un año que una láser o una de depósito de tinta. Los cartuchos XL suelen bajar el coste por página entre un 30 y un 50 %. Imprimir poco y de tarde en tarde también gasta tinta en las limpiezas de cabezales, algo que esta cuenta no incluye.</p>
""",
        "faq": [
            ("¿Cuánto cuesta imprimir una hoja?", "En una impresora de tinta normal, entre 4 y 10 céntimos en blanco y negro y entre 10 y 30 en color. En una láser monocromo o una de depósito de tinta puede bajar de 1 o 2 céntimos."),
            ("¿Qué significa el rendimiento ISO de un cartucho?", "Las páginas que imprime con un documento de prueba estándar que cubre alrededor del 5 % de la hoja. Con fotos o páginas llenas imprimirá bastantes menos."),
            ("¿Sale más barata una impresora láser o de tinta?", "Si imprimes mucho texto, la láser suele salir más barata por página y el tóner no se seca. Para pocas páginas o fotos, una de tinta, mejor si es de depósito recargable."),
        ],
        "relacionadas": ["consumo-impresora-3d", "tamano-impresion-pixeles", "consumo-ordenador", "consumo-aparatos-en-espera"],
    },
    {
        "slug": "coste-suscripciones-streaming-anual",
        "titulo": "Calculadora de cuánto pagas al año en suscripciones",
        "titulo_seo": "Cuánto gastas al año en suscripciones de series, música y nube, y por persona",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Suma lo que pagas por tus suscripciones de series, música, nube y otras: cuánto es al año, en 5 años y por persona si las compartes.",
        "palabras": ["cuanto gasto en suscripciones", "gasto anual streaming", "calculadora suscripciones", "cuanto pago al año por netflix spotify", "compartir suscripciones cuanto ahorro", "gasto en plataformas al año"],
        "intro": "Pon lo que pagas al mes en cada tipo de suscripción (si alguna la pagas al año, divide el precio entre 12) y entre cuántas personas las pagáis.",
        "campos": [
            {"id": "ser", "etiqueta": "Plataformas de series, películas y deporte, en total", "valor": 25, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "mus", "etiqueta": "Música y audiolibros", "valor": 11, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "nub", "etiqueta": "Almacenamiento en la nube", "valor": 3, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "otr", "etiqueta": "Otras (videojuegos, prensa, aplicaciones, IA…)", "valor": 10, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "per", "etiqueta": "Personas que las pagáis a medias", "valor": 1, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var m = (v.ser || 0) + (v.mus || 0) + (v.nub || 0) + (v.otr || 0);
if (!(m > 0)) return "Pon cuánto pagas al mes en alguna suscripción.";
var p = Math.max(1, Math.round(v.per || 1));
var r = [["Total al mes", m, "eur"], ["Total al año", m * 12, "eur"], ["Total en 5 años", m * 60, "eur0"]];
if (p > 1) { r.push(["Cada persona al mes", m / p, "eur"]); r.push(["Cada persona al año", m * 12 / p, "eur"]); }
var mx = [["Series y películas", v.ser || 0], ["Música", v.mus || 0], ["Nube", v.nub || 0], ["Otras", v.otr || 0]].sort(function (a, b) { return b[1] - a[1]; })[0];
r.push(["Lo que más pesa", mx[0] + " (" + Math.round(mx[1] / m * 100) + " %)", "texto"]);
r.push(["Al día", m * 12 / 365, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman las cuotas mensuales de todas tus suscripciones y se multiplican por 12 para saber el gasto anual y por 60 para cinco años. Si compartís las cuentas, el total se divide entre las personas que pagáis:</p>
<code class="formula">Gasto anual = (series + música + nube + otras) × 12<br>Por persona = gasto anual / personas</code>
<h2>Ejemplo</h2>
<p>Con 25 € al mes en plataformas de series, 11 € de música, 3 € de nube y 10 € de otras suscripciones se pagan <strong>49 € al mes</strong>: 588 € al año y 2.940 € en cinco años, 1,61 € al día. Si lo compartís dos personas, son 294 € al año cada una.</p>
<h2>Cómo interpretarlo</h2>
<p>Las suscripciones parecen baratas una a una, pero sumadas suelen ser uno de los gastos fijos más altos que no se revisan. Repasa los cargos del banco: es fácil seguir pagando una prueba gratuita que se convirtió en cuota. Rotar plataformas (darse de alta un mes, ver lo que interesa y darse de baja) y pagar los planes anuales de las que usas todo el año suele ahorrar bastante. Compartir cuentas solo es legal dentro de lo que permitan las condiciones de cada servicio.</p>
""",
        "faq": [
            ("¿Cuánto gasta de media una persona en suscripciones?", "Varía mucho, pero es habitual tener entre tres y seis suscripciones, lo que fácilmente supera los 30 o 40 € al mes, entre 360 y 480 € al año."),
            ("¿Compensa pagar las suscripciones al año?", "Si la usas todo el año, sí: los planes anuales suelen salir entre un 15 % y un 20 % más baratos. Si solo la usas unos meses, es mejor pagar mes a mes y darte de baja."),
            ("¿Cómo puedo saber todas las suscripciones que pago?", "Revisa los cargos recurrentes de tu cuenta y tu tarjeta de los últimos meses, y las suscripciones de las tiendas de aplicaciones del móvil."),
        ],
        "relacionadas": ["presupuesto-mensual", "coste-nube-almacenamiento", "coste-por-uso", "dividir-cuenta"],
    },
    {
        "slug": "resolucion-camara-vigilancia-dori",
        "titulo": "Calculadora DORI de cámaras de vigilancia: píxeles por metro",
        "titulo_seo": "Píxeles por metro de una cámara de vigilancia y distancias DORI (detectar, observar, reconocer, identificar)",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los píxeles por metro de una cámara de vigilancia según la resolución, el ángulo y la distancia, y hasta dónde detecta, reconoce o identifica.",
        "palabras": ["calculadora dori", "pixeles por metro camara", "distancia reconocimiento camara vigilancia", "identificar cara camara distancia", "angulo camara vigilancia", "resolucion camara cctv distancia"],
        "intro": "Elige la resolución de la cámara, pon su ángulo de visión horizontal (viene en la ficha técnica) y la distancia a la que quieres ver a las personas.",
        "campos": [
            {"id": "res", "etiqueta": "Resolución de la cámara", "tipo": "opciones", "valor": "1920",
             "opciones": [("1280", "720p, 1 Mpx (1280 × 720)"), ("1920", "1080p, 2 Mpx (1920 × 1080)"), ("2560", "4 Mpx (2560 × 1440)"),
                          ("2880", "5 Mpx (2880 × 1620)"), ("3200", "6 Mpx (3200 × 1800)"), ("3840", "4K, 8 Mpx (3840 × 2160)")]},
            {"id": "ang", "etiqueta": "Ángulo de visión horizontal", "valor": 90, "paso": "any", "min": 0, "max": 179, "unidad": "°"},
            {"id": "d", "etiqueta": "Distancia a la persona", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var H = Number(v.res);
if (!(v.ang > 0 && v.ang < 180)) return "Pon un ángulo entre 1 y 179 grados.";
if (!(v.d > 0)) return "Pon la distancia.";
var t = 2 * Math.tan(v.ang / 2 * Math.PI / 180);
var ancho = v.d * t, ppm = H / ancho;
var nivel = ppm >= 250 ? "Identificar (250 px/m o más)" : ppm >= 125 ? "Reconocer (125 px/m o más)" : ppm >= 62.5 ? "Observar (62,5 px/m o más)" : ppm >= 25 ? "Detectar (25 px/m o más)" : "Por debajo de detectar (menos de 25 px/m)";
return [["Píxeles por metro a esa distancia", ppm, "int"], ["Ancho de escena que cubre (m)", ancho, "num"],
        ["Nivel que alcanza", nivel, "texto"],
        ["Distancia máxima para detectar (m)", H / (25 * t), "num"], ["Distancia máxima para observar (m)", H / (62.5 * t), "num"],
        ["Distancia máxima para reconocer (m)", H / (125 * t), "num"], ["Distancia máxima para identificar (m)", H / (250 * t), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cámara reparte su resolución horizontal en el ancho de la escena que ve. Ese ancho crece con la distancia y con el ángulo de visión:</p>
<code class="formula">Ancho (m) = 2 × distancia × tan(ángulo / 2)<br>Píxeles por metro = resolución horizontal / ancho</code>
<p>Los niveles DORI de la norma IEC 62676-4 indican qué se puede hacer con la imagen: <strong>detectar</strong> que hay alguien, 25 px/m; <strong>observar</strong> lo que hace, 62,5 px/m; <strong>reconocer</strong> a una persona conocida, 125 px/m, e <strong>identificar</strong> a alguien sin dudas, 250 px/m. La distancia máxima de cada nivel se obtiene despejando la distancia.</p>
<h2>Ejemplo</h2>
<p>Una cámara de 1080p (1.920 píxeles de ancho) con un ángulo de 90° a 10 metros cubre una escena de 20 m de ancho: 1.920 / 20 = <strong>96 px/m</strong>, suficiente para observar pero no para reconocer. Identifica hasta 3,8 m y reconoce hasta 7,7 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Son valores teóricos con buena luz y enfoque: de noche, con compresión fuerte o con lluvia, la imagen útil baja bastante. Para ver caras a más distancia sirve más un ángulo estrecho (una lente de más milímetros o un varifocal) que subir la resolución. Recuerda que una cámara que graba la vía pública o zonas comunes tiene limitaciones legales de protección de datos.</p>
""",
        "faq": [
            ("¿A qué distancia reconoce una cara una cámara de 1080p?", "Con un ángulo de 90°, hasta unos 7,7 m para reconocer y 3,8 m para identificar. Con un ángulo de 40°, hasta 21 m y 10,5 m."),
            ("¿Qué significa DORI?", "Son las siglas en inglés de detectar, observar, reconocer e identificar: los cuatro niveles de detalle de la norma IEC 62676-4 para videovigilancia."),
            ("¿Es mejor más resolución o menos ángulo?", "Para ver detalles lejos, reducir el ángulo rinde más: pasar de 90° a 45° multiplica los píxeles por metro por 2,4, más que pasar de 1080p a 4K, que los duplica."),
        ],
        "relacionadas": ["almacenamiento-grabador-camaras", "pixeles-a-centimetros", "almacenamiento-nas-anios", "bitrate-streaming-obs"],
    },
    {
        "slug": "tamano-foto-raw-camara",
        "titulo": "Calculadora de tamaño de fotos RAW y JPEG y fotos por tarjeta",
        "titulo_seo": "Cuánto ocupa una foto RAW o JPEG según los megapíxeles y cuántas caben en la tarjeta",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos MB ocupa cada foto RAW o JPEG de tu cámara según los megapíxeles y el formato, y cuántas fotos caben en una tarjeta SD o CFexpress.",
        "palabras": ["cuanto ocupa una foto raw", "fotos raw por tarjeta sd", "cuantas fotos caben en 64 gb", "tamaño foto raw 24 megapixeles", "raw vs jpeg tamaño", "fotos por gb camara"],
        "intro": "Pon los megapíxeles de tu cámara, el formato en el que disparas y la capacidad de la tarjeta. Si guardas RAW y JPEG a la vez, elige esa opción.",
        "campos": [
            {"id": "mp", "etiqueta": "Megapíxeles de la cámara", "valor": 24, "paso": "any", "min": 0, "unidad": "MP"},
            {"id": "fmt", "etiqueta": "Formato", "tipo": "opciones", "valor": "raws",
             "opciones": [("rawu", "RAW sin comprimir"), ("raws", "RAW comprimido sin pérdida"), ("rawc", "RAW comprimido con pérdida (cRAW, HE, compacto)"),
                          ("jpgf", "JPEG máxima calidad"), ("jpgn", "JPEG calidad normal o HEIF"), ("rawjpg", "RAW sin pérdida + JPEG máxima calidad")]},
            {"id": "gb", "etiqueta": "Capacidad de la tarjeta", "valor": 64, "paso": "any", "min": 0, "unidad": "GB"},
        ],
        "calculo": r"""
if (!(v.mp > 0)) return "Pon los megapíxeles de la cámara.";
if (!(v.gb > 0)) return "Pon la capacidad de la tarjeta.";
var f = {"rawu": 2.0, "raws": 1.15, "rawc": 0.65, "jpgf": 0.45, "jpgn": 0.25, "rawjpg": 1.6}[v.fmt];
var mb = v.mp * f, util = v.gb * 1000 * 0.97;
var n = Math.floor(util / mb);
return [["Tamaño de cada foto (MB)", mb, "num"], ["Fotos que caben en la tarjeta", n, "int"],
        ["Fotos por cada GB", Math.floor(970 / mb), "int"], ["Espacio para 1.000 fotos (GB)", mb * 1000 / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tamaño de una foto es aproximadamente proporcional a sus megapíxeles. Un RAW sin comprimir guarda cada píxel en unos 2 bytes (12 o 14 bits de datos), y la compresión reduce ese tamaño. Se usan estos valores orientativos, en MB por megapíxel:</p>
<ul>
<li>RAW sin comprimir: <strong>2,0</strong>; RAW comprimido sin pérdida: <strong>1,15</strong>; RAW comprimido con pérdida (cRAW de Canon, HE de Nikon, compacto): <strong>0,65</strong>.</li>
<li>JPEG máxima calidad: <strong>0,45</strong>; JPEG normal o HEIF: <strong>0,25</strong>; RAW sin pérdida + JPEG fino: <strong>1,6</strong>.</li>
</ul>
<code class="formula">Tamaño (MB) = megapíxeles × MB por megapíxel<br>Fotos = capacidad (GB) × 1.000 × 0,97 / tamaño (MB)</code>
<p>Se descuenta un 3 % de la tarjeta para el formato y los archivos de la cámara. Las tarjetas se venden en GB decimales (1 GB = 1.000 MB).</p>
<h2>Ejemplo</h2>
<p>Una cámara de 24 MP que dispara en RAW comprimido sin pérdida: 24 × 1,15 = <strong>27,6 MB por foto</strong>. En una tarjeta de 64 GB caben unas 64 × 1.000 × 0,97 / 27,6 = 2.249 fotos.</p>
<h2>Cómo interpretarlo</h2>
<p>El JPEG y el RAW comprimido varían con lo que hay en la foto: las escenas con mucho detalle o con ruido por ISO alto ocupan más que un cielo liso. La cámara suele mostrar una estimación de las fotos que quedan, a menudo conservadora. Para ráfagas, además de la capacidad importa la velocidad de escritura de la tarjeta.</p>
""",
        "faq": [
            ("¿Cuánto ocupa una foto RAW?", "Depende de los megapíxeles y la compresión: en una cámara de 24 MP, unos 25–30 MB comprimido sin pérdida y unos 48 MB sin comprimir. En 45 MP, de 50 a 90 MB."),
            ("¿Cuántas fotos RAW caben en una tarjeta de 64 GB?", "Con 24 MP en RAW comprimido sin pérdida, unas 2.200. Con 45 MP, unas 1.200."),
            ("¿Cuánto más ocupa un RAW que un JPEG?", "Un RAW sin pérdida ocupa entre 2 y 3 veces más que un JPEG de máxima calidad de la misma cámara."),
        ],
        "relacionadas": ["espacio-fotos-movil", "minutos-grabacion-tarjeta-sd", "tamano-impresion-pixeles", "megabits-a-megabytes"],
    },
{
        "slug": "autonomia-patinete-electrico",
        "titulo": "Calculadora de autonomía de un patinete eléctrico",
        "titulo_seo": "Cuántos kilómetros hace un patinete eléctrico según la batería, el peso y la velocidad",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos kilómetros reales hace tu patinete eléctrico según los voltios y amperios hora de la batería, tu peso, la velocidad, las cuestas y el frío.",
        "palabras": ["autonomia patinete electrico", "cuantos km hace un patinete electrico", "autonomia real patinete", "calcular autonomia bateria patinete", "wh por km patinete", "patinete 36v 10ah cuantos km"],
        "intro": "Pon los voltios (V) y los amperios hora (Ah) de la batería, que vienen en la ficha o en la propia batería, tu peso, el del patinete y la velocidad a la que sueles ir.",
        "campos": [
            {"id": "volt", "etiqueta": "Voltaje de la batería", "valor": 36, "paso": "any", "min": 0, "unidad": "V"},
            {"id": "ah", "etiqueta": "Capacidad de la batería", "valor": 7.8, "paso": "any", "min": 0, "unidad": "Ah"},
            {"id": "peso", "etiqueta": "Tu peso (con mochila)", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "pesop", "etiqueta": "Peso del patinete", "valor": 14, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "vel", "etiqueta": "Velocidad media", "valor": 20, "paso": "any", "min": 1, "max": 60, "unidad": "km/h"},
            {"id": "terr", "etiqueta": "Recorrido", "tipo": "opciones", "valor": "1", "opciones": [("1", "Llano"), ("1.2", "Con algunas cuestas"), ("1.4", "Con muchas cuestas")]},
            {"id": "temp", "etiqueta": "Temperatura", "tipo": "opciones", "valor": "1", "opciones": [("1", "Más de 15 °C"), ("0.9", "Entre 5 y 15 °C"), ("0.8", "Menos de 5 °C")]},
        ],
        "calculo": r"""
if (!(v.volt > 0) || !(v.ah > 0)) return "Pon el voltaje y los amperios hora de la batería.";
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.vel >= 1 && v.vel <= 60)) return "Pon una velocidad media entre 1 y 60 km/h.";
var wh = v.volt * v.ah, util = wh * 0.9 * v.temp, m = v.peso + v.pesop;
function whkm(kmh) { var s = kmh / 3.6; var F = 0.02 * m * 9.81 + 0.5 * 1.2 * 0.55 * s * s; return F * s / 0.75 / kmh * v.terr; }
var c = whkm(v.vel), c25 = whkm(25);
return [["Autonomía estimada (km)", util / c, "num"], ["Consumo (Wh/km)", c, "num"],
        ["Energía de la batería (Wh)", wh, "int"], ["Energía que puedes usar (Wh)", util, "int"],
        ["Potencia media del motor (W)", c * v.vel, "int"], ["Autonomía yendo a 25 km/h (km)", util / c25, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La energía de la batería en vatios hora es el voltaje por los amperios hora. No se puede gastar entera: el sistema de gestión corta antes de vaciarla del todo, así que se toma el 90 %, y menos con frío, porque las baterías de litio rinden peor por debajo de 15 °C.</p>
<p>El consumo sale de las dos fuerzas que tiene que vencer el motor: la rodadura de las ruedas (crece con el peso) y la resistencia del aire (crece con el cuadrado de la velocidad):</p>
<code class="formula">F = 0,02 × masa × 9,81 + ½ × 1,2 × 0,55 × v²<br>Wh/km = F × v / 0,75 / velocidad (km/h) × factor de cuestas<br>autonomía = Wh útiles / (Wh/km)</code>
<p>Se usa un coeficiente de rodadura de 0,02 (ruedas pequeñas), un área frontal aerodinámica de 0,55 m² de una persona de pie y un rendimiento del 75 % entre la batería y la rueda.</p>
<h2>Ejemplo</h2>
<p>Una batería de 36 V y 7,8 Ah tiene 281 Wh, de los que se pueden usar unos 253. Con 75 kg de persona y 14 de patinete a 20 km/h en llano, la fuerza es de 27,6 N y el consumo de 10,2 Wh/km: unos <strong>25 km</strong> de autonomía real.</p>
<h2>Cómo interpretarlo</h2>
<p>Los fabricantes anuncian la autonomía con una persona ligera, a poca velocidad y en llano, por eso la real suele ser un 20–40 % menor. Ir a 25 km/h en vez de 20 gasta bastante más por el aire, y las ruedas poco infladas, el viento en contra y las paradas y arranques también la reducen. Con el tiempo la batería pierde capacidad: tras unos cientos de ciclos puede tener un 80 % de la original.</p>
""",
        "faq": [
            ("¿Cuántos km hace un patinete de 36 V y 10 Ah?", "Tiene 360 Wh. Con una persona de 75 kg a 20 km/h en llano, unos 30–32 km; en ciudad con cuestas o con frío, entre 20 y 25 km."),
            ("¿Por qué mi patinete hace menos km de los anunciados?", "Porque la cifra oficial se mide con poco peso, a unos 15 km/h y en llano. Más peso, más velocidad, cuestas y frío bajan mucho la autonomía."),
            ("¿Cómo calculo los Wh de la batería?", "Multiplica los voltios por los amperios hora: 36 V × 10 Ah = 360 Wh; 48 V × 15 Ah = 720 Wh."),
        ],
        "relacionadas": ["carga-patinete-bici-electrica", "ciclos-carga-bateria-vida", "autonomia-sai", "tiempo-carga-bateria-powerbank"],
    },
    {
        "slug": "carga-patinete-bici-electrica",
        "titulo": "Calculadora de tiempo y coste de carga de un patinete o una bici eléctrica",
        "titulo_seo": "Cuánto tarda en cargarse un patinete o una bici eléctrica y cuánto cuesta la carga",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántas horas tarda en cargarse la batería de tu patinete o bici eléctrica según el cargador, y cuánto cuesta cada carga y al año.",
        "palabras": ["cuanto tarda en cargar un patinete electrico", "tiempo de carga bici electrica", "cuanto cuesta cargar un patinete electrico", "coste carga bicicleta electrica", "cargador 2a cuantas horas", "consumo luz patinete electrico"],
        "intro": "Pon los voltios y amperios hora de la batería, los amperios del cargador (vienen en su etiqueta, en «Output»), desde qué porcentaje cargas y el precio de tu luz.",
        "campos": [
            {"id": "volt", "etiqueta": "Voltaje de la batería", "valor": 36, "paso": "any", "min": 0, "unidad": "V"},
            {"id": "ah", "etiqueta": "Capacidad de la batería", "valor": 7.8, "paso": "any", "min": 0, "unidad": "Ah"},
            {"id": "amp", "etiqueta": "Corriente de salida del cargador", "valor": 2, "paso": "any", "min": 0, "unidad": "A"},
            {"id": "desde", "etiqueta": "Carga inicial", "valor": 10, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "hasta", "etiqueta": "Cargar hasta", "valor": 100, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "precio", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "sem", "etiqueta": "Cargas por semana", "valor": 3, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.volt > 0) || !(v.ah > 0)) return "Pon el voltaje y los amperios hora de la batería.";
if (!(v.amp > 0)) return "Pon los amperios del cargador.";
if (!(v.desde >= 0 && v.hasta <= 100 && v.hasta > v.desde)) return "La carga final tiene que ser mayor que la inicial y como mucho 100 %.";
var a = v.desde / 100, b = v.hasta / 100;
var cc = Math.max(0, Math.min(b, 0.8) - a), cv = Math.max(0, b - Math.max(a, 0.8));
var h = (cc * v.ah) / v.amp + (cv * v.ah) / v.amp * 2;
var whBat = v.volt * v.ah * (b - a), kwh = whBat / 0.85 / 1000;
var hh = Math.floor(h), mm = Math.round((h - hh) * 60); if (mm === 60) { hh++; mm = 0; }
return [["Tiempo de carga", hh + " h " + mm + " min", "texto"], ["Tiempo de carga (horas)", h, "horas"],
        ["Energía que entra en la batería (Wh)", whBat, "int"], ["Electricidad gastada del enchufe (kWh)", kwh, "num"],
        ["Coste de una carga", kwh * v.precio, "eur"], ["Coste al año", kwh * v.precio * v.sem * 52, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las baterías de litio se cargan en dos fases. Hasta un 80 % aproximadamente, el cargador da su corriente máxima (fase de corriente constante), así que el tiempo es la parte de capacidad que falta dividida por los amperios del cargador. Del 80 al 100 % la corriente va bajando poco a poco (fase de tensión constante); se toma que en ese tramo la corriente media es la mitad, así que tarda el doble por cada amperio hora.</p>
<code class="formula">horas hasta el 80 % = Ah × fracción que falta / A del cargador<br>horas del 80 al 100 % = Ah × fracción / A × 2<br>kWh del enchufe = V × Ah × fracción / 0,85 / 1.000</code>
<p>El 0,85 es el rendimiento del cargador y la batería: parte de la electricidad se pierde en calor.</p>
<h2>Ejemplo</h2>
<p>Batería de 36 V y 7,8 Ah con un cargador de 2 A, del 10 al 100 %: del 10 al 80 % tarda 0,7 × 7,8 / 2 = 2,73 h, y del 80 al 100 %, 0,2 × 7,8 / 2 × 2 = 1,56 h. En total, unas <strong>4 h 17 min</strong>. Entran 253 Wh, se gastan 0,30 kWh del enchufe y, a 0,15 €/kWh, la carga cuesta unos 4,5 céntimos.</p>
<h2>Cómo interpretarlo</h2>
<p>Cargar un patinete o una bici eléctrica es muy barato: aunque cargues varias veces por semana, son pocos euros al año. Si solo cargas hasta el 80 %, tardas mucho menos y la batería dura más ciclos. Con frío, la batería puede cargar más despacio; no la cargues por debajo de 0 °C.</p>
""",
        "faq": [
            ("¿Cuánto tarda en cargar un patinete eléctrico?", "Con el cargador típico de 2 A, una batería de 7,8 Ah tarda unas 4–5 horas de vacía a llena, y una de 15 Ah, unas 8–9 horas."),
            ("¿Cuánto cuesta cargar una bici eléctrica?", "Una batería de 500 Wh gasta unos 0,6 kWh del enchufe: a 0,15 €/kWh, unos 9 céntimos por carga completa."),
            ("¿Es malo cargar el patinete al 100 %?", "No es peligroso, pero las baterías de litio duran más si se mantienen entre el 20 y el 80 % y no se dejan mucho tiempo llenas o vacías."),
        ],
        "relacionadas": ["autonomia-patinete-electrico", "coste-carga-dispositivos-anual", "ciclos-carga-bateria-vida", "tiempo-carga-bateria-powerbank"],
    },
    {
        "slug": "tamano-imagen-proyector",
        "titulo": "Calculadora de distancia y tamaño de imagen de un proyector",
        "titulo_seo": "Tamaño de la imagen de un proyector según la distancia y la relación de proyección",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula las pulgadas, el ancho y el alto de la imagen de un proyector según la distancia y la relación de proyección, o a qué distancia ponerlo.",
        "palabras": ["distancia proyector pantalla", "calculadora proyector", "tamaño imagen proyector distancia", "relacion de proyeccion", "throw ratio calculadora", "a que distancia poner el proyector 100 pulgadas"],
        "intro": "La relación de proyección (throw ratio) viene en la ficha del proyector, por ejemplo 1,50:1. Si tiene zoom, pon el valor mínimo o el máximo para ver los dos extremos.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres saber", "tipo": "opciones", "valor": "tam", "opciones": [("tam", "Tamaño de la imagen a una distancia"), ("dist", "Distancia para un tamaño de pantalla")]},
            {"id": "tr", "etiqueta": "Relación de proyección", "valor": 1.5, "paso": "any", "min": 0, "unidad": ":1"},
            {"id": "fmt", "etiqueta": "Formato de la imagen", "tipo": "opciones", "valor": "1.7778", "opciones": [("1.7778", "16:9 (cine en casa, TV)"), ("1.6", "16:10"), ("1.3333", "4:3"), ("2.35", "2,35:1 (cinemascope)")]},
            {"id": "d", "etiqueta": "Distancia del objetivo a la pared", "valor": 3, "paso": "any", "min": 0, "unidad": "m", "segun": {"modo": {"tam": "Distancia del objetivo a la pared", "dist": None}}},
            {"id": "pul", "etiqueta": "Diagonal de la pantalla", "valor": 100, "paso": "any", "min": 0, "unidad": "pulgadas", "segun": {"modo": {"tam": None, "dist": "Diagonal de la pantalla"}}},
        ],
        "calculo": r"""
if (!(v.tr > 0)) return "Pon la relación de proyección del proyector.";
var k = Math.sqrt(1 + 1 / (v.fmt * v.fmt)), ancho, dist;
if (v.modo === "tam") { if (!(v.d > 0)) return "Pon la distancia."; dist = v.d; ancho = v.d / v.tr; }
else { if (!(v.pul > 0)) return "Pon la diagonal de la pantalla."; ancho = v.pul * 0.0254 / k; dist = ancho * v.tr; }
var alto = ancho / v.fmt, diag = ancho * k / 0.0254;
return [[v.modo === "tam" ? "Diagonal de la imagen (pulgadas)" : "Distancia del objetivo a la pared (m)", v.modo === "tam" ? diag : dist, "num"],
        ["Ancho de la imagen (m)", ancho, "num"], ["Alto de la imagen (m)", alto, "num"],
        ["Diagonal (cm)", diag * 2.54, "int"], ["Distancia (m)", dist, "num"]];
""",
        "explicacion": """
<h2>Qué es la relación de proyección</h2>
<p>La relación de proyección (en inglés, <em>throw ratio</em>) es la distancia entre el objetivo y la pantalla dividida entre el ancho de la imagen. Un proyector de 1,5:1 da una imagen de 1 m de ancho por cada 1,5 m de distancia. Los de tiro corto tienen relaciones por debajo de 1 y los de tiro ultracorto, por debajo de 0,4.</p>
<code class="formula">ancho = distancia / relación<br>alto = ancho / formato (16:9 → 1,778)<br>diagonal = ancho × √(1 + 1/formato²)</code>
<h2>Ejemplo</h2>
<p>Un proyector de 1,5:1 a 3 m de la pared da una imagen de 2 m de ancho. En 16:9 mide 1,125 m de alto y su diagonal es de 2,29 m: unas <strong>90 pulgadas</strong>. Para una pantalla de 100 pulgadas (2,21 m de ancho) habría que ponerlo a 3,32 m.</p>
<h2>Cómo interpretarlo</h2>
<p>La distancia se mide desde el objetivo, no desde la parte de atrás del proyector. Si tiene zoom, la ficha da dos relaciones (por ejemplo 1,36–1,64): calcula con las dos para saber entre qué distancias puedes ponerlo. La corrección trapezoidal y el zoom digital reducen la nitidez, así que es mejor colocarlo bien desde el principio.</p>
""",
        "faq": [
            ("¿A qué distancia pongo el proyector para 100 pulgadas?", "Una pantalla de 100 pulgadas en 16:9 mide 2,21 m de ancho: multiplica por la relación de proyección. Con 1,5:1, a unos 3,3 m; con 1,2:1, a 2,65 m."),
            ("¿Qué es un proyector de tiro corto?", "Uno con una relación de proyección menor que 1: da una imagen grande a poca distancia, por ejemplo 100 pulgadas a menos de 2 m."),
            ("¿Cómo sé la relación de proyección de mi proyector?", "Viene en la ficha técnica como «throw ratio» o «relación de proyección». Si no, mide la distancia y el ancho de la imagen y divide."),
        ],
        "relacionadas": ["pulgadas-pantalla", "distancia-ideal-television", "relacion-de-aspecto", "ppi-pantalla"],
    },
{
        "slug": "contador-caracteres-sms",
        "titulo": "Contador de caracteres de SMS: cuántos mensajes ocupa un texto",
        "titulo_seo": "Cuántos SMS ocupa un mensaje: contador de caracteres con tildes y emojis",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Cuenta los caracteres de un SMS y calcula en cuántos mensajes se divide, según si usa el alfabeto GSM (160) o Unicode (70) por tildes como á o emojis.",
        "palabras": ["contador caracteres sms", "cuantos caracteres tiene un sms", "sms 160 caracteres", "sms con tildes", "cuantos sms ocupa un mensaje", "longitud sms unicode"],
        "intro": "Escribe o pega el mensaje. Te dice cuántos SMS ocupa y qué letras hacen que pase a Unicode, que admite menos caracteres por mensaje.",
        "campos": [
            {"id": "t", "etiqueta": "Mensaje", "tipo": "texto", "valor": "Hola, ¿quedamos mañana a las 8 en el café de siempre?", "ejemplo": "Escribe aquí tu SMS"},
        ],
        "calculo": r"""
var s = String(v.t || "");
if (s.length === 0) return "Escribe un mensaje.";
var basico = "@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !\"#¤%&'()*+,-./0123456789:;<=>?¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà";
var ext = "\f^{}\\[~]|€";
var gsm = 0, fuera = [], letras = Array.from(s);
letras.forEach(function (c) {
  if (basico.indexOf(c) !== -1) gsm += 1;
  else if (ext.indexOf(c) !== -1) gsm += 2;
  else if (fuera.indexOf(c) === -1) fuera.push(c);
});
var uni = fuera.length > 0, n, por, uno, usados;
if (!uni) { usados = gsm; uno = 160; por = 153; } else { usados = s.length; uno = 70; por = 67; }
n = usados <= uno ? 1 : Math.ceil(usados / por);
var cap = n === 1 ? uno : n * por;
return [["SMS que ocupa", n, "int"], ["Codificación", uni ? "Unicode (UCS-2): 70 caracteres por SMS" : "GSM 7 bits: 160 caracteres por SMS", "texto"],
        ["Caracteres escritos", letras.length, "int"], ["Caracteres que cuentan", usados, "int"],
        ["Caracteres que quedan en el último SMS", cap - usados, "int"],
        ["Caracteres que obligan a usar Unicode", uni ? fuera.slice(0, 15).join(" ") : "Ninguno", "texto"]];
""",
        "explicacion": """
<h2>Cuántos caracteres caben en un SMS</h2>
<p>Un SMS tiene 140 bytes. Si todo el texto usa el alfabeto GSM de 7 bits, caben <strong>160 caracteres</strong>. Si hay un solo carácter que no está en ese alfabeto, todo el mensaje pasa a Unicode (UCS-2, 16 bits por carácter) y solo caben <strong>70</strong>. Los mensajes largos se dividen en partes, y cada parte pierde unos caracteres por la cabecera que permite unirlas:</p>
<code class="formula">GSM: 1 SMS hasta 160; si no, partes de 153<br>Unicode: 1 SMS hasta 70; si no, partes de 67</code>
<p>En GSM, los caracteres ^ { } [ ] \\ ~ | y € cuentan doble. En Unicode, los emojis suelen contar como dos.</p>
<h2>El problema de las tildes</h2>
<p>El alfabeto GSM tiene ñ, é, ü, ¿ y ¡, pero no tiene á, í, ó, ú ni ç minúscula. Una sola «á» convierte el mensaje en Unicode. Por ejemplo, «Hola, ¿quedamos mañana a las 8 en el café de siempre?» ocupa 1 SMS en GSM con 53 caracteres; si escribes «allí», pasa a Unicode.</p>
<h2>Cómo interpretarlo</h2>
<p>Importa sobre todo si envías SMS masivos o de pago por mensaje: un texto de 100 caracteres con una tilde cuesta 2 SMS en vez de 1. Algunos móviles y plataformas cambian las tildes por letras sin tilde para ahorrar, y otras usan tablas especiales para el español; esta calculadora usa el alfabeto GSM estándar.</p>
""",
        "faq": [
            ("¿Cuántos caracteres tiene un SMS?", "160 si usa solo el alfabeto GSM, y 70 si tiene algún carácter especial como á, í, ó, ú o un emoji. Los mensajes más largos se dividen en partes de 153 o 67."),
            ("¿Por qué mi SMS de 100 caracteres cuenta como 2?", "Porque tiene algún carácter fuera del alfabeto GSM (una tilde como á o un emoji) y pasa a Unicode, donde solo caben 70 caracteres por SMS."),
            ("¿La ñ cuenta como carácter especial?", "No: la ñ, la Ñ, la é, la ü, ¿ y ¡ están en el alfabeto GSM y no cambian la codificación."),
        ],
        "relacionadas": ["contador-de-palabras", "codificar-url", "texto-a-binario", "convertir-formato-texto"],
    },
    {
        "slug": "coste-por-tb-disco",
        "titulo": "Calculadora de precio por terabyte de discos duros y SSD",
        "titulo_seo": "Precio por TB: compara discos duros y SSD por euros por terabyte",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Compara hasta tres discos duros, SSD o tarjetas por su precio por terabyte y por gigabyte, y mira la capacidad real que verás en el ordenador.",
        "palabras": ["precio por tb", "euros por terabyte disco duro", "comparar discos duros precio", "precio por gb ssd", "que disco duro sale mas barato", "capacidad real disco duro"],
        "intro": "Pon el precio y la capacidad en TB de cada disco que quieras comparar (1 TB = 1.000 GB; un disco de 500 GB es 0,5 TB). Deja a 0 el que no uses.",
        "campos": [
            {"id": "p1", "etiqueta": "Precio del disco 1", "valor": 95, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "c1", "etiqueta": "Capacidad del disco 1", "valor": 4, "paso": "any", "min": 0, "unidad": "TB"},
            {"id": "p2", "etiqueta": "Precio del disco 2", "valor": 160, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "c2", "etiqueta": "Capacidad del disco 2", "valor": 8, "paso": "any", "min": 0, "unidad": "TB"},
            {"id": "p3", "etiqueta": "Precio del disco 3", "valor": 120, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "c3", "etiqueta": "Capacidad del disco 3", "valor": 2, "paso": "any", "min": 0, "unidad": "TB"},
        ],
        "calculo": r"""
var d = [[v.p1, v.c1], [v.p2, v.c2], [v.p3, v.c3]], r = [], mejor = -1, mp = Infinity;
d.forEach(function (x, i) { if (x[0] > 0 && x[1] > 0) { var e = x[0] / x[1]; if (e < mp) { mp = e; mejor = i; } } });
if (mejor < 0) return "Pon el precio y la capacidad de al menos un disco.";
r.push(["El más barato por TB", "Disco " + (mejor + 1) + ": " + mp.toFixed(2).replace(".", ",") + " €/TB", "texto"]);
d.forEach(function (x, i) { if (x[0] > 0 && x[1] > 0) {
  r.push(["Disco " + (i + 1) + ": precio por TB", x[0] / x[1], "eur"]);
  r.push(["Disco " + (i + 1) + ": precio por GB (céntimos)", x[0] / (x[1] * 1000) * 100, "num"]);
  r.push(["Disco " + (i + 1) + ": capacidad que verás en Windows (TiB)", x[1] * 1e12 / Math.pow(2, 40), "num"]);
} });
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para comparar discos de distinto tamaño se divide el precio entre la capacidad:</p>
<code class="formula">€/TB = precio / capacidad en TB<br>€/GB = precio / (capacidad en TB × 1.000)<br>TiB = TB × 10¹² / 2⁴⁰ ≈ TB × 0,909</code>
<h2>Ejemplo</h2>
<p>Un disco duro de 4 TB por 95 € sale a 23,75 €/TB; uno de 8 TB por 160 €, a <strong>20 €/TB</strong>, y un SSD de 2 TB por 120 €, a 60 €/TB. El de 8 TB es el más barato por terabyte, aunque cueste más.</p>
<h2>Por qué el ordenador muestra menos capacidad</h2>
<p>Los fabricantes cuentan 1 TB como 10¹² bytes, pero Windows divide entre 2⁴⁰ (tebibytes) y lo llama «TB». Por eso un disco de 4 TB aparece como unos 3,64 «TB». No te falta espacio: es la misma cantidad de bytes contada de otra forma. Además, el formato y las particiones ocupan un poco.</p>
<h2>Cómo interpretarlo</h2>
<p>El precio por TB no lo es todo: un SSD es mucho más rápido y resistente a golpes, y un disco duro es mejor para guardar mucho a bajo coste. Para copias de seguridad, fíjate también en la garantía y, si es para un NAS, en que sea un modelo pensado para funcionar 24 horas.</p>
""",
        "faq": [
            ("¿Por qué mi disco de 1 TB marca 931 GB?", "Porque el fabricante cuenta 1 TB como un billón de bytes y Windows divide entre 1.024 tres veces: 10¹² / 2³⁰ = 931 «GB»."),
            ("¿Sale más barato un disco duro grande?", "Normalmente el precio por TB baja con la capacidad hasta un punto, y los modelos más grandes del mercado vuelven a ser más caros por TB."),
            ("¿Cuánto cuesta un TB de SSD frente a uno de disco duro?", "Un SSD suele costar entre 2 y 4 veces más por TB que un disco duro mecánico, aunque la diferencia ha ido bajando."),
        ],
        "relacionadas": ["coste-nube-almacenamiento", "almacenamiento-nas-anios", "raid-capacidad", "vida-util-ssd"],
    },
    {
        "slug": "balance-perdidas-fibra-optica",
        "titulo": "Calculadora de balance de pérdidas de un enlace de fibra óptica",
        "titulo_seo": "Pérdidas en dB de un enlace de fibra óptica y margen de potencia del receptor",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la atenuación total en dB de un enlace de fibra óptica monomodo o multimodo con sus conectores y empalmes, la potencia que llega y el margen que queda.",
        "palabras": ["balance de perdidas fibra optica", "atenuacion fibra optica db km", "calculo perdidas fibra", "presupuesto optico", "perdida conector fibra", "margen enlace fibra optica"],
        "intro": "Elige la fibra y la longitud de onda, la longitud del enlace y cuántos pares de conectores y empalmes tiene. La potencia del transmisor y la sensibilidad del receptor vienen en la ficha del SFP o del equipo.",
        "campos": [
            {"id": "fib", "etiqueta": "Fibra y longitud de onda", "tipo": "opciones", "valor": "sm1310", "opciones": [("sm1310", "Monomodo, 1310 nm"), ("sm1550", "Monomodo, 1550 nm"), ("mm850", "Multimodo, 850 nm"), ("mm1300", "Multimodo, 1300 nm")]},
            {"id": "crit", "etiqueta": "Valores de pérdida", "tipo": "opciones", "valor": "tip", "opciones": [("tip", "Típicos (instalación buena)"), ("max", "Máximos de la norma (TIA-568)")]},
            {"id": "km", "etiqueta": "Longitud del enlace", "valor": 10, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "con", "etiqueta": "Pares de conectores", "valor": 2, "paso": 1, "min": 0},
            {"id": "emp", "etiqueta": "Empalmes por fusión", "valor": 4, "paso": 1, "min": 0},
            {"id": "tx", "etiqueta": "Potencia del transmisor", "valor": -5, "paso": "any", "unidad": "dBm"},
            {"id": "rx", "etiqueta": "Sensibilidad del receptor", "valor": -20, "paso": "any", "unidad": "dBm"},
        ],
        "calculo": r"""
if (!(v.km >= 0) || !(v.con >= 0) || !(v.emp >= 0)) return "Revisa la longitud, los conectores y los empalmes.";
var at = v.crit === "tip" ? {sm1310: 0.35, sm1550: 0.22, mm850: 3.0, mm1300: 1.0}[v.fib] : {sm1310: 0.5, sm1550: 0.5, mm850: 3.5, mm1300: 1.5}[v.fib];
var pc = v.crit === "tip" ? 0.3 : 0.75, pe = v.crit === "tip" ? 0.1 : 0.3;
var lf = at * v.km, lc = pc * v.con, le = pe * v.emp, tot = lf + lc + le;
var llega = v.tx - tot, margen = llega - v.rx;
return [["Pérdida total del enlace (dB)", tot, "num"], ["Pérdida de la fibra (dB)", lf, "num"],
        ["Pérdida de los conectores (dB)", lc, "num"], ["Pérdida de los empalmes (dB)", le, "num"],
        ["Potencia que llega al receptor (dBm)", llega, "num"], ["Margen sobre la sensibilidad (dB)", margen, "num"],
        ["¿Funciona el enlace?", margen >= 3 ? "Sí, con margen suficiente (3 dB o más)" : margen >= 0 ? "Justo: menos de 3 dB de margen" : "No: llega menos potencia de la que necesita el receptor", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La luz pierde potencia en la propia fibra (por kilómetro), en cada par de conectores y en cada empalme. Las pérdidas en decibelios se suman:</p>
<code class="formula">pérdida = atenuación (dB/km) × km + pérdida por conector × conectores + pérdida por empalme × empalmes<br>potencia en el receptor (dBm) = potencia del transmisor − pérdida<br>margen = potencia en el receptor − sensibilidad</code>
<p>Valores típicos de una buena instalación: monomodo 0,35 dB/km a 1310 nm y 0,22 dB/km a 1550 nm; multimodo 3 dB/km a 850 nm y 1 dB/km a 1300 nm; 0,3 dB por par de conectores y 0,1 dB por empalme. Los máximos que admite la norma TIA-568 para certificar son 0,5 dB/km en monomodo de exterior, 3,5 y 1,5 dB/km en multimodo, 0,75 dB por par de conectores y 0,3 dB por empalme.</p>
<h2>Ejemplo</h2>
<p>Un enlace monomodo de 10 km a 1310 nm con 2 pares de conectores y 4 empalmes: 3,5 + 0,6 + 0,4 = <strong>4,5 dB</strong>. Con un transmisor de −5 dBm llegan −9,5 dBm, y con un receptor de −20 dBm de sensibilidad quedan 10,5 dB de margen. Con los valores máximos de la norma, la pérdida sería de 7,7 dB.</p>
<h2>Cómo interpretarlo</h2>
<p>Deja al menos 3 dB de margen para el envejecimiento, la suciedad de los conectores y las reparaciones futuras. Si la potencia que llega es mayor que la máxima que admite el receptor (en enlaces muy cortos con SFP de largo alcance), hace falta un atenuador. Para comprobar un enlace real, mide con un medidor de potencia o un OTDR.</p>
""",
        "faq": [
            ("¿Cuánto pierde la fibra óptica por kilómetro?", "La monomodo, unos 0,35 dB/km a 1310 nm y 0,2–0,25 dB/km a 1550 nm. La multimodo, unos 3 dB/km a 850 nm."),
            ("¿Cuánto pierde un conector de fibra?", "Un par de conectores bien pulidos y limpios pierde unos 0,2–0,5 dB; la norma TIA-568 admite hasta 0,75 dB."),
            ("¿Qué margen hace falta en un enlace de fibra?", "Se suele dejar un mínimo de 3 dB por encima de la sensibilidad del receptor para cubrir el envejecimiento y las reparaciones."),
        ],
        "relacionadas": ["latencia-distancia", "alcance-wifi-paredes", "megabits-a-megabytes", "ancho-banda-necesario"],
    },
    {
        "slug": "horas-musica-por-gb",
        "titulo": "Calculadora de horas de música por GB",
        "titulo_seo": "Cuántas horas de música y canciones caben en GB según la calidad",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántas horas de música y cuántas canciones caben en tu móvil, pendrive o tarjeta según los GB libres y la calidad (kbps) del audio.",
        "palabras": ["cuantas canciones caben en 1 gb", "horas de musica por gb", "canciones en 32 gb", "cuanto ocupa una cancion mp3", "musica 320 kbps cuanto ocupa", "spotify descargas espacio"],
        "intro": "Pon el espacio que quieres dedicar a la música y elige la calidad. Si no sabes la calidad, en Spotify «Muy alta» son 320 kbps y en Apple Music la calidad normal son 256 kbps.",
        "campos": [
            {"id": "gb", "etiqueta": "Espacio para música", "valor": 32, "paso": "any", "min": 0, "unidad": "GB"},
            {"id": "k", "etiqueta": "Calidad del audio", "tipo": "opciones", "valor": "320", "opciones": [("96", "Baja: 96 kbps"), ("128", "Normal: 128 kbps (MP3 o AAC)"), ("160", "160 kbps (Spotify «Alta»)"), ("256", "256 kbps (AAC de Apple Music)"), ("320", "320 kbps (MP3 máximo, Spotify «Muy alta»)"), ("900", "Sin pérdida FLAC/ALAC, unos 900 kbps"), ("1411", "Calidad CD sin comprimir: 1.411 kbps"), ("otra", "Otra calidad")]},
            {"id": "ko", "etiqueta": "Calidad en kbps", "valor": 192, "paso": "any", "min": 0, "unidad": "kbps", "segun": {"k": {"96": None, "128": None, "160": None, "256": None, "320": None, "900": None, "1411": None, "otra": "Calidad en kbps"}}},
            {"id": "dur", "etiqueta": "Duración media de una canción", "valor": 3.5, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var k = v.k === "otra" ? v.ko : Number(v.k);
if (!(v.gb > 0)) return "Pon el espacio en GB.";
if (!(k > 0)) return "Pon la calidad en kbps.";
if (!(v.dur > 0)) return "Pon la duración media de una canción.";
var seg = v.gb * 1e9 * 8 / (k * 1000);
return [["Horas de música", seg / 3600, "num"],
        ["Canciones (aprox.)", Math.floor(seg / (v.dur * 60)), "int"],
        ["Días seguidos de música", seg / 86400, "num"],
        ["Espacio por minuto (MB)", k * 60 / 8 / 1000, "num"],
        ["Espacio por canción (MB)", k * v.dur * 60 / 8 / 1000, "num"],
        ["Canciones por GB", Math.floor(1e9 * 8 / (k * 1000) / (v.dur * 60)), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La calidad de un archivo de audio se mide en kilobits por segundo (kbps): cuántos datos se usan para cada segundo de música. Con ese dato y el espacio libre se sabe cuántos segundos caben:</p>
<code class="formula">segundos = GB × 1.000.000.000 × 8 / (kbps × 1.000)<br>MB por minuto = kbps × 60 / 8 / 1.000</code>
<p>Se usan GB de 1.000 millones de bytes, que es como los cuentan los fabricantes de móviles, tarjetas y pendrives.</p>
<h2>Ejemplo</h2>
<p>En 32 GB a 320 kbps caben 32 × 10⁹ × 8 / 320.000 = 800.000 segundos, es decir, <strong>222 horas de música</strong>. Con canciones de 3,5 minutos son unas 3.800 canciones. Cada minuto ocupa 2,4 MB y cada canción, 8,4 MB.</p>
<h2>Cómo interpretarlo</h2>
<p>A 128 kbps cabe 2,5 veces más música que a 320 kbps, y la diferencia se nota poco con auriculares normales. Los formatos sin pérdida (FLAC o ALAC) no tienen un bitrate fijo: dependen de la canción y suelen ir de 700 a 1.100 kbps a calidad CD, y bastante más en alta resolución (24 bits). Las apps de streaming añaden algo de espacio para la caché y las carátulas, así que deja un margen.</p>
""",
        "faq": [
            ("¿Cuántas canciones caben en 1 GB?", "A 320 kbps, unas 119 canciones de 3,5 minutos; a 128 kbps, unas 297; y en FLAC (unos 900 kbps), unas 42."),
            ("¿Cuánto ocupa una canción en MP3?", "Una canción de 3,5 minutos ocupa unos 3,4 MB a 128 kbps y unos 8,4 MB a 320 kbps."),
            ("¿Cuánto ocupa descargar música en Spotify?", "Depende de la calidad elegida para descargas: en «Muy alta» (320 kbps) cada hora ocupa unos 144 MB; en «Normal» (96 kbps), unos 43 MB."),
        ],
        "relacionadas": ["tamano-archivo-audio", "espacio-fotos-movil", "minutos-grabacion-tarjeta-sd", "megabits-a-megabytes"],
    },
    {
        "slug": "potencia-cargador-usb-c",
        "titulo": "Calculadora de tiempo de carga según los vatios del cargador USB-C",
        "titulo_seo": "Cuánto tarda en cargar el móvil o el portátil según los vatios del cargador",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto tarda en cargarse tu móvil o portátil con un cargador USB-C de 20, 30, 65 o 100 W, según la batería y la potencia que admite el aparato.",
        "palabras": ["cuanto tarda en cargar el movil", "cargador 65w cuanto tarda", "tiempo de carga usb c", "cargador 20w o 30w", "cargar portatil usb c tiempo", "vatios cargador movil"],
        "intro": "Elige si es un móvil o un portátil y pon su batería, los vatios del cargador y la potencia máxima que admite el aparato (viene en su ficha técnica). Carga siempre a la menor de las dos.",
        "campos": [
            {"id": "tipo", "etiqueta": "Aparato", "tipo": "opciones", "valor": "movil", "opciones": [("movil", "Móvil o tablet (batería en mAh)"), ("portatil", "Portátil (batería en Wh)")]},
            {"id": "cap", "etiqueta": "Batería del móvil (mAh)", "valor": 5000, "paso": "any", "min": 0, "segun": {"tipo": {"movil": "Batería del móvil (mAh)", "portatil": "Batería del portátil (Wh)"}}},
            {"id": "wc", "etiqueta": "Potencia del cargador", "valor": 65, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "wd", "etiqueta": "Potencia máxima que admite el aparato", "valor": 25, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "de", "etiqueta": "Carga inicial", "valor": 0, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "a", "etiqueta": "Cargar hasta", "valor": 100, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.cap > 0)) return "Pon la capacidad de la batería.";
if (!(v.wc > 0) || !(v.wd > 0)) return "Pon los vatios del cargador y los que admite el aparato.";
if (!(v.de >= 0) || !(v.a <= 100) || !(v.a > v.de)) return "La carga final tiene que ser mayor que la inicial y como mucho del 100 %.";
var wh = v.tipo === "movil" ? v.cap * 3.85 / 1000 : v.cap;
var p = Math.min(v.wc, v.wd), ef = 0.85;
var e1 = wh * (Math.min(v.a, 80) - Math.min(v.de, 80)) / 100;
var e2 = wh * (Math.max(v.a, 80) - Math.max(v.de, 80)) / 100;
var h = e1 / (p * ef) + e2 / (p * 0.5 * ef);
var mm = Math.round(h * 60);
return [["Tiempo de carga (minutos)", h * 60, "int"],
        ["Tiempo en horas y minutos", Math.floor(mm / 60) + " h " + (mm % 60) + " min", "texto"],
        ["Potencia real de carga (W)", p, "num"],
        ["Energía de la batería (Wh)", wh, "num"],
        ["Energía que se carga (Wh)", e1 + e2, "num"],
        ["Hasta el 80 % (minutos)", e1 / (p * ef) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El cargador y el aparato acuerdan la potencia por USB Power Delivery: se carga a la <strong>menor</strong> de las dos. Un cargador de 65 W no carga más rápido un móvil que solo admite 25 W. La batería del móvil se pasa de mAh a Wh con su tensión nominal típica (3,85 V):</p>
<code class="formula">Wh = mAh × 3,85 / 1.000<br>P = mín(vatios del cargador, vatios del aparato)</code>
<p>Se supone un rendimiento del 85 % (parte de la energía se pierde en calor). Hasta el 80 % la carga va a la potencia máxima; del 80 al 100 % la batería la reduce para cuidarse, y el cálculo usa la mitad de la potencia en ese tramo:</p>
<code class="formula">tiempo = energía hasta 80 % / (P × 0,85) + energía del 80 al 100 % / (P × 0,5 × 0,85)</code>
<h2>Ejemplo</h2>
<p>Un móvil de 5.000 mAh (19,3 Wh) que admite 25 W, con un cargador de 65 W, carga a 25 W. Del 0 al 80 % tarda unos 43 minutos y del 80 al 100 %, unos 22 más: en total, <strong>unos 65 minutos</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación. Cada fabricante tiene su curva de carga: algunos bajan la potencia antes, si el móvil se calienta o si lo usas mientras carga. El cable también cuenta: para más de 60 W hace falta un cable USB-C con chip de 5 A (e-marker).</p>
""",
        "faq": [
            ("¿Puedo usar un cargador de 65 W en un móvil de 25 W?", "Sí. Con USB-C Power Delivery el móvil solo pide la potencia que admite, así que cargará a 25 W como máximo y sin peligro."),
            ("¿Por qué el último 20 % tarda tanto?", "Porque la batería baja la corriente cuando se acerca al 100 % para no dañarse. Por eso muchos móviles cargan del 0 al 50 % muy rápido y luego mucho más despacio."),
            ("¿Qué cargador necesito para un portátil?", "Uno con al menos los vatios del cargador original del portátil. Con menos potencia carga más despacio y, si lo usas con mucha carga de trabajo, puede ir descargándose aunque esté enchufado."),
        ],
        "relacionadas": ["tiempo-carga-bateria-powerbank", "duracion-bateria-portatil", "coste-carga-dispositivos-anual", "ciclos-carga-bateria-vida"],
    },
    {
        "slug": "refrigeracion-rack-btu",
        "titulo": "Calculadora de BTU y frigorías para un rack o cuarto de servidores",
        "titulo_seo": "Aire acondicionado para un rack o CPD: BTU, frigorías y kW según los vatios",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula el calor que generan tus servidores, switches y SAI y qué potencia de aire acondicionado necesitas, en kW, BTU/h y frigorías/h.",
        "palabras": ["btu rack servidores", "aire acondicionado cuarto servidores", "refrigeracion cpd calculo", "frigorias sala de servidores", "calor disipado servidor btu", "vatios a btu rack"],
        "intro": "Pon el consumo real de los equipos (servidores, switches, SAI…), que puedes ver en los SAI o con un medidor. Añade las personas que trabajan dentro y la iluminación si la hay.",
        "campos": [
            {"id": "w", "etiqueta": "Consumo eléctrico de los equipos", "valor": 3000, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "lu", "etiqueta": "Iluminación de la sala", "valor": 0, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "pe", "etiqueta": "Personas dentro habitualmente", "valor": 0, "paso": 1, "min": 0},
            {"id": "m", "etiqueta": "Margen de seguridad y crecimiento", "valor": 20, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.w > 0)) return "Pon el consumo de los equipos en vatios.";
var base = v.w + (v.lu || 0) + 100 * (v.pe || 0);
var t = base * (1 + (v.m || 0) / 100);
return [["Potencia de frío necesaria (kW)", t / 1000, "num"],
        ["BTU por hora", t * 3.412, "int"],
        ["Frigorías por hora", t * 0.86, "int"],
        ["Toneladas de refrigeración", t * 3.412 / 12000, "num"],
        ["Calor generado sin margen (W)", base, "int"],
        ["BTU por hora sin margen", base * 3.412, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Casi toda la electricidad que consume un equipo informático acaba convertida en calor dentro de la sala, así que el aire acondicionado tiene que sacar tantos vatios de calor como vatios consumen los equipos. A eso se suman la iluminación y unos 100 W por persona.</p>
<code class="formula">calor (W) = equipos + iluminación + 100 × personas<br>BTU/h = W × 3,412 · frigorías/h = W × 0,86 · 1 tonelada = 12.000 BTU/h</code>
<h2>Ejemplo</h2>
<p>Un rack que consume 3.000 W, con un 20 % de margen, necesita 3,6 kW de frío: unos <strong>12.300 BTU/h</strong> o 3.100 frigorías/h, algo más de una tonelada de refrigeración. Un split doméstico de 12.000 BTU se quedaría justo.</p>
<h2>Cómo interpretarlo</h2>
<p>Usa el consumo real, no la potencia de las fuentes de alimentación: un servidor con fuente de 800 W suele gastar mucho menos. El cálculo no incluye el calor que entra por paredes, ventanas o techo; en una sala con sol o mal aislada añade más margen. Para salas que funcionan todo el año, mejor equipos pensados para trabajar de forma continua y, si el servicio es crítico, dos unidades por si una falla.</p>
""",
        "faq": [
            ("¿Cuántos BTU genera un servidor?", "Cada vatio que consume genera 3,41 BTU/h de calor. Un servidor que gasta 400 W produce unos 1.365 BTU/h."),
            ("¿Cuántas frigorías necesito para un cuarto de servidores?", "Multiplica los vatios que consumen los equipos por 0,86 y añade un margen del 20 al 30 %. Para 2.000 W, unas 2.100 frigorías/h."),
            ("¿A qué temperatura debe estar una sala de servidores?", "Las recomendaciones habituales (ASHRAE) sitúan el aire que entra en los equipos entre 18 y 27 °C."),
        ],
        "relacionadas": ["coste-electrico-servidor", "autonomia-sai", "btu-a-frigorias", "frigorias-aire-acondicionado"],
    },
    {
        "slug": "tiempo-descarga-juego-consola",
        "titulo": "Calculadora del tiempo de descarga de un juego",
        "titulo_seo": "Cuánto tarda en descargarse un juego según los GB y la velocidad de la fibra",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto tarda en descargarse un juego o una actualización en la consola o el PC según los GB, la velocidad de tu fibra y si vas por cable o wifi.",
        "palabras": ["cuanto tarda en descargar un juego", "tiempo descarga juego ps5", "tiempo de descarga gb mbps", "descargar juego fibra 600 megas", "tiempo descarga xbox", "calcular tiempo descarga steam"],
        "intro": "Pon lo que ocupa el juego, la velocidad que tienes contratada y cómo está conectada la consola o el ordenador.",
        "campos": [
            {"id": "gb", "etiqueta": "Tamaño del juego o la actualización", "valor": 100, "paso": "any", "min": 0, "unidad": "GB"},
            {"id": "mb", "etiqueta": "Velocidad contratada", "valor": 600, "paso": "any", "min": 0, "unidad": "Mbps"},
            {"id": "c", "etiqueta": "Conexión", "tipo": "opciones", "valor": "0.9",
             "opciones": [("0.9", "Cable de red (aprovecha un 90 %)"), ("0.6", "Wifi cerca del router (un 60 %)"), ("0.3", "Wifi lejos o con paredes (un 30 %)")]},
        ],
        "calculo": r"""
if (!(v.gb > 0)) return "Pon lo que ocupa el juego.";
if (!(v.mb > 0)) return "Pon la velocidad de tu conexión.";
var real = v.mb * Number(v.c), s = v.gb * 8000 / real;
var h = Math.floor(s / 3600), m = Math.round((s - h * 3600) / 60);
if (m === 60) { h++; m = 0; }
return [["Tiempo de descarga", (h > 0 ? h + " h " : "") + m + " min", "texto"], ["Tiempo en horas", s / 3600, "horas"],
        ["Velocidad real estimada (Mbps)", real, "int"], ["Velocidad real (MB/s)", real / 8, "num"],
        ["GB por hora", real / 8 * 3600 / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los juegos se miden en <strong>gigabytes (GB)</strong> y la fibra en <strong>megabits por segundo (Mbps)</strong>. Un byte son 8 bits, así que 1 GB son 8.000 megabits. Se divide entre la velocidad real, que es menor que la contratada:</p>
<code class="formula">segundos = GB × 8.000 ÷ (Mbps × aprovechamiento)</code>
<p>Por cable se suele llegar al 90 % de lo contratado. Por wifi depende mucho de la distancia y del router: cerca, un 60 % es habitual; con paredes de por medio, puede bajar al 30 % o menos.</p>
<h2>Ejemplo</h2>
<p>Un juego de 100 GB con fibra de 600 Mbps por cable: 600 × 0,9 = 540 Mbps reales, que son 67,5 MB/s. 100 × 8.000 ÷ 540 = 1.481 segundos, unos <strong>25 minutos</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Es el tiempo mínimo: los servidores de PlayStation, Xbox, Nintendo o Steam a veces van más lentos en días de lanzamiento, y la descarga se reparte con lo que estén usando otros en casa. Si la consola instala mientras descarga, también puede tardar algo más al final.</p>
""",
        "faq": [
            ("¿Cuánto tarda en descargar 100 GB con 300 megas?", "Por cable, unos 50 minutos. Por wifi cerca del router, alrededor de 1 h 15 min."),
            ("¿Por qué descargo más lento de lo que tengo contratado?", "Por el wifi, por el servidor de la tienda o porque otros aparatos están usando la conexión. Prueba con cable y en otra hora."),
            ("¿Qué diferencia hay entre MB/s y Mbps?", "MB/s son megabytes por segundo, lo que suelen mostrar las consolas; Mbps son megabits por segundo, lo que se contrata. 1 MB/s son 8 Mbps."),
        ],
        "relacionadas": ["ancho-banda-necesario", "alcance-wifi-paredes", "tiempo-transferencia-usb", "copia-seguridad-tiempo"],
    },
    {
        "slug": "consumo-televisor-pulgadas",
        "titulo": "Calculadora del consumo de un televisor según las pulgadas",
        "titulo_seo": "Cuánto gasta una tele de 55 o 65 pulgadas al año: consumo y coste de luz",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los vatios, los kWh y lo que cuesta al año tener encendida una tele según las pulgadas, si es LED u OLED y las horas que la ves.",
        "palabras": ["consumo television 55 pulgadas", "cuanto gasta una tele al año", "consumo tele oled", "vatios televisor 65 pulgadas", "coste luz television", "consumo tv led kwh"],
        "intro": "Pon las pulgadas, la tecnología y las horas que está encendida al día. Si sabes los vatios de tu tele (vienen en la etiqueta energética), ponlos y se usarán en lugar de la estimación.",
        "campos": [
            {"id": "pul", "etiqueta": "Tamaño de la pantalla", "valor": 55, "paso": "any", "min": 0, "unidad": "pulgadas"},
            {"id": "t", "etiqueta": "Tecnología", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "LED o LCD"), ("1.1", "QLED o Mini LED"), ("1.3", "OLED")]},
            {"id": "w", "etiqueta": "Vatios de tu tele (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Déjalo en 0 para estimarlo por el tamaño."},
            {"id": "h", "etiqueta": "Horas encendida al día", "valor": 4, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "pre", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.h >= 0) || v.h > 24) return "Las horas al día tienen que estar entre 0 y 24.";
if (!(v.pre > 0)) return "Pon el precio de la luz.";
var p = v.w;
if (!(p > 0)) {
  if (!(v.pul > 0)) return "Pon las pulgadas de la tele o sus vatios.";
  var cm = v.pul * 2.54, area = cm * cm * 0.4273 / 100;
  p = area * Number(v.t) + 10;
}
var kwh = (p * v.h + 0.5 * (24 - v.h)) * 365 / 1000;
return [["Potencia encendida (W)", p, "int"], ["Consumo al año (kWh)", kwh, "int"], ["Coste al año", kwh * v.pre, "eur"],
        ["Coste al mes", kwh * v.pre / 12, "eur"], ["Coste por hora de tele", p / 1000 * v.pre, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El consumo de una tele crece con la superficie de la pantalla. Para una pantalla 16:9, la superficie en decímetros cuadrados es más o menos 0,427 × (pulgadas × 2,54)² ÷ 100. Se estima la potencia con <strong>1 W por dm² en una LED</strong>, 1,1 en una QLED o Mini LED y 1,3 en una OLED, más unos 10 W de la electrónica. Es el consumo típico con imagen normal; con HDR y el brillo al máximo puede ser bastante más.</p>
<code class="formula">kWh al año = (W × horas + 0,5 W × horas en espera) × 365 ÷ 1.000</code>
<h2>Ejemplo</h2>
<p>Una tele LED de 55 pulgadas tiene unos 83 dm² de pantalla: unos 93 W. Encendida 4 horas al día y en espera el resto, gasta unos <strong>140 kWh al año</strong>, que a 0,15 €/kWh son 21 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>La etiqueta energética europea indica los vatios en modo SDR y en HDR: si los pones en la casilla de vatios, el cálculo será más exacto. Bajar el brillo, quitar el modo «vívido» y activar el sensor de luz ambiente puede reducir el consumo un 20–30 %.</p>
""",
        "faq": [
            ("¿Cuánto consume una tele de 55 pulgadas?", "Una LED de 55 pulgadas suele consumir entre 70 y 120 W encendida, y una OLED algo más. En espera, menos de 0,5 W."),
            ("¿Gasta más una tele OLED que una LED?", "Con imágenes claras, sí: una OLED puede gastar un 20–30 % más. Con escenas oscuras gasta menos, porque sus píxeles negros están apagados."),
            ("¿Cuánto cuesta tener la tele encendida una hora?", "Con una tele de 100 W y la luz a 0,15 €/kWh, 1,5 céntimos por hora."),
        ],
        "relacionadas": ["consumo-aparatos-en-espera", "consumo-ordenador", "tamano-imagen-proyector", "coste-carga-dispositivos-anual"],
    },
    {
        "slug": "precio-por-gb-tarifa-movil",
        "titulo": "Calculadora del precio por GB de una tarifa móvil",
        "titulo_seo": "Comparar tarifas móviles: cuánto pagas por cada GB de datos",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Compara dos tarifas de móvil o de fibra y móvil: calcula los euros por GB, lo que pagas por cada GB que de verdad gastas y la diferencia al año.",
        "palabras": ["precio por gb tarifa movil", "comparar tarifas moviles", "euros por gb", "tarifa movil mas barata por gb", "cuanto pago por cada gb", "comparador tarifas datos"],
        "intro": "Pon el precio al mes y los GB de cada tarifa (0 si son ilimitados) y los GB que gastas de verdad al mes; los ves en los ajustes del móvil o en la app de tu compañía.",
        "campos": [
            {"id": "pa", "etiqueta": "Precio de la tarifa A al mes", "valor": 10, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ga", "etiqueta": "GB de la tarifa A (0 = ilimitados)", "valor": 30, "paso": "any", "min": 0, "unidad": "GB"},
            {"id": "pb", "etiqueta": "Precio de la tarifa B al mes", "valor": 15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "gbb", "etiqueta": "GB de la tarifa B (0 = ilimitados)", "valor": 100, "paso": "any", "min": 0, "unidad": "GB"},
            {"id": "uso", "etiqueta": "GB que gastas al mes", "valor": 20, "paso": "any", "min": 0, "unidad": "GB"},
        ],
        "calculo": r"""
if (!(v.pa > 0) || !(v.pb > 0)) return "Pon el precio de las dos tarifas.";
if (!(v.ga >= 0) || !(v.gbb >= 0)) return "Pon los GB de las dos tarifas (0 si son ilimitados).";
var r = [];
r.push(["Tarifa A: euros por GB incluido", v.ga > 0 ? v.pa / v.ga : "Ilimitados", v.ga > 0 ? "eur" : "texto"]);
r.push(["Tarifa B: euros por GB incluido", v.gbb > 0 ? v.pb / v.gbb : "Ilimitados", v.gbb > 0 ? "eur" : "texto"]);
if (v.uso > 0) {
  r.push(["Tarifa A: euros por GB que gastas", v.pa / v.uso, "eur"]);
  r.push(["Tarifa B: euros por GB que gastas", v.pb / v.uso, "eur"]);
  var okA = v.ga === 0 || v.ga >= v.uso, okB = v.gbb === 0 || v.gbb >= v.uso;
  var txt;
  if (okA && okB) txt = v.pa < v.pb ? "La A: te llega y es más barata" : (v.pb < v.pa ? "La B: te llega y es más barata" : "Cuestan lo mismo y las dos te llegan");
  else if (okA) txt = "La A: la B no te llega para lo que gastas";
  else if (okB) txt = "La B: la A no te llega para lo que gastas";
  else txt = "Ninguna te llega para lo que gastas";
  r.push(["Te conviene", txt, "texto"]);
}
r.push(["Diferencia de precio al año", Math.abs(v.pa - v.pb) * 12, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El precio por GB incluido es el precio de la tarifa dividido entre los GB que trae. Sirve para ver qué tarifa ofrece más datos por euro, pero lo que importa de verdad es lo que pagas por cada GB que <strong>gastas</strong>: si tu tarifa trae 100 GB y usas 20, cada GB te sale cinco veces más caro de lo que parece.</p>
<code class="formula">€/GB incluido = precio ÷ GB de la tarifa<br>€/GB gastado = precio ÷ GB que usas al mes</code>
<p>La recomendación elige la tarifa más barata entre las que te llegan para lo que gastas.</p>
<h2>Ejemplo</h2>
<p>La tarifa A cuesta 10 € con 30 GB (0,33 €/GB) y la B 15 € con 100 GB (0,15 €/GB). La B parece más barata por GB, pero si gastas 20 GB al mes te llega con la A, y te ahorras <strong>60 € al año</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Deja un margen de un 20–30 % sobre lo que gastas normalmente, por los meses de vacaciones o si te quedas sin wifi. Compara también los minutos, la permanencia y la velocidad del 5G, que no entran en el cálculo.</p>
""",
        "faq": [
            ("¿Cuántos GB necesito al mes?", "Con wifi en casa y el trabajo, de 10 a 20 GB suelen bastar. Si ves vídeo o usas el móvil como router fuera de casa, de 50 GB en adelante."),
            ("¿Dónde veo los GB que gasto?", "En los ajustes del móvil, en el apartado de datos móviles, o en la app o el área de cliente de tu compañía."),
            ("¿Merece la pena una tarifa de datos ilimitados?", "Solo si gastas mucho de forma habitual. Si no, pagas por datos que no usas."),
        ],
        "relacionadas": ["coste-suscripciones-streaming-anual", "consumo-datos-videollamada", "ancho-banda-necesario", "coste-por-tb-disco"],
    },
    {
        "slug": "velocidad-wifi-real-estandar",
        "titulo": "Calculadora de la velocidad real del wifi según el estándar",
        "titulo_seo": "Velocidad real del wifi 5, wifi 6 y wifi 7 según el canal y las antenas",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la velocidad teórica y la real que puedes esperar del wifi 4, 5, 6 o 7 según el ancho de canal, las antenas del dispositivo y la distancia al router.",
        "palabras": ["velocidad real wifi 6", "velocidad maxima wifi 5", "wifi 7 velocidad real", "ancho de canal wifi velocidad", "velocidad wifi 2x2", "cuantos megas da el wifi"],
        "intro": "Elige el estándar que soportan a la vez el router y el dispositivo (el más bajo de los dos), el ancho de canal y las antenas o flujos del dispositivo, que suele ser 2 en móviles y portátiles.",
        "campos": [
            {"id": "e", "etiqueta": "Estándar wifi", "tipo": "opciones", "valor": "6",
             "opciones": [("4", "Wifi 4 (802.11n)"), ("5", "Wifi 5 (802.11ac)"), ("6", "Wifi 6 o 6E (802.11ax)"), ("7", "Wifi 7 (802.11be)")]},
            {"id": "c", "etiqueta": "Ancho de canal", "tipo": "opciones", "valor": "80",
             "opciones": [("20", "20 MHz (habitual en 2,4 GHz)"), ("40", "40 MHz"), ("80", "80 MHz (habitual en 5 GHz)"), ("160", "160 MHz"), ("320", "320 MHz (solo wifi 7 en 6 GHz)")]},
            {"id": "f", "etiqueta": "Antenas o flujos del dispositivo", "valor": 2, "paso": 1, "min": 1, "max": 4,
             "ayuda": "Si el router tiene menos, pon el número del router."},
            {"id": "d", "etiqueta": "Dónde estás", "tipo": "opciones", "valor": "0.6",
             "opciones": [("0.6", "En la misma habitación que el router"), ("0.4", "Una pared de por medio"), ("0.2", "Dos paredes o más, u otra planta")]},
            {"id": "fib", "etiqueta": "Velocidad de tu fibra (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "Mbps"},
        ],
        "calculo": r"""
var t = {"4": {"20": 72.2, "40": 150}, "5": {"20": 86.7, "40": 200, "80": 433.3, "160": 866.7},
         "6": {"20": 143.4, "40": 286.8, "80": 600.5, "160": 1201}, "7": {"20": 172.1, "40": 344.1, "80": 720.6, "160": 1441.2, "320": 2882.4}}[v.e];
var flujo = t[v.c];
if (!flujo) return "El wifi " + v.e + " no admite canales de " + v.c + " MHz. Elige un ancho de canal menor.";
if (!(v.f >= 1 && v.f <= 4)) return "Pon entre 1 y 4 antenas o flujos.";
var f = Math.round(v.f), phy = flujo * f, real = phy * Number(v.d);
var r = [["Velocidad teórica de enlace (Mbps)", phy, "int"], ["Velocidad real estimada (Mbps)", real, "int"], ["Velocidad real (MB/s)", real / 8, "num"]];
if (v.fib > 0) {
  r.push(["Velocidad de internet que notarás (Mbps)", Math.min(real, v.fib * 0.95), "int"]);
  r.push(["Qué te limita", real < v.fib * 0.95 ? "El wifi" : "Tu fibra", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada estándar tiene una velocidad máxima de enlace por cada flujo espacial (antena), que depende del ancho de canal. Son las cifras de la modulación más alta de cada estándar: 64-QAM en wifi 4, 256-QAM en wifi 5, 1024-QAM en wifi 6 y 4096-QAM en wifi 7.</p>
<ul>
<li><strong>Wifi 5 a 80 MHz:</strong> 433 Mbps por flujo.</li>
<li><strong>Wifi 6 a 80 MHz:</strong> 600 Mbps por flujo; a 160 MHz, 1.201.</li>
<li><strong>Wifi 7 a 160 MHz:</strong> 1.441 Mbps por flujo; a 320 MHz, 2.882.</li>
</ul>
<code class="formula">velocidad teórica = Mbps por flujo × flujos<br>velocidad real ≈ teórica × factor de distancia</code>
<p>En la práctica, por las cabeceras del protocolo y porque el aire se comparte, cerca del router se consigue alrededor del 60 % de la velocidad de enlace. Con una pared baja la señal y la modulación, y se estima el 40 %; con dos paredes o más, el 20 %.</p>
<h2>Ejemplo</h2>
<p>Un móvil con wifi 6 y 2 antenas, en un canal de 80 MHz, enlaza a 600,5 × 2 = 1.201 Mbps. En la misma habitación del router puede llegar a unos <strong>720 Mbps reales</strong>; con una pared de por medio, a unos 480.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación para una red sin muchas interferencias. En la banda de 2,4 GHz, con canales de 20 MHz y muchos vecinos, la velocidad real puede ser bastante menor. Si te queda lejos el router, un sistema mesh o un punto de acceso por cable mejora más que cambiar de estándar.</p>
""",
        "faq": [
            ("¿Cuál es la velocidad real del wifi 6?", "Con un móvil o portátil de 2 antenas en 5 GHz y 80 MHz, entre 500 y 800 Mbps cerca del router. Con 160 MHz puede pasar de 1 Gbps."),
            ("¿Por qué mi wifi no llega a los 600 megas de la fibra?", "Porque el wifi pierde velocidad con la distancia y las paredes, y porque el dispositivo puede tener solo 1 o 2 antenas o usar la banda de 2,4 GHz."),
            ("¿Merece la pena el wifi 7?", "Si tienes fibra de más de 1 Gbps y dispositivos compatibles, sí. Con fibras de 300 a 600 Mbps, el wifi 6 ya es suficiente cerca del router."),
        ],
        "relacionadas": ["alcance-wifi-paredes", "ancho-banda-necesario", "tiempo-descarga-juego-consola", "latencia-distancia"],
    },
    {
        "slug": "tiempo-impresion-3d-pieza",
        "titulo": "Calculadora de tiempo de impresión 3D de una pieza",
        "titulo_seo": "Cuánto tarda en imprimirse una pieza en 3D según el peso y la velocidad",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto tarda en imprimirse una pieza en 3D según los gramos de filamento, el material, la velocidad, la altura de capa y el ancho de línea.",
        "palabras": ["tiempo impresion 3d", "cuanto tarda en imprimir una pieza 3d", "calcular tiempo impresora 3d", "metros de filamento por gramo", "caudal volumetrico impresion 3d", "velocidad impresion 3d tiempo"],
        "intro": "Pon los gramos de filamento de la pieza (el laminador te los dice, o pesa una pieza igual), el material y los ajustes de impresión. El resultado es una estimación: el laminador da un tiempo más exacto para cada pieza.",
        "campos": [
            {"id": "g", "etiqueta": "Peso de la pieza", "valor": 50, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "mat", "etiqueta": "Material", "tipo": "opciones", "valor": "1.24",
             "opciones": [("1.24", "PLA (1,24 g/cm³)"), ("1.27", "PETG (1,27 g/cm³)"), ("1.04", "ABS (1,04 g/cm³)"), ("1.07", "ASA (1,07 g/cm³)"), ("1.21", "TPU flexible (1,21 g/cm³)")]},
            {"id": "vel", "etiqueta": "Velocidad de impresión", "valor": 60, "paso": "any", "min": 0, "unidad": "mm/s"},
            {"id": "h", "etiqueta": "Altura de capa", "valor": 0.2, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "w", "etiqueta": "Ancho de línea", "valor": 0.45, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "d", "etiqueta": "Diámetro del filamento", "tipo": "opciones", "valor": "1.75",
             "opciones": [("1.75", "1,75 mm"), ("2.85", "2,85 mm")]},
        ],
        "calculo": r"""
if (!(v.g > 0)) return "Pon los gramos de la pieza.";
if (!(v.vel > 0) || !(v.h > 0) || !(v.w > 0)) return "Pon la velocidad, la altura de capa y el ancho de línea.";
var vol = v.g / Number(v.mat) * 1000, caudal = v.vel * v.h * v.w, ef = caudal * 0.6;
var seg = vol / ef + 300, horas = seg / 3600, hh = Math.floor(horas), mm = Math.round((horas - hh) * 60);
if (mm === 60) { hh++; mm = 0; }
var r = Number(v.d) / 2, metros = vol / (Math.PI * r * r) / 1000;
var res = [["Tiempo de impresión", hh + " h " + mm + " min", "texto"], ["Tiempo (horas)", horas, "num"], ["Volumen de plástico (cm³)", vol / 1000, "num"],
           ["Filamento (metros)", metros, "num"], ["Caudal a la velocidad indicada (mm³/s)", caudal, "num"]];
if (caudal > 15) res.push(["Aviso", "Más de 15 mm³/s es mucho para un hotend normal: puede faltar plástico", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La impresora va depositando un hilo de plástico de una altura de capa por un ancho de línea. Lo que tarda depende del volumen de plástico que hay que poner y de lo rápido que lo pone, el <strong>caudal volumétrico</strong>:</p>
<code class="formula">volumen (mm³) = gramos ÷ densidad × 1.000<br>caudal (mm³/s) = velocidad × altura de capa × ancho de línea<br>tiempo ≈ volumen ÷ (caudal × 0,6) + 5 min</code>
<p>El factor 0,6 tiene en cuenta que la impresora no va siempre a la velocidad indicada: acelera y frena en cada esquina, hace desplazamientos sin extruir y los perímetros y la primera capa van más despacio. Se suman unos 5 minutos de calentamiento y nivelado. Los metros de filamento salen de dividir el volumen entre la sección del hilo.</p>
<h2>Ejemplo</h2>
<p>Una pieza de 50 g de PLA son 40,3 cm³ de plástico y unos 16,8 metros de filamento de 1,75 mm. A 60 mm/s con capas de 0,2 mm y líneas de 0,45 mm, el caudal es de 5,4 mm³/s; con el factor de 0,6 tarda unas <strong>3 h 32 min</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Las impresoras rápidas modernas con buenas aceleraciones pueden acercarse a un factor de 0,8; las más antiguas o con muchos detalles pequeños, a 0,4. Si quieres imprimir más rápido, subir la altura de capa ayuda más que subir la velocidad, porque reduce el número de capas sin aumentar tanto los frenazos.</p>
""",
        "faq": [
            ("¿Cuánto tarda en imprimirse una pieza de 100 g?", "Con una impresora normal a 60 mm/s y capas de 0,2 mm, unas 7 horas. Con una impresora rápida a 200 mm/s, unas 2 o 3 horas."),
            ("¿Cuántos metros de filamento tiene un kilo de PLA?", "Unos 330 metros de filamento de 1,75 mm, y unos 125 metros de 2,85 mm."),
            ("¿Qué caudal aguanta un hotend?", "Un hotend normal funde bien hasta unos 10–15 mm³/s de PLA. Los de alto caudal llegan a 25–40 mm³/s."),
        ],
        "relacionadas": ["coste-impresion-3d", "consumo-impresora-3d", "tiempo-render-video", "coste-electrico-servidor"],
    },
    {
        "slug": "tamano-gif-animado",
        "titulo": "Calculadora del tamaño de un GIF animado",
        "titulo_seo": "Cuánto pesa un GIF animado según la resolución, los fotogramas y los colores",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto pesa un GIF animado según el ancho, el alto, la duración, los fotogramas por segundo, los colores de la paleta y el tipo de imagen.",
        "palabras": ["cuanto pesa un gif", "tamaño gif animado", "calcular peso gif", "reducir tamaño gif", "gif cuantos megas", "fotogramas gif peso"],
        "intro": "Pon el tamaño del GIF en píxeles, cuántos segundos dura, los fotogramas por segundo y los colores. El tipo de imagen influye mucho: un dibujo con colores planos se comprime mucho mejor que un trozo de vídeo.",
        "campos": [
            {"id": "w", "etiqueta": "Ancho", "valor": 480, "paso": 1, "min": 1, "unidad": "píxeles"},
            {"id": "h", "etiqueta": "Alto", "valor": 270, "paso": 1, "min": 1, "unidad": "píxeles"},
            {"id": "s", "etiqueta": "Duración", "valor": 5, "paso": "any", "min": 0, "unidad": "segundos"},
            {"id": "fps", "etiqueta": "Fotogramas por segundo", "valor": 15, "paso": 1, "min": 1, "max": 50},
            {"id": "col", "etiqueta": "Colores de la paleta", "tipo": "opciones", "valor": "256",
             "opciones": [("256", "256 colores (8 bits)"), ("128", "128 colores (7 bits)"), ("64", "64 colores (6 bits)"), ("32", "32 colores (5 bits)"), ("16", "16 colores (4 bits)")]},
            {"id": "tipo", "etiqueta": "Tipo de imagen", "tipo": "opciones", "valor": "0.8",
             "opciones": [("0.15", "Dibujo, icono o pixel art con colores planos"), ("0.4", "Captura de pantalla o animación con degradados"), ("0.8", "Trozo de vídeo o foto real")]},
        ],
        "calculo": r"""
if (!(v.w > 0) || !(v.h > 0)) return "Pon el ancho y el alto en píxeles.";
if (!(v.s > 0) || !(v.fps > 0)) return "Pon la duración y los fotogramas por segundo.";
var fr = Math.max(1, Math.round(v.s * v.fps)), bits = Math.log2(Number(v.col));
var bruto = v.w * v.h * fr * bits / 8, peso = bruto * Number(v.tipo);
var r = [["Peso estimado del GIF (MB)", peso / 1e6, "num"], ["Fotogramas", fr, "int"], ["Peso de cada fotograma (KB)", peso / fr / 1000, "num"],
         ["Peso sin comprimir (MB)", bruto / 1e6, "num"], ["Píxeles por fotograma", v.w * v.h, "int"]];
if (peso > 10e6) r.push(["Aviso", "Más de 10 MB es mucho para una web o un chat: baja la resolución, los fotogramas por segundo o los colores, o usa un vídeo MP4 o un WebP animado", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un GIF guarda cada fotograma como una imagen de hasta 256 colores: cada píxel ocupa tantos bits como hagan falta para numerar los colores de la paleta (8 bits para 256, 4 bits para 16). Después se comprime con el algoritmo LZW, que funciona muy bien con zonas del mismo color y mal con el ruido y los degradados de un vídeo.</p>
<code class="formula">fotogramas = duración × fotogramas por segundo<br>sin comprimir = ancho × alto × fotogramas × bits por píxel ÷ 8<br>peso ≈ sin comprimir × factor de compresión</code>
<p>El factor es de 0,15 para dibujos con colores planos, de 0,4 para capturas de pantalla o animaciones con degradados y de 0,8 para vídeo real. En MB se cuenta 1 MB = 1.000.000 bytes.</p>
<h2>Ejemplo</h2>
<p>Un GIF de 480 × 270 píxeles, de 5 segundos a 15 fotogramas por segundo, tiene 75 fotogramas. Con 256 colores son 480 × 270 × 75 × 8 ÷ 8 = 9,72 MB sin comprimir; si es un trozo de vídeo, pesará unos <strong>7,8 MB</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: los programas que crean GIF pueden ahorrar mucho guardando solo lo que cambia entre fotogramas, y el tramado (dithering) lo hace pesar más. Para bajar el peso, lo que más ayuda es reducir la resolución, porque el peso baja con el cuadrado del tamaño: un GIF a la mitad de ancho y de alto pesa una cuarta parte. Un vídeo MP4 de la misma escena suele pesar diez veces menos.</p>
""",
        "faq": [
            ("¿Por qué los GIF pesan tanto?", "Porque guardan cada fotograma casi como una imagen independiente y su compresión es antigua. Con vídeo real, un GIF de pocos segundos pasa fácilmente de 5 MB."),
            ("¿Cómo reduzco el peso de un GIF?", "Baja la resolución, deja 10–15 fotogramas por segundo, recorta la duración y reduce la paleta a 64 o 128 colores. Lo primero es lo que más se nota."),
            ("¿Cuántos colores puede tener un GIF?", "Como máximo 256 colores por fotograma. Por eso los degradados y las fotos se ven con bandas o con puntitos de tramado."),
        ],
        "relacionadas": ["peso-imagen-web", "profundidad-color-bits", "tasa-compresion-zip", "tiempo-carga-pagina-web"],
    },
    {
        "slug": "consumo-router-wifi-anual",
        "titulo": "Calculadora de consumo del router wifi",
        "titulo_seo": "Cuánto gasta el router wifi al año, con la ONT y los repetidores",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos kWh y cuántos euros gastan al año el router, la ONT de fibra y los repetidores o nodos mesh encendidos todo el día.",
        "palabras": ["cuanto consume un router", "consumo router wifi al año", "cuanto gasta el router encendido", "consumo ont fibra", "consumo repetidor wifi", "apagar router por la noche ahorro"],
        "intro": "Pon los vatios de cada aparato (vienen en la etiqueta o en el manual; si no los sabes, deja los valores típicos), cuántas horas al día están encendidos y lo que pagas por kWh en tu factura.",
        "campos": [
            {"id": "r", "etiqueta": "Consumo del router", "valor": 10, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "o", "etiqueta": "Consumo de la ONT de fibra (0 si va dentro del router)", "valor": 0, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "nr", "etiqueta": "Repetidores o nodos mesh", "valor": 1, "paso": 1, "min": 0},
            {"id": "wr", "etiqueta": "Consumo de cada repetidor o nodo", "valor": 5, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "h", "etiqueta": "Horas encendidos al día", "valor": 24, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.h > 0) || v.h > 24) return "Pon las horas al día, entre 0 y 24.";
var w = (v.r || 0) + (v.o || 0) + (v.nr || 0) * (v.wr || 0);
if (!(w > 0)) return "Pon el consumo de al menos un aparato.";
var kwh = w * v.h * 365 / 1000, r = [["Potencia total (W)", w, "num"], ["Consumo al año (kWh)", kwh, "num"], ["Consumo al mes (kWh)", kwh / 12, "num"]];
if (v.p > 0) {
  r.push(["Coste al año", kwh * v.p, "eur"]);
  r.push(["Coste al mes", kwh * v.p / 12, "eur"]);
  if (v.h > 16) r.push(["Ahorro al año si lo apagas 8 horas por la noche", w * 8 * 365 / 1000 * v.p, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman los vatios de todos los aparatos de la red y se multiplican por las horas que están encendidos en un año. Al dividir entre 1.000 salen los kWh, que es lo que cobra la compañía eléctrica.</p>
<code class="formula">kWh al año = (router + ONT + repetidores × vatios de cada uno) × horas al día × 365 ÷ 1.000<br>coste = kWh × precio del kWh</code>
<p>Valores típicos: un router de fibra con wifi consume de 6 a 15 W; una ONT separada, de 4 a 6 W; un repetidor wifi, de 3 a 6 W, y un nodo mesh, de 5 a 10 W. Consumen casi lo mismo con mucho o con poco tráfico.</p>
<h2>Ejemplo</h2>
<p>Un router de 10 W y un repetidor de 5 W encendidos todo el día: 15 W × 24 h × 365 = <strong>131,4 kWh al año</strong>. A 0,15 €/kWh son unos 19,71 € al año, 1,64 € al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>El router es uno de los aparatos que más horas está encendido en casa, pero gasta poco: menos que una bombilla LED encendida todo el día en muchos casos. Apagarlo por la noche ahorra algo, aunque deja sin servicio la alarma, el teléfono fijo por fibra y los aparatos que se actualizan de madrugada. Muchos routers permiten programar el apagado solo del wifi, que es la parte que más gasta. El precio del kWh lo encuentras en tu factura: usa el precio medio con impuestos.</p>
""",
        "faq": [
            ("¿Cuánto consume un router al año?", "Un router de fibra de unos 10 W encendido todo el día gasta unos 88 kWh al año: a 0,15 €/kWh, unos 13 €."),
            ("¿Merece la pena apagar el router por la noche?", "Ahorra poco: con 10 W y 8 horas apagado cada noche, unos 29 kWh al año, alrededor de 4 €. Puede compensar más programar el apagado del wifi."),
            ("¿Cuánto gasta un repetidor wifi?", "Entre 3 y 6 W. Encendido todo el día, de 26 a 53 kWh al año, entre 4 y 8 € a 0,15 €/kWh."),
        ],
        "relacionadas": ["consumo-aparatos-en-espera", "consumo-electrodomesticos", "consumo-ordenador", "velocidad-wifi-real-estandar"],
    },
    {
        "slug": "autonomia-dron-bateria",
        "titulo": "Calculadora de autonomía de un dron",
        "titulo_seo": "Cuántos minutos vuela un dron según la batería y el peso",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Estima los minutos de vuelo de un dron según la capacidad de la batería en mAh, su voltaje y el peso del dron, o la potencia que gasta.",
        "palabras": ["autonomia dron", "cuanto vuela un dron", "minutos de vuelo dron bateria", "calcular tiempo de vuelo dron", "dron mah minutos", "tiempo de vuelo drone"],
        "intro": "Pon la capacidad de la batería (mAh) y su voltaje, que vienen impresos en ella. Si no sabes cuánto consume el dron, se estima con su peso en vuelo, con la batería y la cámara puestas.",
        "campos": [
            {"id": "mah", "etiqueta": "Capacidad de la batería", "valor": 2590, "paso": "any", "min": 0, "unidad": "mAh"},
            {"id": "vol", "etiqueta": "Voltaje de la batería", "valor": 7.32, "paso": "any", "min": 0, "unidad": "V"},
            {"id": "modo", "etiqueta": "Consumo del dron", "tipo": "opciones", "valor": "peso", "opciones": [("peso", "Estimarlo con el peso del dron"), ("w", "Sé la potencia en vuelo (W)")]},
            {"id": "g", "etiqueta": "Peso del dron en vuelo", "valor": 249, "paso": "any", "min": 0, "unidad": "g", "segun": {"modo": {"peso": "Peso del dron en vuelo", "w": None}}},
            {"id": "w", "etiqueta": "Potencia media en vuelo", "valor": 30, "paso": "any", "min": 0, "unidad": "W", "segun": {"modo": {"peso": None, "w": "Potencia media en vuelo"}}},
            {"id": "res", "etiqueta": "Reserva para aterrizar", "valor": 20, "paso": "any", "min": 0, "max": 90, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.mah > 0) || !(v.vol > 0)) return "Pon la capacidad y el voltaje de la batería.";
var wh = v.mah * v.vol / 1000, p;
if (v.modo === "w") { if (!(v.w > 0)) return "Pon la potencia en vuelo."; p = v.w; }
else { if (!(v.g > 0)) return "Pon el peso del dron."; p = v.g / 1000 * 130; }
var res = v.res >= 0 && v.res < 100 ? v.res : 0, t = wh / p * 60;
return [["Tiempo de vuelo hasta agotar la batería (min)", t, "num"], ["Tiempo de vuelo dejando la reserva (min)", t * (1 - res / 100), "num"],
        ["Con viento o vuelo rápido, unos (min)", t * (1 - res / 100) * 0.8, "num"], ["Energía de la batería (Wh)", wh, "num"], ["Potencia en vuelo (W)", p, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La energía de la batería, en vatios hora, es su capacidad por su voltaje. El tiempo de vuelo es esa energía entre la potencia que gastan los motores.</p>
<code class="formula">energía (Wh) = mAh × voltios ÷ 1.000<br>minutos = Wh ÷ potencia (W) × 60</code>
<p>Si no sabes la potencia, se estima en unos <strong>130 W por kilo</strong> de peso en vuelo, que es lo que gastan en vuelo estacionario los drones plegables de cámara actuales según sus baterías y autonomías publicadas. Los drones de carreras (FPV) o los de varios kilos con cargas pueden gastar bastante más: si conoces su consumo, elige «Sé la potencia».</p>
<h2>Ejemplo</h2>
<p>Un dron de 249 g con una batería de 2.590 mAh y 7,32 V: 2.590 × 7,32 ÷ 1.000 = 18,96 Wh. La potencia estimada es 0,249 × 130 = 32,4 W, así que vuela unos 18,96 ÷ 32,4 × 60 = <strong>35,1 minutos</strong> hasta agotar la batería, y unos 28 minutos dejando un 20 % de reserva.</p>
<h2>Cómo interpretarlo</h2>
<p>Los minutos que anuncian los fabricantes se miden sin viento, a velocidad constante y hasta vaciar la batería. En la práctica, el viento, el frío (que reduce la capacidad de la batería), volar rápido y subir mucho acortan el vuelo; por eso se muestra también un tiempo un 20 % menor. Aterriza siempre con reserva: la mayoría de drones fuerzan el regreso a casa cuando la batería baja de un 15 a un 25 %.</p>
""",
        "faq": [
            ("¿Cuántos minutos vuela un dron?", "Un dron de juguete, de 5 a 10 minutos; uno de cámara plegable, de 25 a 45 minutos sin viento, y uno de carreras FPV, de 3 a 8 minutos."),
            ("¿Cómo calculo los Wh de la batería de un dron?", "Multiplica los mAh por los voltios y divide entre 1.000. Una batería de 2.590 mAh y 7,32 V tiene unos 19 Wh."),
            ("¿Por qué mi dron vuela menos de lo que dice el fabricante?", "Porque el dato oficial se mide en condiciones ideales. El viento, el frío, la velocidad y el desgaste de la batería pueden quitar un 20 o 30 % del tiempo."),
        ],
        "relacionadas": ["autonomia-bateria-mah", "duracion-bateria-portatil", "ciclos-carga-bateria-vida", "tiempo-carga-bateria-powerbank"],
    },
    {
        "slug": "consumo-consola-anual",
        "titulo": "Calculadora de consumo de una consola",
        "titulo_seo": "Cuánta luz gasta una consola al año según las horas de juego",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta al año una PlayStation, Xbox o Nintendo Switch según las horas de juego y el consumo en reposo.",
        "palabras": ["cuanto consume una ps5", "consumo consola al año", "cuanta luz gasta la play", "consumo xbox series x", "consumo nintendo switch", "gasto electrico consola"],
        "intro": "Elige la consola, cuántas horas juegas al día y lo que pagas por kWh. Las horas que no juegas, la consola gasta lo que tenga en reposo o en espera.",
        "campos": [
            {"id": "c", "etiqueta": "Consola", "tipo": "opciones", "valor": "200",
             "opciones": [("200", "PlayStation 5 o PS5 Slim (unos 200 W jugando)"), ("230", "PlayStation 5 Pro (unos 230 W)"), ("140", "PlayStation 4 (unos 140 W)"), ("170", "Xbox Series X (unos 170 W)"), ("75", "Xbox Series S (unos 75 W)"), ("15", "Nintendo Switch en la base (unos 15 W)"), ("propio", "Otra (pongo los vatios)")]},
            {"id": "w", "etiqueta": "Consumo jugando", "valor": 100, "paso": "any", "min": 0, "unidad": "W", "segun": {"c": {"200": None, "230": None, "140": None, "170": None, "75": None, "15": None, "propio": "Consumo jugando"}}},
            {"id": "h", "etiqueta": "Horas de juego al día", "valor": 2, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "e", "etiqueta": "Consumo en reposo o espera el resto del día", "valor": 1, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = v.c === "propio" ? v.w : Number(v.c);
if (!(w > 0)) return "Pon el consumo de la consola jugando.";
if (!(v.h >= 0) || v.h > 24) return "Pon las horas de juego, entre 0 y 24.";
var kj = w * v.h * 365 / 1000, ke = (v.e || 0) * (24 - v.h) * 365 / 1000, k = kj + ke;
var r = [["Consumo al año (kWh)", k, "num"], ["Jugando (kWh al año)", kj, "num"], ["En reposo o espera (kWh al año)", ke, "num"]];
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste al mes", k * v.p / 12, "eur"]); if (v.h > 0) r.push(["Coste por hora de juego", w / 1000 * v.p, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica lo que gasta la consola jugando por las horas de juego del año, y se suma lo que gasta en reposo o en espera el resto del tiempo.</p>
<code class="formula">kWh al año = (vatios jugando × horas de juego + vatios en espera × horas restantes) × 365 ÷ 1.000</code>
<p>Los consumos jugando son valores medios con juegos exigentes, medidos en el enchufe: una PS5 gasta unos 200 W, una PS5 Pro unos 230 W, una Xbox Series X unos 170 W, una Series S unos 75 W y una Switch en la base unos 15 W. Con juegos sencillos o viendo películas, bastante menos. En espera, la mayoría gasta de 0,5 a 2 W; en el modo de reposo con descargas y carga de mandos, de 3 a 10 W.</p>
<h2>Ejemplo</h2>
<p>Una PS5 con 2 horas de juego al día y 1 W en espera: 200 × 2 × 365 ÷ 1.000 = 146 kWh jugando y 1 × 22 × 365 ÷ 1.000 = 8 kWh en espera. En total, <strong>154 kWh al año</strong>: a 0,15 €/kWh, unos 23,10 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Una hora de PS5 cuesta unos 3 céntimos. A eso hay que sumar la tele o el monitor, que pueden gastar otro tanto (mira la calculadora de consumo del televisor). Si dejas la consola en modo de reposo con conexión a internet todas las noches, el gasto en espera sube: si no necesitas descargas automáticas, apágala del todo.</p>
""",
        "faq": [
            ("¿Cuánto consume una PS5 en una hora?", "Unos 200 W con juegos exigentes, es decir, 0,2 kWh: unos 3 céntimos a 0,15 €/kWh."),
            ("¿Cuánta luz gasta una consola al año?", "Con 2 horas de juego al día, una PS5 o una Xbox Series X gasta de 125 a 155 kWh al año, unos 20 €; una Switch, unos 11 kWh."),
            ("¿Gasta mucho la consola en modo reposo?", "En reposo con conexión a internet gasta de 3 a 10 W: si se deja así todas las horas que no se juega, puede sumar de 20 a 80 kWh al año."),
        ],
        "relacionadas": ["consumo-televisor-pulgadas", "consumo-aparatos-en-espera", "consumo-ordenador", "tiempo-descarga-juego-consola"],
    },
    {
        "slug": "consumo-proyector-anual",
        "titulo": "Calculadora de consumo de un proyector",
        "titulo_seo": "Cuánta luz gasta un proyector al año según las horas y la lámpara",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta al año un proyector de lámpara, LED o láser según las horas de uso, y lo que cuesta cambiar la lámpara.",
        "palabras": ["cuanto consume un proyector", "consumo proyector al año", "cuanta luz gasta un proyector", "consumo proyector modo eco", "proyector led consumo", "vida lampara proyector coste"],
        "intro": "Elige el tipo de proyector, cuántas horas lo usas al día y lo que pagas por kWh. Si es de lámpara, pon también cuántas horas dura y lo que cuesta una nueva para saber el gasto en lámparas.",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de proyector", "tipo": "opciones", "valor": "280",
             "opciones": [("280", "De lámpara, modo normal (unos 280 W)"), ("210", "De lámpara, modo eco (unos 210 W)"), ("120", "LED de salón (unos 120 W)"), ("250", "Láser de cine en casa (unos 250 W)"), ("40", "Mini proyector portátil (unos 40 W)"), ("propio", "Otro (pongo los vatios)")]},
            {"id": "w", "etiqueta": "Consumo encendido", "valor": 200, "paso": "any", "min": 0, "unidad": "W", "segun": {"t": {"280": None, "210": None, "120": None, "250": None, "40": None, "propio": "Consumo encendido"}}},
            {"id": "h", "etiqueta": "Horas de uso al día", "valor": 2, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "e", "etiqueta": "Consumo en espera el resto del día", "valor": 0.5, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "vl", "etiqueta": "Horas que dura la lámpara (opcional)", "valor": 4000, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "pl", "etiqueta": "Precio de una lámpara nueva (opcional)", "valor": 80, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var w = v.t === "propio" ? v.w : Number(v.t);
if (!(w > 0)) return "Pon el consumo del proyector encendido.";
if (!(v.h >= 0) || v.h > 24) return "Pon las horas de uso, entre 0 y 24.";
var hu = v.h * 365, ku = w * hu / 1000, ke = (v.e || 0) * (24 - v.h) * 365 / 1000, k = ku + ke;
var r = [["Consumo al año (kWh)", k, "num"], ["Encendido (kWh al año)", ku, "num"], ["En espera (kWh al año)", ke, "num"], ["Horas de uso al año", hu, "int"]];
if (v.p > 0) { r.push(["Coste de la luz al año", k * v.p, "eur"]); r.push(["Coste de la luz al mes", k * v.p / 12, "eur"]); if (v.h > 0) r.push(["Coste de la luz por película de 2 horas", w * 2 / 1000 * v.p, "eur"]); }
if (v.vl > 0 && v.pl > 0 && v.h > 0) {
  var lam = hu / v.vl * v.pl;
  r.push(["Gasto en lámparas al año", lam, "eur"]);
  r.push(["Años hasta cambiar la lámpara", v.vl / hu, "num"]);
  if (v.p > 0) r.push(["Coste total al año (luz y lámpara)", k * v.p + lam, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica lo que gasta el proyector encendido por las horas de uso del año y se suma lo que gasta en espera el resto del tiempo. Si es de lámpara, el gasto en lámparas es la parte de la vida de la lámpara que gastas cada año por su precio.</p>
<code class="formula">kWh al año = (vatios encendido × horas de uso + vatios en espera × horas restantes) × 365 ÷ 1.000<br>lámparas al año = horas de uso al año ÷ horas que dura la lámpara × precio de la lámpara</code>
<p>Los consumos son valores medios: un proyector de lámpara de cine en casa gasta de 250 a 350 W en modo normal y un 25 % menos en modo eco, un LED de salón de 80 a 150 W, un láser de 200 a 300 W y un mini proyector portátil de 20 a 60 W. Una lámpara dura de 3.000 a 5.000 horas en modo normal y bastante más en eco; los LED y los láser duran unas 20.000 horas y no se cambian.</p>
<h2>Ejemplo</h2>
<p>Un proyector de lámpara en modo normal, 2 horas al día y 0,5 W en espera: 280 × 730 ÷ 1.000 = 204,4 kWh encendido y 0,5 × 22 × 365 ÷ 1.000 = 4 kWh en espera. En total, <strong>208,4 kWh al año</strong>: a 0,15 €/kWh, unos 31,26 €. Con una lámpara de 80 € que dura 4.000 horas se gastan 730 ÷ 4.000 × 80 = 14,60 € al año en lámparas.</p>
<h2>Cómo interpretarlo</h2>
<p>Ver una película de 2 horas cuesta unos 8 céntimos de luz. En los proyectores de lámpara, el desgaste de la lámpara cuesta casi la mitad que la luz: el modo eco baja las dos cosas a la vez. A eso hay que sumar el altavoz o la barra de sonido y el reproductor que uses.</p>
""",
        "faq": [
            ("¿Cuánto consume un proyector en una hora?", "Un proyector de lámpara gasta unos 0,28 kWh en una hora en modo normal, unos 4 céntimos a 0,15 €/kWh; uno LED, menos de la mitad."),
            ("¿Gasta más un proyector o una tele?", "Un proyector de lámpara gasta más que una tele LED de 55 pulgadas (unos 100 W), pero da una imagen de 100 pulgadas o más. Un proyector LED gasta parecido a la tele."),
            ("¿Cuánto dura la lámpara de un proyector?", "De 3.000 a 5.000 horas en modo normal y de 6.000 a 10.000 en modo eco. Con 2 horas al día, de 4 a 7 años en modo normal."),
        ],
        "relacionadas": ["consumo-televisor-pulgadas", "consumo-aparatos-en-espera", "consumo-consola-anual", "consumo-ordenador"],
    },
    {
        "slug": "consumo-camaras-vigilancia-anual",
        "titulo": "Calculadora de consumo de cámaras de vigilancia",
        "titulo_seo": "Cuánta luz gastan las cámaras IP y el grabador al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gastan al año las cámaras de vigilancia IP, el grabador (NVR o DVR) y sus discos encendidos las 24 horas.",
        "palabras": ["cuanto consume una camara ip", "consumo camaras de vigilancia al año", "cuanta luz gasta una camara de seguridad", "consumo grabador nvr", "consumo dvr disco duro", "gasto electrico videovigilancia"],
        "intro": "Pon cuántas cámaras tienes y lo que gasta cada una, lo que gasta el grabador y cuántos discos duros lleva. Se calcula con todo encendido las 24 horas, como funciona un sistema de vigilancia.",
        "campos": [
            {"id": "n", "etiqueta": "Número de cámaras", "valor": 4, "paso": 1, "min": 0},
            {"id": "wc", "etiqueta": "Consumo de cada cámara (media del día y la noche)", "valor": 5, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "wg", "etiqueta": "Consumo del grabador sin discos (0 si no tienes)", "valor": 12, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "d", "etiqueta": "Discos duros del grabador", "valor": 1, "paso": 1, "min": 0},
            {"id": "wd", "etiqueta": "Consumo de cada disco duro", "valor": 5, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var wcam = (v.n || 0) * (v.wc || 0), wgr = (v.wg || 0) + (v.d || 0) * (v.wd || 0), w = wcam + wgr;
if (!(w > 0)) return "Pon las cámaras y lo que gastan, o el grabador.";
var h = 24 * 365, k = w * h / 1000;
var r = [["Consumo al año (kWh)", k, "num"], ["Potencia total encendida (W)", w, "num"], ["Cámaras (kWh al año)", wcam * h / 1000, "num"], ["Grabador y discos (kWh al año)", wgr * h / 1000, "num"]];
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste al mes", k * v.p / 12, "eur"]); if (v.n > 0) r.push(["Coste al año de cada cámara", (v.wc || 0) * h / 1000 * v.p, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un sistema de vigilancia está encendido todo el año, 8.760 horas. Se suman los vatios de las cámaras, del grabador y de sus discos duros y se multiplican por esas horas.</p>
<code class="formula">vatios = cámaras × vatios por cámara + grabador + discos × vatios por disco<br>kWh al año = vatios × 24 × 365 ÷ 1.000</code>
<p>Una cámara IP de casa gasta de 3 a 6 W, y algo más de noche con los infrarrojos encendidos; una motorizada o con focos, de 8 a 15 W. Un grabador NVR o DVR gasta de 8 a 15 W sin discos, y cada disco duro de videovigilancia de 4 a 7 W. Si las cámaras van por PoE, su consumo sale del grabador o del switch, pero se cuenta igual. Las cámaras de batería no gastan de la red, solo al cargarlas.</p>
<h2>Ejemplo</h2>
<p>4 cámaras de 5 W, un grabador de 12 W y un disco de 5 W: 4 × 5 + 12 + 5 = 37 W. Al año: 37 × 8.760 ÷ 1.000 = <strong>324,1 kWh</strong>, unos 48,62 € a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>Cada cámara de 5 W cuesta unos 6,60 € de luz al año. Más de la mitad del gasto suele ser el grabador y sus discos, así que con pocas cámaras puede salir más barato grabar en una tarjeta de memoria dentro de cada cámara o en la nube. Si quieres saber el consumo real, mide el enchufe del grabador con un medidor de consumo durante un día.</p>
""",
        "faq": [
            ("¿Cuánto consume una cámara de vigilancia?", "Una cámara IP de casa gasta de 3 a 6 W, de 26 a 53 kWh al año: de 4 a 8 € a 0,15 €/kWh."),
            ("¿Cuánta luz gasta un grabador NVR?", "Con un disco duro, de 15 a 20 W, unos 130 a 175 kWh al año: de 20 a 26 € a 0,15 €/kWh."),
            ("¿Gastan más las cámaras de noche?", "Sí, los infrarrojos de visión nocturna suben el consumo de 1 a 3 W mientras están encendidos."),
        ],
        "relacionadas": ["consumo-router-wifi-anual", "consumo-aparatos-en-espera", "consumo-ordenador", "consumo-proyector-anual"],
    },
    {
        "slug": "consumo-acuario-anual",
        "titulo": "Calculadora de consumo de un acuario",
        "titulo_seo": "Cuánta luz gasta un acuario al año: calentador, filtro y luz",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Estima los kWh y los euros que gasta al año un acuario o pecera tropical según los litros, la temperatura del agua y de la casa, el filtro y la luz.",
        "palabras": ["cuanto consume un acuario", "consumo pecera al año", "cuanta luz gasta un acuario", "consumo calentador acuario", "gasto electrico acuario tropical", "cuantos vatios calentador acuario"],
        "intro": "Pon los litros del acuario, la temperatura a la que mantienes el agua y la media de la casa, los vatios del filtro y de la luz y las horas de luz al día. Si es de agua fría, pon la misma temperatura en el agua y en la casa.",
        "campos": [
            {"id": "l", "etiqueta": "Litros del acuario", "valor": 100, "paso": "any", "min": 0, "unidad": "l"},
            {"id": "ta", "etiqueta": "Temperatura del agua", "valor": 25, "paso": "any", "unidad": "°C"},
            {"id": "tc", "etiqueta": "Temperatura media de la casa a lo largo del año", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "tapa", "etiqueta": "Tapa", "tipo": "opciones", "valor": "1", "opciones": [("1", "Con tapa"), ("1.4", "Sin tapa (pierde más calor al evaporarse el agua)")]},
            {"id": "wc", "etiqueta": "Potencia del calentador", "valor": 100, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "wf", "etiqueta": "Consumo del filtro y la bomba de aire", "valor": 5, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "wl", "etiqueta": "Consumo de la luz", "valor": 15, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "hl", "etiqueta": "Horas de luz al día", "valor": 8, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.l > 0)) return "Pon los litros del acuario.";
if (!(v.hl >= 0) || v.hl > 24) return "Pon las horas de luz, entre 0 y 24.";
var dt = Math.max(0, v.ta - v.tc), wcal = 0.28 * Math.pow(v.l, 2 / 3) * dt * Number(v.tapa);
var kc = wcal * 8.76, kf = (v.wf || 0) * 8.76, kl = (v.wl || 0) * v.hl * 0.365, k = kc + kf + kl;
if (!(k > 0)) return "Pon el consumo del filtro o de la luz, o una temperatura del agua mayor que la de la casa.";
var r = [["Consumo al año (kWh)", k, "num"], ["Calentador (kWh al año)", kc, "num"], ["Filtro y bomba (kWh al año)", kf, "num"], ["Luz (kWh al año)", kl, "num"],
         ["Potencia media del calentador (W)", wcal, "num"]];
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste al mes", k * v.p / 12, "eur"]); }
if (v.wc > 0 && wcal > v.wc * 0.8) r.push(["Aviso", "El calentador va muy justo: necesita uno más potente o tapar el acuario", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El filtro y la bomba de aire funcionan todo el día y la luz las horas que tengas puestas. El calentador no está siempre encendido: se enciende para reponer el calor que el agua pierde por el cristal y por la superficie, y eso depende de la diferencia entre la temperatura del agua y la de la casa y del tamaño del acuario.</p>
<code class="formula">potencia media del calentador (W) ≈ 0,28 × litros<sup>2/3</sup> × (temperatura del agua − temperatura de la casa) × tapa<br>kWh al año = (calentador + filtro) × 8.760 ÷ 1.000 + luz × horas de luz × 365 ÷ 1.000</code>
<p>El coeficiente 0,28 es una estimación de las pérdidas por el cristal de un acuario con tapa; sin tapa, la evaporación hace perder alrededor de un 40 % más. La potencia del calentador que marca la caja (lo normal es 1 W por litro) es la máxima, no lo que gasta de media.</p>
<h2>Ejemplo</h2>
<p>Un acuario de 100 litros con tapa, agua a 25 °C en una casa a 20 °C: el calentador gasta de media 0,28 × 21,5 × 5 ≈ 30 W, unos 264 kWh al año. El filtro de 5 W suma 43,8 kWh y la luz de 15 W durante 8 horas, otros 43,8 kWh. En total, <strong>unos 352 kWh al año</strong>, unos 52,80 € a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>En un acuario tropical el calentador suele ser la mitad o más del gasto, sobre todo en invierno. Ponerle tapa, no tenerlo junto a una ventana o una corriente y bajar un grado la temperatura (si los peces lo permiten) ahorra bastante. Es una estimación: para saber el consumo real, mide el enchufe con un medidor de consumo durante unos días.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta un acuario de 100 litros?", "Un acuario tropical de 100 litros con tapa gasta de 250 a 400 kWh al año según la temperatura de la casa: de 40 a 60 € a 0,15 €/kWh."),
            ("¿Cuánto consume el calentador de un acuario?", "Mucho menos que su potencia: un calentador de 100 W en un acuario de 100 litros está encendido una parte del tiempo y gasta de media de 20 a 40 W."),
            ("¿Qué potencia de calentador necesita mi acuario?", "Lo habitual es 1 W por litro; en casas frías o acuarios sin tapa, hasta 1,5 W por litro."),
        ],
        "relacionadas": ["consumo-aparatos-en-espera", "consumo-router-wifi-anual", "consumo-camaras-vigilancia-anual", "consumo-ordenador"],
    },
    {
        "slug": "consumo-impresora-laser-tinta",
        "titulo": "Calculadora de consumo de una impresora",
        "titulo_seo": "Cuánta luz gasta una impresora láser o de tinta según las páginas",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros de luz que gasta al año una impresora láser o de tinta según las páginas al mes, los trabajos y las horas en reposo.",
        "palabras": ["cuanto consume una impresora", "consumo impresora laser", "consumo impresora de tinta", "cuanta luz gasta una impresora", "impresora encendida todo el dia consumo", "consumo impresora en reposo"],
        "intro": "Elige el tipo de impresora, cuántas páginas imprimes al mes y cuántas veces mandas a imprimir (cada vez que la impresora se despierta). Pon también lo que gasta en reposo y cuántas horas al día está enchufada.",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de impresora", "tipo": "opciones", "valor": "lh",
             "opciones": [("lh", "Láser de casa (unos 450 W imprimiendo, 20 páginas por minuto)"), ("lo", "Láser de oficina (unos 650 W, 35 páginas por minuto)"), ("ti", "De tinta o multifunción de casa (unos 15 W, 8 páginas por minuto)")]},
            {"id": "pg", "etiqueta": "Páginas al mes", "valor": 200, "paso": 1, "min": 0},
            {"id": "tr", "etiqueta": "Trabajos de impresión al mes", "valor": 20, "paso": 1, "min": 0},
            {"id": "wr", "etiqueta": "Consumo en reposo", "valor": 1.5, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "hr", "etiqueta": "Horas al día enchufada en reposo", "valor": 24, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var d = {lh: [450, 20, 2.5], lo: [650, 35, 3.5], ti: [15, 8, 0.2]}[v.t];
if (!d) return "Elige el tipo de impresora.";
if (!(v.pg >= 0) || !(v.tr >= 0)) return "Pon las páginas y los trabajos al mes.";
if (!(v.hr >= 0) || v.hr > 24) return "Pon las horas en reposo, entre 0 y 24.";
var whImp = v.pg / d[1] / 60 * d[0], whCal = v.tr * d[2];
var ki = (whImp + whCal) * 12 / 1000, kr = (v.wr || 0) * v.hr * 365 / 1000, k = ki + kr;
if (!(k > 0)) return "Pon las páginas al mes o el consumo en reposo.";
var r = [["Consumo al año (kWh)", k, "num"], ["Imprimiendo y calentando (kWh al año)", ki, "num"], ["En reposo (kWh al año)", kr, "num"],
         ["Parte del gasto en reposo", kr / k * 100, "pct"]];
if (v.p > 0) { r.push(["Coste de la luz al año", k * v.p, "eur"]); if (v.pg > 0) r.push(["Luz por cada 1.000 páginas impresas", ki * v.p * 1000 / (v.pg * 12), "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El gasto tiene tres partes: lo que gasta imprimiendo, lo que gasta al despertarse y calentar el fusor cada vez que mandas un trabajo (solo importa en las láser) y lo que gasta en reposo el resto del tiempo.</p>
<code class="formula">Wh al mes imprimiendo = páginas ÷ páginas por minuto ÷ 60 × vatios imprimiendo<br>Wh al mes calentando = trabajos × Wh por calentamiento<br>kWh al año = (imprimiendo + calentando) × 12 ÷ 1.000 + vatios en reposo × horas × 365 ÷ 1.000</code>
<p>Se usan valores medios: una láser de casa gasta unos 450 W imprimiendo a 20 páginas por minuto y unos 2,5 Wh en cada calentamiento; una de oficina, 650 W a 35 páginas por minuto y 3,5 Wh; una de tinta, unos 15 W a 8 páginas por minuto y casi nada al arrancar. En reposo, la mayoría gasta de 1 a 3 W; en el modo de espera profunda, menos de 1 W. Si tu impresora marca otros datos en la etiqueta o en el manual, el resultado cambia en proporción.</p>
<h2>Ejemplo</h2>
<p>Una láser de casa con 200 páginas y 20 trabajos al mes: 200 ÷ 20 ÷ 60 × 450 = 75 Wh imprimiendo y 20 × 2,5 = 50 Wh calentando, 1,5 kWh al año. Enchufada todo el día en reposo a 1,5 W suma 1,5 × 24 × 365 ÷ 1.000 = 13,1 kWh. En total, <strong>14,6 kWh al año</strong>, unos 2,20 € a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>En casa, una impresora gasta muy poca luz imprimiendo: casi todo el consumo es el tiempo que pasa enchufada en reposo. Lo que de verdad cuesta es el tóner o la tinta y el papel (mira la calculadora del coste por página). Apagarla cuando no la usas ahorra un poco, pero las de tinta limpian los cabezales al encenderse y gastan tinta, así que muchas veces compensa dejarlas en reposo.</p>
""",
        "faq": [
            ("¿Cuánto consume una impresora láser?", "Imprimiendo, de 300 a 700 W durante unos segundos; en casa, con 200 páginas al mes y en reposo el resto del día, unos 15 kWh al año, poco más de 2 €."),
            ("¿Gasta más una impresora láser o una de tinta?", "La láser gasta mucha más potencia al imprimir, pero en casa la diferencia al año es de 1 o 2 €. La de tinta gasta más en cartuchos por página."),
            ("¿Gasta mucho una impresora encendida todo el día?", "En reposo gasta de 1 a 3 W, de 9 a 26 kWh al año si está siempre enchufada: de 1,30 a 4 € a 0,15 €/kWh."),
        ],
        "relacionadas": ["coste-por-pagina-impresora", "consumo-aparatos-en-espera", "consumo-ordenador", "consumo-impresora-3d"],
    },
    {
        "slug": "consumo-monitor-anual",
        "titulo": "Calculadora de consumo de un monitor",
        "titulo_seo": "Cuánta luz gasta un monitor de ordenador al año según las pulgadas",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta al año un monitor de ordenador según las pulgadas, la resolución, el brillo y las horas de uso al día.",
        "palabras": ["cuanto consume un monitor", "consumo monitor 27 pulgadas", "cuanta luz gasta un monitor", "vatios monitor ordenador", "consumo monitor al año", "consumo monitor 24 pulgadas"],
        "intro": "Elige el tamaño del monitor o pon los vatios de la etiqueta energética, el brillo al que lo usas y las horas al día que está encendido. El resto del tiempo cuenta como apagado en espera.",
        "campos": [
            {"id": "t", "etiqueta": "Monitor", "tipo": "opciones", "valor": "24",
             "opciones": [("16", "22 a 24 pulgadas Full HD (unos 16 W)"), ("24", "27 pulgadas QHD (unos 24 W)"), ("35", "27 a 28 pulgadas 4K (unos 35 W)"), ("40", "32 pulgadas 4K o ultrapanorámico de 34 pulgadas (unos 40 W)"), ("55", "Gaming de alta frecuencia o 49 pulgadas (unos 55 W)"), ("propio", "Mis propios vatios")]},
            {"id": "w", "etiqueta": "Vatios del monitor", "valor": 24, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"t": {"16": None, "24": None, "35": None, "40": None, "55": None, "propio": "Vatios del monitor (etiqueta energética)"}}},
            {"id": "b", "etiqueta": "Brillo al que lo usas", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "h", "etiqueta": "Horas al día encendido", "valor": 8, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "d", "etiqueta": "Días de uso a la semana", "valor": 5, "paso": 1, "min": 0, "max": 7},
            {"id": "we", "etiqueta": "Consumo en espera", "valor": 0.3, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w0 = v.t === "propio" ? v.w : Number(v.t);
if (!(w0 > 0)) return "Pon los vatios del monitor.";
if (!(v.b >= 0) || v.b > 100) return "Pon el brillo, entre 0 y 100 %.";
if (!(v.h >= 0) || v.h > 24) return "Pon las horas al día, entre 0 y 24.";
var dias = Math.min(7, Math.max(0, v.d || 0)) * 365 / 7;
var w = w0 * (0.4 + 0.6 * v.b / 100);
var hOn = v.h * dias, hEsp = 8760 - hOn;
var kOn = w * hOn / 1000, kEsp = (v.we || 0) * hEsp / 1000, k = kOn + kEsp;
if (!(k > 0)) return "Pon las horas de uso o el consumo en espera.";
var r = [["Consumo al año (kWh)", k, "num"], ["Encendido (kWh al año)", kOn, "num"], ["En espera (kWh al año)", kEsp, "num"],
         ["Potencia media con ese brillo (W)", w, "num"], ["Horas encendido al año", hOn, "int"]];
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste al mes", k * v.p / 12, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un monitor gasta sobre todo en la retroiluminación, así que su consumo depende del tamaño, la resolución y el brillo. La etiqueta energética da el consumo con la imagen de prueba y el brillo de fábrica; con el brillo al mínimo baja a algo menos de la mitad y al máximo sube bastante.</p>
<code class="formula">potencia con tu brillo = vatios × (0,4 + 0,6 × brillo ÷ 100)<br>kWh al año = potencia × horas al día × días al año ÷ 1.000 + espera × horas apagado ÷ 1.000</code>
<p>Los vatios de cada tamaño son valores medios de monitores LED actuales: unos 16 W uno de 24 pulgadas Full HD, 24 W uno de 27 pulgadas QHD, 35 W uno de 27 a 28 pulgadas 4K, 40 W uno de 32 pulgadas 4K o de 34 ultrapanorámico y 55 W uno de gaming grande. Los días por semana se pasan a días al año (5 días son unos 261 al año).</p>
<h2>Ejemplo</h2>
<p>Un monitor de 27 pulgadas QHD al 50 % de brillo gasta 24 × (0,4 + 0,3) = 16,8 W. Encendido 8 horas, 5 días a la semana (2.086 horas al año), son 35 kWh; en espera a 0,3 W el resto de horas, 2 kWh más. En total, <strong>unos 37 kWh al año</strong>, unos 5,55 € a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>Un monitor gasta poco comparado con el ordenador, sobre todo si es de gaming. Bajar el brillo, que en interiores suele bastar con un 30 a 50 %, y que se apague solo cuando no lo usas es lo que más ahorra. Para saber el consumo exacto, mira la etiqueta energética del monitor o mídelo con un medidor de enchufe.</p>
""",
        "faq": [
            ("¿Cuánto consume un monitor de 27 pulgadas?", "Un 27 pulgadas QHD gasta de 18 a 30 W según el brillo; usado 8 horas al día entre semana, unos 35 a 45 kWh al año, de 5 a 7 €."),
            ("¿Gasta mucho un monitor 4K?", "Algo más que uno Full HD del mismo tamaño: de 30 a 45 W. La diferencia al año suele ser de 3 a 6 €."),
            ("¿Cuánto gasta un monitor apagado?", "En espera, menos de 0,5 W: unos 3 a 4 kWh al año si está siempre enchufado, menos de 1 €."),
        ],
        "relacionadas": ["consumo-ordenador", "consumo-televisor-pulgadas", "consumo-aparatos-en-espera", "consumo-consola-anual"],
    },
    {
        "slug": "consumo-cargador-movil-anual",
        "titulo": "Calculadora de consumo al cargar el móvil",
        "titulo_seo": "Cuánta luz gasta cargar el móvil, la tableta o el reloj al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta al año cargar el móvil, la tableta, el reloj o el portátil según la batería que gastas cada día.",
        "palabras": ["cuanto gasta cargar el movil", "consumo cargar movil al año", "cuanta luz gasta un cargador", "cargador enchufado sin movil consumo", "coste cargar movil", "cuanto cuesta cargar una tablet"],
        "intro": "Elige el aparato, cuánta batería gastas al día y cuántos aparatos iguales cargas. Si dejas el cargador enchufado sin nada, pon las horas que pasa así.",
        "campos": [
            {"id": "t", "etiqueta": "Aparato", "tipo": "opciones", "valor": "18",
             "opciones": [("18", "Móvil (batería de unos 18 Wh, 4.700 mAh)"), ("30", "Tableta (unos 30 Wh)"), ("1.2", "Reloj inteligente (unos 1,2 Wh)"), ("2", "Auriculares inalámbricos con su caja (unos 2 Wh)"), ("55", "Portátil (unos 55 Wh)"), ("propio", "Otra batería")]},
            {"id": "wh", "etiqueta": "Capacidad de la batería", "valor": 18, "paso": "any", "min": 0, "unidad": "Wh",
             "segun": {"t": {"18": None, "30": None, "1.2": None, "2": None, "55": None, "propio": "Capacidad de la batería (Wh)"}},
             "ayuda": "Si viene en mAh: Wh = mAh × 3,85 ÷ 1.000."},
            {"id": "pc", "etiqueta": "Batería que gastas al día", "valor": 80, "paso": "any", "min": 0, "unidad": "%",
             "ayuda": "Si lo cargas entero cada día, 100 %; si una vez cada dos días, 50 %."},
            {"id": "n", "etiqueta": "Aparatos iguales", "valor": 1, "paso": 1, "min": 1},
            {"id": "hv", "etiqueta": "Horas al día con el cargador enchufado sin cargar", "valor": 12, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var wh = v.t === "propio" ? v.wh : Number(v.t);
if (!(wh > 0)) return "Pon la capacidad de la batería.";
if (!(v.pc >= 0)) return "Pon la batería que gastas al día.";
if (!(v.hv >= 0) || v.hv > 24) return "Pon las horas sin cargar, entre 0 y 24.";
var n = v.n >= 1 ? Math.round(v.n) : 1;
var kc = wh * v.pc / 100 / 0.8 * 365 / 1000 * n, kv = 0.1 * v.hv * 365 / 1000 * n, k = kc + kv;
if (!(k > 0)) return "Pon la batería que gastas al día.";
var r = [["Consumo al año (kWh)", k, "num"], ["Cargando (kWh al año)", kc, "num"], ["Cargador enchufado sin nada (kWh al año)", kv, "num"],
         ["Energía de la red por carga diaria (Wh)", wh * v.pc / 100 / 0.8, "num"]];
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste por cada carga completa", wh / 0.8 / 1000 * v.p, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La energía que se gasta es la que entra en la batería más lo que se pierde en el cargador y en el propio aparato, que se calienta un poco: con un cargador moderno se aprovecha alrededor del 80 %. A eso se suma lo poco que gasta el cargador enchufado sin nada, que en los cargadores actuales es de 0,1 W o menos.</p>
<code class="formula">Wh de la red al día = capacidad (Wh) × % gastado ÷ 100 ÷ 0,8<br>kWh al año = Wh al día × 365 ÷ 1.000 + 0,1 W × horas sin cargar × 365 ÷ 1.000</code>
<p>Si la batería viene en mAh, se pasa a Wh multiplicando por el voltaje de la batería (unos 3,85 V en los móviles) y dividiendo entre 1.000: 4.700 mAh son unos 18 Wh.</p>
<h2>Ejemplo</h2>
<p>Un móvil de 18 Wh del que gastas el 80 % cada día necesita 18 × 0,8 ÷ 0,8 = 18 Wh de la red al día, 6,6 kWh al año. El cargador enchufado sin nada 12 horas al día suma 0,4 kWh. En total, <strong>unos 7 kWh al año</strong>, poco más de 1 € a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>Cargar el móvil es de lo más barato de la casa: una carga completa cuesta menos de medio céntimo. Lo que más alarga la vida de la batería no es ahorrar luz, sino no tenerla siempre al 100 % ni dejarla llegar a 0 y no cargarla al sol o con calor. La carga inalámbrica pierde algo más de energía, del 20 al 40 % más que con cable.</p>
""",
        "faq": [
            ("¿Cuánto cuesta cargar el móvil un año?", "Cargándolo entero cada día, entre 1 y 1,50 € al año a 0,15 €/kWh: unos 7 a 9 kWh."),
            ("¿Gasta luz el cargador enchufado sin el móvil?", "Muy poca: los cargadores actuales gastan 0,1 W o menos sin nada conectado, menos de 1 kWh al año."),
            ("¿Cuánto cuesta cargar una tableta o un portátil?", "Una carga completa de una tableta de 30 Wh cuesta medio céntimo y la de un portátil de 55 Wh, un céntimo."),
        ],
        "relacionadas": ["ciclos-carga-bateria-vida", "consumo-aparatos-en-espera", "consumo-ordenador", "consumo-router-wifi-anual"],
    },
    {
        "slug": "consumo-altavoz-inteligente-anual",
        "titulo": "Calculadora de consumo de un altavoz inteligente",
        "titulo_seo": "Cuánta luz gasta un altavoz inteligente o asistente de voz al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gastan al año los altavoces inteligentes y asistentes de voz siempre enchufados, en espera y con música.",
        "palabras": ["cuanto consume un altavoz inteligente", "consumo alexa al año", "cuanta luz gasta un echo dot", "consumo google nest al año", "asistente de voz consumo", "altavoz inteligente siempre enchufado"],
        "intro": "Elige el tipo de altavoz, cuántos tienes iguales y cuántas horas al día suenan con música o radio. El resto del tiempo están escuchando en espera.",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de altavoz", "tipo": "opciones", "valor": "p",
             "opciones": [("p", "Pequeño (tipo Echo Dot o Nest Mini): 1,5 W en espera, 3 W con música"), ("m", "Mediano (tipo Echo o Nest Audio): 2,5 W en espera, 6 W con música"), ("s", "Con pantalla (tipo Echo Show o Nest Hub): 4 W en espera, 8 W con música"), ("g", "Grande o barra de sonido inteligente: 4 W en espera, 15 W con música"), ("propio", "Mis propios vatios")]},
            {"id": "we", "etiqueta": "Vatios en espera", "valor": 2, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"t": {"p": None, "m": None, "s": None, "g": None, "propio": "Vatios en espera"}}},
            {"id": "wm", "etiqueta": "Vatios con música", "valor": 5, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"t": {"p": None, "m": None, "s": None, "g": None, "propio": "Vatios con música"}}},
            {"id": "n", "etiqueta": "Altavoces iguales", "valor": 1, "paso": 1, "min": 1},
            {"id": "hm", "etiqueta": "Horas al día con música o radio", "valor": 2, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var d = {p: [1.5, 3], m: [2.5, 6], s: [4, 8], g: [4, 15]}[v.t];
if (v.t === "propio") d = [v.we, v.wm];
if (!d || !(d[0] >= 0) || !(d[1] >= 0) || !(d[0] + d[1] > 0)) return "Pon los vatios del altavoz.";
if (!(v.hm >= 0) || v.hm > 24) return "Pon las horas con música, entre 0 y 24.";
var n = v.n >= 1 ? Math.round(v.n) : 1;
var ke = d[0] * (24 - v.hm) * 365 / 1000 * n, km = d[1] * v.hm * 365 / 1000 * n, k = ke + km;
var r = [["Consumo al año (kWh)", k, "num"], ["En espera (kWh al año)", ke, "num"], ["Con música (kWh al año)", km, "num"],
         ["Parte del gasto en espera", k > 0 ? ke / k * 100 : 0, "pct"]];
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste al mes", k * v.p / 12, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un altavoz inteligente está siempre encendido escuchando la palabra de activación, así que gasta todo el día aunque no lo uses. Cuando suena música gasta más, según el volumen y el tamaño del altavoz.</p>
<code class="formula">kWh al año = [vatios en espera × (24 − horas con música) + vatios con música × horas con música] × 365 ÷ 1.000 × altavoces</code>
<p>Los vatios son valores medios medidos en altavoces de las marcas más vendidas: los pequeños gastan de 1 a 2 W en espera y unos 3 W con música a volumen normal; los medianos, de 2 a 3 W en espera; los que tienen pantalla, de 3 a 5 W, porque la pantalla se queda encendida con el reloj o las fotos. A todo volumen el consumo con música puede doblarse.</p>
<h2>Ejemplo</h2>
<p>Un altavoz pequeño con 2 horas de música al día: 1,5 × 22 × 365 ÷ 1.000 = 12 kWh en espera y 3 × 2 × 365 ÷ 1.000 = 2,2 kWh con música. En total, <strong>unos 14 kWh al año</strong>, poco más de 2 € a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>Casi todo el gasto es la espera: aunque es poco por aparato, varios altavoces y pantallas en casa suman de 10 a 20 € al año. En los que tienen pantalla, programar que se apague por la noche o usar el modo sin luz ahorra casi la mitad. Para saber el consumo real, mídelo con un medidor de enchufe.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta un Echo Dot o un Nest Mini?", "De 1 a 2 W en espera: unos 13 a 16 kWh al año con un poco de música, unos 2 € a 0,15 €/kWh."),
            ("¿Gasta mucho un altavoz con pantalla?", "Más que uno sin pantalla: de 3 a 5 W todo el día, unos 30 a 45 kWh al año, de 5 a 7 €."),
            ("¿Merece la pena desenchufar el altavoz inteligente?", "Ahorra poco, de 2 a 6 € al año por aparato, y deja de responder; mejor programar el apagado de la pantalla por la noche."),
        ],
        "relacionadas": ["consumo-aparatos-en-espera", "consumo-router-wifi-anual", "consumo-camaras-vigilancia-anual", "consumo-standby"],
    },
    {
        "slug": "consumo-luces-navidad",
        "titulo": "Calculadora de consumo de las luces de Navidad",
        "titulo_seo": "Cuánta luz gastan las luces de Navidad LED o de bombillas en las fiestas",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gastan las guirnaldas y luces de Navidad LED o de bombillas en toda la temporada según las horas al día.",
        "palabras": ["cuanto gastan las luces de navidad", "consumo luces navidad led", "cuanta luz gasta el arbol de navidad", "coste luces de navidad", "luces navidad incandescentes consumo", "gasto electrico adornos navidad"],
        "intro": "Elige el tipo de luces, cuántas tiras o metros tienes, las horas al día que están encendidas y cuántos días. Del 1 de diciembre al 6 de enero son 37 días.",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de luces", "tipo": "opciones", "valor": "6",
             "opciones": [("6", "Guirnalda LED de 100 luces (unos 6 W)"), ("40", "Guirnalda de 100 bombillitas incandescentes (unos 40 W)"), ("5", "Manguera o tira LED, por metro (unos 5 W/m)"), ("20", "Figura o cortina LED grande (unos 20 W)"), ("propio", "Mis propios vatios por unidad")]},
            {"id": "w", "etiqueta": "Vatios por unidad", "valor": 10, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"t": {"6": None, "40": None, "5": None, "20": None, "propio": "Vatios por unidad (mira la etiqueta o el transformador)"}}},
            {"id": "n", "etiqueta": "Unidades (guirnaldas, metros o figuras)", "valor": 3, "paso": "any", "min": 0},
            {"id": "h", "etiqueta": "Horas al día encendidas", "valor": 6, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "d", "etiqueta": "Días de la temporada", "valor": 37, "paso": 1, "min": 0},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = v.t === "propio" ? v.w : Number(v.t);
if (!(w > 0)) return "Pon los vatios de las luces.";
if (!(v.n > 0)) return "Pon cuántas unidades tienes.";
if (!(v.h > 0) || v.h > 24) return "Pon las horas al día, entre 0 y 24.";
if (!(v.d > 0)) return "Pon los días de la temporada.";
var wt = w * v.n, k = wt * v.h * v.d / 1000;
var r = [["Consumo de la temporada (kWh)", k, "num"], ["Potencia total (W)", wt, "num"], ["Consumo al día (kWh)", wt * v.h / 1000, "num"]];
if (v.p > 0) {
  r.push(["Coste de la temporada", k * v.p, "eur"]);
  r.push(["Coste al día", wt * v.h / 1000 * v.p, "eur"]);
  if (v.t === "6") r.push(["Lo que costarían con bombillas incandescentes", 40 * v.n * v.h * v.d / 1000 * v.p, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El consumo es la potencia de todas las luces por las horas que están encendidas:</p>
<code class="formula">kWh de la temporada = vatios por unidad × unidades × horas al día × días ÷ 1.000<br>coste = kWh × precio de la luz</code>
<p>Los vatios son valores medios: una guirnalda LED de 100 luces gasta de 4 a 8 W y una de 100 bombillitas incandescentes de las antiguas, unos 40 W; una manguera LED, de 3 a 6 W por metro, y una figura o una cortina LED grande, de 10 a 30 W. Si las luces tienen transformador, la potencia suele venir en su etiqueta.</p>
<h2>Ejemplo</h2>
<p>Tres guirnaldas LED de 100 luces (18 W) encendidas 6 horas al día durante 37 días: 18 × 6 × 37 ÷ 1.000 = <strong>4 kWh</strong>, unos 0,60 € a 0,15 €/kWh. Con guirnaldas incandescentes serían 26,6 kWh, unos 4 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Las luces LED gastan muy poco: el árbol de Navidad de casa cuesta céntimos al día. Lo que de verdad dispara el gasto son las decoraciones grandes de fachada o las luces antiguas de bombillas, que además se calientan más. Un enchufe con temporizador evita que se queden encendidas toda la noche. Usa siempre luces de exterior (IP44 o más) fuera de casa.</p>
""",
        "faq": [
            ("¿Cuánto gastan las luces de Navidad LED?", "Muy poco: una guirnalda de 100 luces LED encendida 6 horas al día gasta unos 1,3 kWh en toda la temporada, unos 20 céntimos."),
            ("¿Gastan mucho las luces de Navidad antiguas?", "Unas 6 o 7 veces más que las LED: una guirnalda de 100 bombillitas gasta unos 40 W."),
            ("¿Es peligroso dejar las luces de Navidad encendidas toda la noche?", "Las LED apenas se calientan, pero es mejor apagarlas o usar un temporizador, sobre todo si son antiguas o están cerca de cortinas o papel."),
        ],
        "relacionadas": ["ahorro-bombillas-led", "consumo-electrodomesticos", "precio-hora-luz", "consumo-aparatos-en-espera"],
    },
    {
        "slug": "consumo-secador-pelo-anual",
        "titulo": "Calculadora de consumo del secador de pelo y la plancha del pelo",
        "titulo_seo": "Cuánta luz gasta un secador de pelo o una plancha del pelo al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta al año el secador de pelo, la plancha o el rizador según los vatios, la potencia que usas y los minutos al día.",
        "palabras": ["cuanto gasta un secador de pelo", "consumo secador de pelo al año", "cuanta luz gasta un secador", "consumo plancha del pelo", "secador 2000 w consumo", "cuanto cuesta secarse el pelo"],
        "intro": "Elige el aparato o pon los vatios de su etiqueta, a qué potencia lo usas y cuántos minutos al día. Si en casa lo usan varias personas, suma los minutos de todas.",
        "campos": [
            {"id": "t", "etiqueta": "Aparato", "tipo": "opciones", "valor": "2000",
             "opciones": [("1200", "Secador de viaje o pequeño (unos 1.200 W)"), ("2000", "Secador normal (unos 2.000 W)"), ("2400", "Secador profesional (unos 2.400 W)"),
                          ("50", "Plancha del pelo (unos 50 W)"), ("40", "Rizador o tenacillas (unos 40 W)"), ("1000", "Cepillo secador o moldeador de aire (unos 1.000 W)"), ("propio", "Mis propios vatios")]},
            {"id": "w", "etiqueta": "Vatios del aparato", "valor": 2000, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"t": {"1200": None, "2000": None, "2400": None, "50": None, "40": None, "1000": None, "propio": "Vatios del aparato (etiqueta)"}}},
            {"id": "n", "etiqueta": "Potencia a la que lo usas", "tipo": "opciones", "valor": "0.75",
             "opciones": [("1", "Máxima: calor y aire al máximo"), ("0.75", "Normal: mezcla de máxima y media"), ("0.5", "Baja o media")]},
            {"id": "m", "etiqueta": "Minutos al día", "valor": 10, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "d", "etiqueta": "Días de uso a la semana", "valor": 7, "paso": 1, "min": 0, "max": 7},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w0 = v.t === "propio" ? v.w : Number(v.t);
if (!(w0 > 0)) return "Pon los vatios del aparato.";
if (!(v.m > 0)) return "Pon los minutos al día que lo usas.";
var placa = v.t === "50" || v.t === "40";
var f = placa ? 1 : Number(v.n);
var dias = Math.min(7, Math.max(0, v.d || 0)) * 365 / 7;
if (!(dias > 0)) return "Pon cuántos días a la semana lo usas.";
var kUso = w0 * f * v.m / 60 / 1000, k = kUso * dias;
var r = [["Consumo al año (kWh)", k, "num"], ["Consumo cada vez que lo usas (kWh)", kUso, "num"],
         ["Potencia media que gasta (W)", w0 * f, "int"], ["Horas de uso al año", v.m * dias / 60, "num"]];
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste al mes", k * v.p / 12, "eur"]); r.push(["Coste cada vez", kUso * v.p, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un secador gasta casi toda la energía en la resistencia que calienta el aire, así que su consumo depende de los vatios y de la posición en la que lo pones. A la máxima gasta los vatios de la etiqueta; en una posición media, más o menos la mitad. Las planchas y los rizadores tienen una resistencia pequeña: gastan unas decenas de vatios mientras están enchufados.</p>
<code class="formula">kWh cada vez = vatios × factor de potencia × minutos ÷ 60 ÷ 1.000<br>kWh al año = kWh cada vez × días de uso al año</code>
<p>El factor es 1 a la máxima potencia, 0,75 si alternas máxima y media y 0,5 a potencia baja o media. En la plancha y el rizador se usa siempre 1, porque mantienen la temperatura. Los vatios de cada opción son valores habituales de los aparatos que se venden ahora.</p>
<h2>Ejemplo</h2>
<p>Un secador de 2.000 W usado 10 minutos al día con potencia normal: 2.000 × 0,75 × 10 ÷ 60 ÷ 1.000 = 0,25 kWh cada vez. Todos los días del año son <strong>unos 91 kWh</strong>, unos 13,70 € a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>El secador es de los aparatos que más potencia piden, pero como se usa pocos minutos su gasto al año es moderado: menos que una nevera. Secarte primero el pelo con la toalla, usar la posición media y no alargar el secado con el pelo ya seco es lo que más ahorra. Ojo: si enchufas el secador a la vez que el horno o la vitrocerámica, puede saltar el limitador de potencia.</p>
""",
        "faq": [
            ("¿Cuánto gasta un secador de pelo de 2.000 W?", "Unos 0,33 kWh por cada 10 minutos a la máxima potencia, unos 5 céntimos a 0,15 €/kWh. Usado a diario, de 60 a 120 kWh al año."),
            ("¿Gasta mucho la plancha del pelo?", "No: unos 50 W, así que 15 minutos al día son unos 4,5 kWh al año, menos de 1 €."),
            ("¿Qué gasta más, secador o plancha del pelo?", "El secador, con mucha diferencia: unas 40 veces más potencia que una plancha."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "potencia-contratada-luz", "consumo-aparatos-en-espera", "precio-hora-luz"],
    },
    {
        "slug": "consumo-robot-aspirador-anual",
        "titulo": "Calculadora de consumo de un robot aspirador o friegasuelos",
        "titulo_seo": "Cuánta luz gasta un robot aspirador o friegasuelos al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta al año un robot aspirador o friegasuelos con sus cargas, la base en espera, el vaciado y el secado de las mopas.",
        "palabras": ["cuanto gasta un robot aspirador", "consumo robot aspirador al año", "cuanta luz gasta una roomba", "consumo base robot aspirador", "robot friegasuelos consumo", "consumo secado mopas robot"],
        "intro": "Pon los vatios-hora de la batería (o los voltios y los amperios-hora que trae la ficha técnica), cuántas pasadas hace a la semana y cuánta batería gasta en cada una. Si tu base seca las mopas con aire caliente, pon también los vatios y las horas de secado.",
        "campos": [
            {"id": "b", "etiqueta": "Batería del robot", "valor": 75, "paso": "any", "min": 0, "unidad": "Wh"},
            {"id": "u", "etiqueta": "Batería que gasta en cada pasada", "valor": 70, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "n", "etiqueta": "Pasadas a la semana", "valor": 5, "paso": "any", "min": 0},
            {"id": "e", "etiqueta": "Consumo de la base en espera", "valor": 2.5, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "sw", "etiqueta": "Potencia del secado de mopas (0 si no tiene)", "valor": 0, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "sh", "etiqueta": "Horas de secado por pasada", "valor": 2, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.b > 0)) return "Pon los vatios-hora de la batería.";
if (!(v.u > 0) || v.u > 100) return "Pon la batería que gasta en cada pasada, entre 1 y 100 %.";
if (!(v.n >= 0)) return "Pon las pasadas a la semana.";
var pas = v.n * 365 / 7;
var kCarga = v.b * v.u / 100 / 0.85 / 1000 * pas;
var hSec = (v.sw > 0 ? v.sh || 0 : 0) * pas;
var kSec = (v.sw || 0) * hSec / 1000;
var kEsp = (v.e || 0) * Math.max(0, 8760 - hSec) / 1000;
var k = kCarga + kSec + kEsp;
if (!(k > 0)) return "Pon las pasadas o el consumo de la base.";
var r = [["Consumo al año (kWh)", k, "num"], ["Cargas de la batería (kWh al año)", kCarga, "num"],
         ["Base en espera (kWh al año)", kEsp, "num"], ["Secado de mopas (kWh al año)", kSec, "num"],
         ["Pasadas al año", pas, "int"]];
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste al mes", k * v.p / 12, "eur"]); if (pas > 0) r.push(["Coste por pasada (sin la espera)", (kCarga + kSec) / pas * v.p, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El robot gasta electricidad en tres cosas: recargar la batería después de cada pasada, mantener la base enchufada todo el año y, en los friegasuelos con base completa, secar las mopas con aire caliente. Al cargar se pierde algo de energía en forma de calor; se toma un rendimiento del cargador del 85 %. El vaciado automático del depósito dura unos segundos y gasta muy poco, así que no se cuenta aparte.</p>
<code class="formula">carga por pasada (kWh) = Wh de la batería × % gastado ÷ 0,85 ÷ 1.000<br>espera (kWh) = vatios de la base × horas sin secar ÷ 1.000<br>secado (kWh) = vatios del secado × horas × pasadas ÷ 1.000</code>
<p>Si la ficha da la batería en voltios y miliamperios-hora, multiplica: 14,4 V × 5.200 mAh ÷ 1.000 = 75 Wh. Las pasadas a la semana se pasan a pasadas al año (5 a la semana son unas 261).</p>
<h2>Ejemplo</h2>
<p>Un robot con batería de 75 Wh que gasta el 70 % en cada pasada, 5 veces a la semana: 75 × 0,7 ÷ 0,85 = 62 Wh por carga, unos 16 kWh al año. La base en espera a 2,5 W suma 21,9 kWh. En total, <strong>unos 38 kWh al año</strong>, unos 5,70 € a 0,15 €/kWh. Si además seca las mopas a 40 W durante 2 horas cada vez, son otros 21 kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>Un robot aspirador gasta muy poco: casi siempre más en la base enchufada todo el año que en las propias limpiezas. Lo que más dispara el gasto en los friegasuelos es el secado de mopas con aire caliente y, en algunos modelos, el agua caliente para lavarlas. Para saber tu consumo exacto, mide la base con un medidor de enchufe durante una semana.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta un robot aspirador?", "Muy poca: unos 15 a 40 kWh al año con la base incluida, de 2 a 6 € a 0,15 €/kWh."),
            ("¿Gasta mucho la base del robot enchufada?", "De 1 a 3 W en espera, que son de 9 a 26 kWh al año: a menudo más que las cargas del robot."),
            ("¿Cuánto gasta el secado de mopas?", "Con un secado de 40 W durante 2 horas, unos 0,08 kWh por pasada: unos 20 kWh al año si friega 5 días a la semana."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "consumo-aparatos-en-espera", "consumo-standby", "precio-hora-luz"],
    },
    {
        "slug": "consumo-cafetera-anual",
        "titulo": "Calculadora de consumo de una cafetera",
        "titulo_seo": "Cuánta luz gasta una cafetera de cápsulas, de goteo o superautomática al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta al año tu cafetera de cápsulas, de goteo, superautomática o espresso según los cafés al día y el modo de espera.",
        "palabras": ["cuanto gasta una cafetera", "consumo cafetera capsulas", "cuanta luz gasta una nespresso", "consumo cafetera superautomatica", "consumo cafetera goteo placa", "cafetera en espera consumo"],
        "intro": "Elige el tipo de cafetera, cuántos cafés haces al día y cuántos minutos se queda encendida en caliente después. Si la dejas siempre enchufada, pon lo que gasta en espera (la etiqueta o el manual lo dicen; las nuevas gastan 0,5 W o menos).",
        "campos": [
            {"id": "t", "etiqueta": "Cafetera", "tipo": "opciones", "valor": "cap",
             "opciones": [("cap", "De cápsulas"), ("got", "De goteo con placa calentadora"), ("sup", "Superautomática de grano"), ("esp", "Espresso manual de brazo")]},
            {"id": "c", "etiqueta": "Cafés al día", "valor": 2, "paso": "any", "min": 0},
            {"id": "m", "etiqueta": "Minutos al día encendida en caliente sin usarla", "valor": 5, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "e", "etiqueta": "Consumo en espera", "valor": 0.5, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.c >= 0)) return "Pon los cafés al día.";
var d = {cap: [0.015, 0.02, 20], got: [0.025, 0.05, 50], sup: [0.02, 0.04, 30], esp: [0.02, 0.08, 60]}[v.t];
if (!d) return "Elige el tipo de cafetera.";
var enc = v.c > 0 ? 1 : 0;
var kDia = v.c * d[0] + enc * d[1] + (v.m || 0) * d[2] / 60 / 1000;
var hOn = (v.m || 0) / 60 + v.c * 2 / 60 + enc * 3 / 60;
var kEsp = (v.e || 0) * Math.max(0, 24 - hOn) / 1000;
var k = (kDia + kEsp) * 365;
if (!(k > 0)) return "Pon los cafés al día o el consumo en espera.";
var r = [["Consumo al año (kWh)", k, "num"], ["Haciendo café (kWh al año)", (v.c * d[0] + enc * d[1]) * 365, "num"],
         ["Manteniéndose caliente (kWh al año)", (v.m || 0) * d[2] / 60 / 1000 * 365, "num"], ["En espera (kWh al año)", kEsp * 365, "num"]];
if (v.c > 0) r.push(["Energía por café (kWh)", kDia / v.c, "num"]);
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste al mes", k * v.p / 12, "eur"]); if (v.c > 0) r.push(["Luz por café", (kDia + kEsp) / v.c * v.p, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una cafetera gasta en tres momentos: al calentarse cuando la enciendes, al preparar cada café y mientras se mantiene caliente esperando el siguiente. El resto del día, si queda enchufada, gasta lo que diga su modo de espera. Desde 2015, las cafeteras domésticas que se venden en la Unión Europea tienen que apagarse solas o pasar a espera al cabo de un rato sin usarlas (Reglamento (UE) 801/2013 de diseño ecológico).</p>
<code class="formula">kWh al día = cafés × kWh por café + calentamiento inicial + minutos en caliente × vatios en caliente ÷ 60.000 + espera</code>
<p>Se usan valores medios orientativos de cada tipo: cápsulas, 0,015 kWh por café, 0,02 kWh al calentarse y 20 W en caliente; goteo, 0,025 kWh por taza, 0,05 kWh de arranque y unos 50 W de la placa calentadora; superautomática, 0,02 kWh por café, 0,04 kWh de calentamiento y aclarado y 30 W en caliente; espresso de brazo, 0,02 kWh por café, 0,08 kWh hasta que calienta la caldera y 60 W en caliente.</p>
<h2>Ejemplo</h2>
<p>Una cafetera de cápsulas con 2 cafés al día y 5 minutos en caliente: 2 × 0,015 + 0,02 + 5 × 20 ÷ 60.000 = 0,052 kWh al día, y unos 0,012 kWh más en espera a 0,5 W. Al año, <strong>unos 23 kWh</strong>, unos 3,50 € a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>La luz es lo de menos en el coste del café: cada cápsula cuesta mucho más que la electricidad que gasta. Lo que sí sube la factura es dejar la placa de una cafetera de goteo o la caldera de una espresso encendidas durante horas: una hora diaria de placa son unos 18 kWh al año. Para saber el consumo exacto de la tuya, mídela con un medidor de enchufe.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta una cafetera de cápsulas?", "Muy poca: de 15 a 30 kWh al año con 2 o 3 cafés al día, de 2 a 5 €."),
            ("¿Cuánto gasta una cafetera superautomática?", "Algo más que una de cápsulas por los aclarados y el tiempo en caliente: de 25 a 60 kWh al año según el uso."),
            ("¿Gasta mucho la cafetera enchufada?", "Las modernas gastan 0,5 W o menos en espera, unos 4 kWh al año, menos de 1 €. Las antiguas sin apagado automático pueden gastar bastante más."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "consumo-aparatos-en-espera", "consumo-standby", "precio-hora-luz"],
    },
    {
        "slug": "consumo-deshumidificador-anual",
        "titulo": "Calculadora de consumo de un deshumidificador",
        "titulo_seo": "Cuánta luz gasta un deshumidificador al año y por litro de agua",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta tu deshumidificador al año según su potencia, las horas al día, los días de uso y los litros de agua que saca.",
        "palabras": ["cuanto gasta un deshumidificador", "consumo deshumidificador", "cuanta luz gasta un deshumidificador", "deshumidificador kwh", "coste deshumidificador al mes", "deshumidificador gasta mucho"],
        "intro": "Pon la potencia de tu deshumidificador (está en la etiqueta de la parte de atrás o en el manual), cuántas horas al día lo tienes funcionando y cuántos días al año lo usas. Si sabes cuántos litros saca al día, también te dice cuánto cuesta cada litro.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia del deshumidificador", "valor": 200, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Los de compresor suelen gastar de 150 a 300 W; los de desecante, de 300 a 650 W."},
            {"id": "h", "etiqueta": "Horas al día funcionando", "valor": 8, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "d", "etiqueta": "Días de uso al año", "valor": 120, "paso": 1, "min": 0, "max": 366, "unidad": "días"},
            {"id": "l", "etiqueta": "Litros de agua que saca al día (opcional)", "valor": 10, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.w > 0)) return "Pon la potencia del deshumidificador en vatios.";
if (!(v.h > 0) || v.h > 24) return "Pon las horas al día que funciona (de 0 a 24).";
if (!(v.d > 0)) return "Pon los días de uso al año.";
var kDia = v.w * v.h / 1000, k = kDia * v.d;
var r = [["Consumo al año (kWh)", k, "num"], ["Consumo cada día de uso (kWh)", kDia, "num"]];
if (v.p > 0) { r.push(["Coste al año", k * v.p, "eur"]); r.push(["Coste cada día de uso", kDia * v.p, "eur"]); r.push(["Coste por hora", v.w / 1000 * v.p, "eur"]); }
if (v.l > 0) { r.push(["Energía por litro de agua (kWh)", kDia / v.l, "num"]); r.push(["Litros al año", v.l * v.d, "num"]); if (v.p > 0) r.push(["Coste por litro de agua", kDia / v.l * v.p, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El consumo de un aparato es su potencia por el tiempo que funciona. Si pasas los vatios a kilovatios (divididos entre 1.000) y los multiplicas por las horas, salen los kWh, que es lo que te cobra la compañía de la luz.</p>
<code class="formula">kWh al año = vatios × horas al día × días al año ÷ 1.000</code>
<p>Si además pones los litros que saca al día, se calcula la energía que gasta para sacar cada litro de agua del aire: cuanto menos, más eficiente es el aparato y más húmeda está la habitación.</p>
<h2>Ejemplo</h2>
<p>Un deshumidificador de 200 W funcionando 8 horas al día durante 120 días gasta 200 × 8 × 120 ÷ 1.000 = <strong>192 kWh al año</strong>. A 0,15 €/kWh son unos 28,80 €, unos 0,24 € al día. Si saca 10 litros al día, cada litro gasta 0,16 kWh, unos 2,4 céntimos.</p>
<h2>Cómo interpretarlo</h2>
<p>Pon las horas que el compresor está de verdad en marcha: con el higrostato a un 50 o 55 % de humedad, el aparato se para cuando llega a ese nivel y el consumo baja mucho. Los de compresor gastan menos que los de desecante cuando hace calor, pero sacan poca agua por debajo de unos 15 °C; en un trastero o una casa fría, los de desecante sacan más agua aunque gasten más. Para saber el consumo exacto del tuyo, usa un medidor de enchufe durante unos días.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta un deshumidificador?", "Uno de compresor de 200 W gasta 0,2 kWh cada hora, unos 3 céntimos a 0,15 €/kWh. Usándolo 8 horas al día son unos 7 € al mes."),
            ("¿Qué gasta más, un deshumidificador o un aire acondicionado?", "Un deshumidificador doméstico suele gastar menos que un aire acondicionado, que tiene de 2 a 5 veces más potencia, pero no enfría: el aire sale incluso un poco más caliente."),
            ("¿Es mejor tenerlo siempre encendido?", "No hace falta: con el higrostato a un 50-55 % de humedad se para solo cuando llega a ese nivel. Por debajo del 40 % gastarías luz de más y el ambiente quedaría demasiado seco."),
        ],
        "relacionadas": ["punto-de-rocio", "consumo-electrodomesticos", "precio-hora-luz", "consumo-standby"],
    },
    {
        "slug": "consumo-purificador-aire-anual",
        "titulo": "Calculadora de consumo de un purificador de aire",
        "titulo_seo": "Cuánta luz gasta un purificador de aire al año, con el filtro",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta al año un purificador de aire según la velocidad y las horas al día, y súmale lo que cuesta cambiar el filtro.",
        "palabras": ["cuanto gasta un purificador de aire", "consumo purificador de aire", "purificador de aire luz al mes", "purificador hepa consumo", "coste filtro purificador", "purificador de aire 24 horas gasto"],
        "intro": "Elige la velocidad a la que lo tienes normalmente y las horas al día que está encendido. Si sabes los vatios exactos a esa velocidad (vienen en el manual), ponlos; si no, se usa un valor típico. Añade el precio del filtro y cada cuánto lo cambias para ver el coste total.",
        "campos": [
            {"id": "vel", "etiqueta": "Velocidad a la que lo usas", "tipo": "opciones", "valor": "med",
             "opciones": [("noc", "Modo noche (unos 3 W)"), ("baj", "Baja (unos 8 W)"), ("med", "Media (unos 20 W)"), ("alt", "Alta (unos 45 W)")]},
            {"id": "w", "etiqueta": "Potencia exacta a esa velocidad (0 = valor típico)", "valor": 0, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "h", "etiqueta": "Horas al día encendido", "valor": 12, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "e", "etiqueta": "Consumo en espera el resto del día", "valor": 0.5, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "pf", "etiqueta": "Precio del filtro de recambio", "valor": 40, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mf", "etiqueta": "Cada cuántos meses cambias el filtro", "valor": 12, "paso": "any", "min": 0, "unidad": "meses"},
        ],
        "calculo": r"""
var tip = {noc: 3, baj: 8, med: 20, alt: 45}[v.vel];
if (!tip) return "Elige la velocidad.";
var w = v.w > 0 ? v.w : tip;
if (!(v.h >= 0) || v.h > 24) return "Pon las horas al día encendido (de 0 a 24).";
var kOn = w * v.h / 1000 * 365, kEsp = (v.e || 0) * (24 - v.h) / 1000 * 365, k = kOn + kEsp;
if (!(k > 0)) return "Pon las horas al día que está encendido.";
var r = [["Consumo al año (kWh)", k, "num"], ["Potencia usada (W)", w, "num"], ["Funcionando (kWh al año)", kOn, "num"], ["En espera (kWh al año)", kEsp, "num"]];
var luz = v.p > 0 ? k * v.p : 0;
if (v.p > 0) { r.push(["Luz al año", luz, "eur"]); r.push(["Luz al mes", luz / 12, "eur"]); }
var fil = (v.pf > 0 && v.mf > 0) ? v.pf * 12 / v.mf : 0;
if (fil > 0) { r.push(["Filtros al año", fil, "eur"]); r.push(["Coste total al año (luz y filtros)", luz + fil, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un purificador de aire es un ventilador que empuja el aire a través de un filtro (normalmente HEPA y de carbón activo). Su consumo depende sobre todo de la velocidad: a máxima velocidad gasta varias veces más que en modo noche.</p>
<code class="formula">kWh al año = (vatios × horas encendido + vatios en espera × horas apagado) × 365 ÷ 1.000</code>
<p>Si no pones la potencia exacta, se usan valores típicos de un purificador doméstico mediano: unos 3 W en modo noche, 8 W a velocidad baja, 20 W a media y 45 W a alta. Los grandes, para salones de más de 50 m², pueden gastar el doble. El coste de los filtros se reparte por meses: un filtro de 40 € que se cambia cada 12 meses son 40 € al año.</p>
<h2>Ejemplo</h2>
<p>Un purificador a velocidad media (20 W) encendido 12 horas al día gasta 20 × 12 × 365 ÷ 1.000 = 87,6 kWh, más 2,2 kWh en espera a 0,5 W: <strong>unos 90 kWh al año</strong>, unos 13,50 € a 0,15 €/kWh. Con un filtro de 40 € al año, el total es de unos 53 €.</p>
<h2>Cómo interpretarlo</h2>
<p>En casi todos los purificadores el filtro cuesta más que la luz. Usarlo en modo automático, que sube la velocidad solo cuando el sensor detecta partículas, ahorra luz y alarga la vida del filtro. No alargues demasiado el cambio: un filtro saturado deja pasar menos aire y limpia peor.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta un purificador de aire encendido todo el día?", "A velocidad media, unos 20 W: 24 horas al día son unos 175 kWh al año, unos 26 € a 0,15 €/kWh. En modo noche, menos de 5 € al año."),
            ("¿Se puede dejar el purificador encendido toda la noche?", "Sí, están pensados para eso. En modo noche gastan muy poco y hacen menos ruido."),
            ("¿Cada cuánto se cambia el filtro de un purificador?", "Depende del modelo y del aire de tu casa: los fabricantes suelen indicar de 6 a 12 meses. Muchos aparatos avisan con una luz cuando toca cambiarlo."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "consumo-standby", "precio-hora-luz", "consumo-aparatos-en-espera"],
    },
    {
        "slug": "consumo-ventilador-anual",
        "titulo": "Calculadora de consumo de un ventilador",
        "titulo_seo": "Cuánta luz gasta un ventilador de pie, de techo o de torre",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y los euros que gasta un ventilador de pie, de techo, de torre o de sobremesa en verano según las horas al día y los días de uso.",
        "palabras": ["cuanto gasta un ventilador", "consumo ventilador de techo", "cuanta luz gasta un ventilador de pie", "ventilador consumo al mes", "ventilador de torre consumo", "ventilador dc consumo"],
        "intro": "Elige el tipo de ventilador o pon sus vatios (vienen en la etiqueta o en la caja), cuántas horas al día lo usas y cuántos días de verano. Se calcula lo que gasta en el verano, al mes y por hora.",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de ventilador", "tipo": "opciones", "valor": "pie",
             "opciones": [("pie", "De pie (unos 50 W)"), ("tec", "De techo con motor normal (unos 60 W)"), ("dc", "De techo con motor DC (unos 25 W)"), ("tor", "De torre (unos 40 W)"), ("mes", "De sobremesa (unos 25 W)")]},
            {"id": "w", "etiqueta": "Potencia exacta (0 = valor típico)", "valor": 0, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Es la potencia máxima; a velocidad baja gasta bastante menos."},
            {"id": "h", "etiqueta": "Horas al día", "valor": 8, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "d", "etiqueta": "Días de uso al año", "valor": 90, "paso": 1, "min": 0, "max": 366, "unidad": "días"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var tip = {pie: 50, tec: 60, dc: 25, tor: 40, mes: 25}[v.t];
if (!tip) return "Elige el tipo de ventilador.";
var w = v.w > 0 ? v.w : tip;
if (!(v.h > 0) || v.h > 24) return "Pon las horas al día que lo usas (de 0 a 24).";
if (!(v.d > 0)) return "Pon los días de uso al año.";
var k = w * v.h * v.d / 1000;
var r = [["Consumo en la temporada (kWh)", k, "num"], ["Potencia usada (W)", w, "num"], ["Consumo cada día (kWh)", w * v.h / 1000, "num"]];
if (v.p > 0) { r.push(["Coste en la temporada", k * v.p, "eur"]); r.push(["Coste al mes (30 días)", w * v.h * 30 / 1000 * v.p, "eur"]); r.push(["Coste por hora", w / 1000 * v.p, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un ventilador solo mueve aire con un motor pequeño, así que gasta poco. El consumo es su potencia por las horas de uso:</p>
<code class="formula">kWh = vatios × horas al día × días ÷ 1.000</code>
<p>Si no pones los vatios, se usan valores típicos a velocidad alta: unos 50 W un ventilador de pie, 60 W uno de techo con motor de corriente alterna, 25 W uno de techo con motor DC (de corriente continua), 40 W uno de torre y 25 W uno de sobremesa. A velocidad baja, gastan aproximadamente la mitad o menos.</p>
<h2>Ejemplo</h2>
<p>Un ventilador de pie de 50 W, 8 horas al día durante 90 días de verano: 50 × 8 × 90 ÷ 1.000 = <strong>36 kWh</strong>. A 0,15 €/kWh son 5,40 € en todo el verano, menos de 1 céntimo por hora.</p>
<h2>Cómo interpretarlo</h2>
<p>Un ventilador gasta de 10 a 20 veces menos que un aire acondicionado, pero no baja la temperatura: refresca porque el aire en movimiento ayuda a evaporar el sudor. Por eso solo sirve si hay alguien en la habitación; dejarlo encendido en un cuarto vacío es gastar luz para nada. Los de techo con motor DC son los que menos gastan.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta un ventilador toda la noche?", "Uno de pie de 50 W durante 8 horas gasta 0,4 kWh, unos 6 céntimos a 0,15 €/kWh."),
            ("¿Gasta mucho un ventilador de techo?", "No: de 15 a 75 W según el motor y la velocidad. Los de motor DC son los más eficientes."),
            ("¿Qué gasta más, un ventilador o el aire acondicionado?", "El aire acondicionado, con mucha diferencia: un equipo de 1.000 W gasta lo mismo en una hora que un ventilador de 50 W en 20 horas."),
        ],
        "relacionadas": ["gasto-aire-acondicionado", "consumo-electrodomesticos", "precio-hora-luz", "frigorias-aire-acondicionado"],
    },
    {
        "slug": "consumo-depuradora-piscina-anual",
        "titulo": "Calculadora de consumo de la depuradora de la piscina",
        "titulo_seo": "Cuánta luz gasta la depuradora de la piscina y cuántas horas filtrar",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y euros que gasta la depuradora de tu piscina según la potencia de la bomba y las horas de filtrado, y cuántas veces se filtra el agua.",
        "palabras": ["cuanto gasta la depuradora de la piscina", "consumo bomba piscina", "horas depuradora piscina", "cuanta luz gasta una depuradora", "coste depuradora piscina al mes", "renovaciones agua piscina"],
        "intro": "Pon la potencia de la bomba (en la placa del motor), las horas de filtrado al día y los días de la temporada. Si sabes el volumen de la piscina y el caudal de la bomba, también se calcula cuántas veces se filtra toda el agua cada día.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de la bomba", "valor": 750, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Usa la potencia absorbida (P1) de la placa. Si solo pone CV o HP, una bomba de 1 CV suele absorber unos 900 W."},
            {"id": "h", "etiqueta": "Horas de filtrado al día", "valor": 8, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "d", "etiqueta": "Días de la temporada", "valor": 120, "paso": 1, "min": 0, "max": 366, "unidad": "días"},
            {"id": "vol", "etiqueta": "Volumen de la piscina (opcional)", "valor": 50, "paso": "any", "min": 0, "unidad": "m³"},
            {"id": "q", "etiqueta": "Caudal de la bomba (opcional)", "valor": 10, "paso": "any", "min": 0, "unidad": "m³/h"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.w > 0)) return "Pon la potencia de la bomba en vatios.";
if (!(v.h > 0) || v.h > 24) return "Pon las horas de filtrado al día (de 0 a 24).";
if (!(v.d > 0)) return "Pon los días de la temporada.";
var kDia = v.w * v.h / 1000, k = kDia * v.d;
var r = [["Consumo en la temporada (kWh)", k, "num"], ["Consumo cada día (kWh)", kDia, "num"]];
if (v.p > 0) { r.push(["Coste en la temporada", k * v.p, "eur"]); r.push(["Coste al mes (30 días)", kDia * 30 * v.p, "eur"]); r.push(["Coste cada día", kDia * v.p, "eur"]); }
if (v.vol > 0 && v.q > 0) { r.push(["Horas para filtrar toda el agua una vez", v.vol / v.q, "horas"]); r.push(["Veces que se filtra el agua al día", v.q * v.h / v.vol, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La depuradora gasta lo que consume su bomba mientras funciona:</p>
<code class="formula">kWh = vatios de la bomba × horas al día × días ÷ 1.000</code>
<p>Con el volumen de la piscina y el caudal de la bomba se calcula cuánto tarda en pasar toda el agua por el filtro (volumen ÷ caudal) y cuántas veces se filtra al día (caudal × horas ÷ volumen). Es la referencia para saber si filtras poco o demasiado.</p>
<h2>Ejemplo</h2>
<p>Una bomba de 750 W filtrando 8 horas al día durante 120 días gasta 750 × 8 × 120 ÷ 1.000 = <strong>720 kWh</strong>, unos 108 € a 0,15 €/kWh. Con una piscina de 50 m³ y una bomba de 10 m³/h, toda el agua tarda 5 horas en pasar por el filtro, así que en 8 horas se filtra 1,6 veces.</p>
<h2>Cómo interpretarlo</h2>
<p>Una costumbre habitual en piscinas particulares es filtrar al menos una vez todo el volumen al día, y más cuando hace mucho calor o hay muchos bañistas, pero lo que manda es que el agua esté clara y con el cloro y el pH en su sitio. Si tienes tarifa con discriminación horaria, programa el filtrado en las horas más baratas. Una bomba de velocidad variable a baja velocidad durante más horas puede gastar bastante menos que una de una velocidad.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta la depuradora de una piscina?", "Una bomba de 750 W filtrando 8 horas al día gasta 6 kWh diarios, unos 0,90 € al día y unos 27 € al mes a 0,15 €/kWh."),
            ("¿Cuántas horas al día tiene que funcionar la depuradora?", "Las necesarias para que pase al menos una vez toda el agua por el filtro: divide el volumen de la piscina entre el caudal de la bomba. En pleno verano se suele filtrar más."),
            ("¿Es mejor filtrar de día o de noche?", "Para el agua, mejor en las horas de más sol y calor, cuando el cloro se gasta más. Para la factura, en las horas más baratas de tu tarifa. Muchos reparten el filtrado en dos tramos."),
        ],
        "relacionadas": ["litros-piscina", "cloro-piscina", "consumo-electrodomesticos", "precio-hora-luz"],
    },
    {
        "slug": "ahorro-cambiar-frigorifico",
        "titulo": "¿Compensa cambiar el frigorífico? Ahorro y amortización",
        "titulo_seo": "Cuánto ahorro si cambio un frigorífico viejo por uno nuevo",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Compara lo que gasta tu frigorífico viejo con uno nuevo según los kWh al año de la etiqueta energética y calcula el ahorro y en cuántos años se paga.",
        "palabras": ["compensa cambiar el frigorifico", "ahorro frigorifico nuevo", "cuanto gasta un frigorifico viejo", "kwh annum frigorifico", "etiqueta energetica frigorifico consumo", "amortizar frigorifico eficiente"],
        "intro": "Pon lo que gasta al año tu frigorífico actual (mídelo con un medidor de enchufe durante una semana y multiplica por 52) y el consumo del nuevo, que aparece en la etiqueta energética en kWh/annum. Con el precio del nuevo se calcula cuántos años tarda en pagarse con el ahorro.",
        "campos": [
            {"id": "a", "etiqueta": "Consumo del frigorífico actual", "valor": 450, "paso": "any", "min": 0, "unidad": "kWh/año"},
            {"id": "n", "etiqueta": "Consumo del frigorífico nuevo (etiqueta)", "valor": 180, "paso": "any", "min": 0, "unidad": "kWh/año"},
            {"id": "pr", "etiqueta": "Precio del frigorífico nuevo", "valor": 600, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "vida", "etiqueta": "Años que esperas que dure el nuevo", "valor": 15, "paso": "any", "min": 0, "unidad": "años"},
        ],
        "calculo": r"""
if (!(v.a > 0) || !(v.n > 0)) return "Pon el consumo al año de los dos frigoríficos.";
if (!(v.p > 0)) return "Pon el precio de la luz.";
var ah = v.a - v.n;
var r = [["Ahorro de energía al año (kWh)", ah, "num"], ["Gasto del actual al año", v.a * v.p, "eur"], ["Gasto del nuevo al año", v.n * v.p, "eur"], ["Ahorro al año", ah * v.p, "eur"]];
if (ah <= 0) { r.push(["Resultado", "El nuevo gasta igual o más: no hay ahorro de luz", "texto"]); return r; }
r.push(["Ahorro en porcentaje", ah / v.a * 100, "pct"]);
if (v.pr > 0) r.push(["Años para pagar el frigorífico con el ahorro", v.pr / (ah * v.p), "anios"]);
if (v.vida > 0) { r.push(["Ahorro en toda su vida", ah * v.p * v.vida, "eur"]); if (v.pr > 0) r.push(["Balance al final de su vida (ahorro − precio)", ah * v.p * v.vida - v.pr, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ahorro es la diferencia entre lo que gasta el frigorífico viejo y lo que gastará el nuevo, por el precio de la luz. Dividiendo el precio del nuevo entre ese ahorro sale el número de años que tarda en pagarse solo con lo que dejas de gastar en luz.</p>
<code class="formula">Ahorro al año = (kWh del actual − kWh del nuevo) × precio de la luz<br>Años para amortizar = precio del nuevo ÷ ahorro al año</code>
<p>El consumo del nuevo es el que aparece en la etiqueta energética europea en kWh/annum (kWh al año), medido en condiciones de ensayo. En casa puede variar algo según la temperatura de la cocina, las veces que abres la puerta y dónde está colocado. Para el viejo, lo más fiable es medirlo con un medidor de enchufe durante varios días completos.</p>
<h2>Ejemplo</h2>
<p>Un frigorífico viejo que gasta 450 kWh al año frente a uno nuevo de 180 kWh: ahorras 270 kWh, unos 40,50 € al año a 0,15 €/kWh. Si el nuevo cuesta 600 €, tarda <strong>unos 15 años</strong> en pagarse solo con el ahorro.</p>
<h2>Cómo interpretarlo</h2>
<p>Cambiar un frigorífico que funciona bien rara vez se paga solo con el ahorro de luz, salvo que el viejo gaste muchísimo. Pero si tienes que cambiarlo de todos modos, pagar algo más por uno eficiente sí suele compensar: compara la diferencia de precio entre dos modelos con la diferencia de consumo de sus etiquetas.</p>
""",
        "faq": [
            ("¿Cuánto gasta un frigorífico viejo?", "Depende mucho del modelo y del estado de las gomas, pero un combi de hace 15 o 20 años puede gastar de 400 a 700 kWh al año, el doble o el triple que uno nuevo eficiente del mismo tamaño."),
            ("¿Dónde veo lo que gasta un frigorífico nuevo?", "En la etiqueta energética, que indica el consumo en kWh al año (kWh/annum) además de la clase, de la A a la G."),
            ("¿Compensa cambiar un frigorífico que funciona?", "Solo por la luz, casi nunca: el ahorro suele tardar más de 10 años en pagar el aparato. Compensa más elegir bien cuando toca cambiarlo."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "precio-hora-luz", "consumo-standby", "conservacion-nevera"],
    },
    {
        "slug": "coste-luz-por-ciclo-lavavajillas",
        "titulo": "Cuánto cuesta cada lavado del lavavajillas",
        "titulo_seo": "Coste de luz y agua de cada lavado del lavavajillas según la etiqueta",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula lo que cuesta cada lavado del lavavajillas en luz y agua según los kWh por 100 ciclos de la etiqueta, el programa y los lavados a la semana.",
        "palabras": ["cuanto gasta un lavavajillas por lavado", "coste lavavajillas por ciclo", "consumo lavavajillas kwh", "lavavajillas programa eco consumo", "cuanto cuesta poner el lavavajillas", "kwh 100 ciclos lavavajillas"],
        "intro": "Mira en la etiqueta energética de tu lavavajillas el consumo en kWh por 100 ciclos y los litros por ciclo (son los del programa eco). Elige el programa que usas normalmente y cuántas veces lo pones a la semana.",
        "campos": [
            {"id": "k", "etiqueta": "Consumo de la etiqueta (programa eco)", "valor": 75, "paso": "any", "min": 0, "unidad": "kWh/100 ciclos"},
            {"id": "l", "etiqueta": "Agua por ciclo (etiqueta)", "valor": 9.5, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "pr", "etiqueta": "Programa que usas", "tipo": "opciones", "valor": "eco",
             "opciones": [("eco", "Eco (el de la etiqueta)"), ("auto", "Automático o normal (unas 1,4 veces el eco)"), ("int", "Intensivo de 65-70 °C (unas 1,8 veces el eco)"), ("rap", "Rápido o corto (parecido al eco)")]},
            {"id": "n", "etiqueta": "Lavados a la semana", "valor": 5, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "pa", "etiqueta": "Precio del agua (opcional)", "valor": 2, "paso": "any", "min": 0, "unidad": "€/m³"},
        ],
        "calculo": r"""
if (!(v.k > 0)) return "Pon el consumo de la etiqueta en kWh por 100 ciclos.";
if (!(v.p > 0)) return "Pon el precio de la luz.";
var f = {eco: 1, auto: 1.4, int: 1.8, rap: 1}[v.pr] || 1;
var kc = v.k / 100 * f, cl = kc * v.p, ca = v.pa > 0 && v.l > 0 ? v.l / 1000 * v.pa : 0;
var r = [["Coste de cada lavado", cl + ca, "eur"], ["Luz de cada lavado (kWh)", kc, "num"], ["Coste de la luz por lavado", cl, "eur"]];
if (ca > 0) r.push(["Coste del agua por lavado", ca, "eur"]);
if (v.n > 0) { var la = v.n * 52; r.push(["Lavados al año", la, "int"], ["Luz al año (kWh)", kc * la, "num"], ["Coste al año (luz y agua)", (cl + ca) * la, "eur"], ["Coste al mes", (cl + ca) * la / 12, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La etiqueta energética europea de los lavavajillas (Reglamento Delegado (UE) 2019/2017, en vigor desde marzo de 2021) indica el consumo de energía en <strong>kWh por 100 ciclos</strong> del programa eco y el agua en litros por ciclo. Dividiendo entre 100 sale lo que gasta cada lavado:</p>
<code class="formula">kWh por lavado = kWh/100 ciclos ÷ 100 × factor del programa<br>Coste = kWh × precio de la luz + litros ÷ 1.000 × precio del agua (€/m³)</code>
<p>El programa eco lava a menos temperatura durante más tiempo y es el que menos gasta. Los factores de los otros programas son aproximados: un automático suele gastar alrededor de un 40 % más y un intensivo de 65-70 °C casi el doble. Si tu manual da el consumo de cada programa, usa ese dato en kWh × 100 con el programa eco.</p>
<h2>Ejemplo</h2>
<p>Un lavavajillas de 75 kWh/100 ciclos y 9,5 litros en programa eco gasta 0,75 kWh por lavado: 0,11 € de luz a 0,15 €/kWh y unos 0,02 € de agua a 2 €/m³. Con 5 lavados a la semana son <strong>unos 34 € al año</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Lavar con el lavavajillas lleno suele gastar menos agua que fregar a mano la misma vajilla con el grifo abierto. La mayor parte de la energía se va en calentar el agua, así que el programa influye más que la clase energética. El precio del agua incluye en la factura el suministro, el alcantarillado y la depuración: divide el total entre los m³ consumidos para saber el tuyo.</p>
""",
        "faq": [
            ("¿Cuánto cuesta poner el lavavajillas?", "En programa eco, un lavavajillas normal gasta entre 0,6 y 1 kWh por lavado: unos 0,10 a 0,15 € de luz a 0,15 €/kWh, más 1 o 2 céntimos de agua."),
            ("¿Qué significa kWh/100 ciclos en la etiqueta?", "Es lo que gasta el lavavajillas en 100 lavados con el programa eco. Divídelo entre 100 para saber lo que gasta en cada uno."),
            ("¿Gasta menos el programa rápido?", "No siempre: lava menos tiempo pero suele calentar más el agua. El que menos gasta es el eco, aunque dure más."),
        ],
        "relacionadas": ["coste-lavadora-por-lavado", "consumo-electrodomesticos", "precio-hora-luz", "consumo-agua-casa"],
    },
    {
        "slug": "coste-secadora-por-ciclo",
        "titulo": "Cuánto gasta la secadora en cada secado",
        "titulo_seo": "Consumo y coste de la secadora por ciclo y al año según la etiqueta",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula lo que cuesta cada secado de la secadora y su gasto al año con el dato de la etiqueta energética, nueva (kWh/100 ciclos) o antigua (kWh/año).",
        "palabras": ["cuanto gasta una secadora por ciclo", "coste secadora por secado", "consumo secadora bomba de calor", "secadora kwh al año", "cuanto cuesta poner la secadora", "secadora etiqueta energetica consumo"],
        "intro": "Mira en la etiqueta energética de tu secadora el consumo. En la etiqueta nueva aparece en kWh por 100 ciclos; en la antigua, en kWh al año calculados para 160 secados. Elige cuál tienes y cuántos secados haces a la semana.",
        "campos": [
            {"id": "e", "etiqueta": "Tipo de etiqueta", "tipo": "opciones", "valor": "ant",
             "opciones": [("nue", "Nueva (kWh/100 ciclos)"), ("ant", "Antigua (kWh/año, 160 ciclos)")]},
            {"id": "k", "etiqueta": "Consumo de la etiqueta", "valor": 176, "paso": "any", "min": 0, "unidad": "kWh",
             "segun": {"e": {"nue": "Consumo de la etiqueta (kWh por 100 ciclos)", "ant": "Consumo de la etiqueta (kWh al año)"}}},
            {"id": "n", "etiqueta": "Secados a la semana", "valor": 3, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.k > 0)) return "Pon el consumo que aparece en la etiqueta.";
if (!(v.p > 0)) return "Pon el precio de la luz.";
var kc = v.e === "nue" ? v.k / 100 : v.k / 160;
var r = [["Coste de cada secado", kc * v.p, "eur"], ["Luz de cada secado (kWh)", kc, "num"]];
if (v.n > 0) { var s = v.n * 52; r.push(["Secados al año", s, "int"], ["Luz al año (kWh)", kc * s, "num"], ["Coste al año", kc * s * v.p, "eur"], ["Coste al mes", kc * s * v.p / 12, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La etiqueta energética dice cuánto gasta la secadora en condiciones de ensayo (una mezcla de cargas completas y medias con algodón). Hay dos versiones:</p>
<ul>
<li><strong>Etiqueta nueva</strong> (Reglamento Delegado (UE) 2023/2534, obligatoria desde el 1 de julio de 2025): el consumo aparece en kWh por 100 ciclos. Cada secado gasta ese número ÷ 100.</li>
<li><strong>Etiqueta antigua</strong> (de A+++ a D): el consumo aparece en kWh al año calculados para 160 ciclos. Cada secado gasta ese número ÷ 160.</li>
</ul>
<code class="formula">Coste por secado = kWh por ciclo × precio de la luz<br>Coste al año = coste por secado × secados a la semana × 52</code>
<h2>Ejemplo</h2>
<p>Una secadora de bomba de calor con etiqueta antigua de 176 kWh/año gasta 176 ÷ 160 = 1,1 kWh por secado: <strong>0,165 €</strong> a 0,15 €/kWh. Con 3 secados a la semana son unos 172 kWh y 26 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>Las secadoras de bomba de calor gastan aproximadamente la mitad o menos que las de condensación o evacuación con resistencia. El gasto real sube si la ropa sale de la lavadora poco centrifugada o si llenas el tambor a medias. Centrifugar a más revoluciones y limpiar el filtro en cada uso reduce el consumo.</p>
""",
        "faq": [
            ("¿Cuánto gasta una secadora por ciclo?", "Una de bomba de calor gasta de 1 a 2 kWh por ciclo (de 0,15 a 0,30 € a 0,15 €/kWh) y una de resistencia (condensación o evacuación) de 3 a 5 kWh."),
            ("¿Cómo paso los kWh/año de la etiqueta antigua a cada secado?", "Divide entre 160, que son los ciclos al año que usa la etiqueta antigua. Con la etiqueta nueva, divide los kWh/100 ciclos entre 100."),
            ("¿Compensa una secadora de bomba de calor?", "Cuesta más, pero gasta mucho menos en cada secado. Cuantas más veces la uses, antes se paga la diferencia de precio."),
        ],
        "relacionadas": ["coste-lavadora-por-lavado", "secado-ropa-tendedero-tiempo", "consumo-electrodomesticos", "precio-hora-luz"],
    },
    {
        "slug": "consumo-termo-electrico",
        "titulo": "Cuánta luz gasta un termo eléctrico",
        "titulo_seo": "Consumo de un termo eléctrico al día y al año, y tiempo de calentamiento",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y el coste de calentar el agua con un termo eléctrico según los litros que gastas, la temperatura y las pérdidas, y cuánto tarda en calentar.",
        "palabras": ["cuanto gasta un termo electrico", "consumo termo electrico al mes", "termo electrico kwh", "cuanto tarda en calentar un termo", "coste agua caliente termo", "termo 80 litros consumo"],
        "intro": "Pon cuántos litros de agua caliente del termo gastáis al día, la temperatura a la que está programado y la del agua del grifo. Las pérdidas en espera son lo que gasta el termo para mantener el agua caliente aunque no la uses; si no las sabes, deja el valor orientativo.",
        "campos": [
            {"id": "l", "etiqueta": "Agua caliente del termo al día", "valor": 100, "paso": "any", "min": 0, "unidad": "litros",
             "ayuda": "Una ducha de 8 minutos usa unos 40-50 litros de agua mezclada, de los que algo más de la mitad sale del termo a 60 °C."},
            {"id": "tt", "etiqueta": "Temperatura del termo", "valor": 60, "paso": "any", "unidad": "°C"},
            {"id": "tf", "etiqueta": "Temperatura del agua fría", "valor": 15, "paso": "any", "unidad": "°C"},
            {"id": "per", "etiqueta": "Pérdidas en espera", "valor": 1, "paso": "any", "min": 0, "unidad": "kWh/día"},
            {"id": "cap", "etiqueta": "Capacidad del termo", "valor": 80, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "w", "etiqueta": "Potencia de la resistencia", "valor": 1500, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var dt = v.tt - v.tf;
if (!(dt > 0)) return "La temperatura del termo tiene que ser mayor que la del agua fría.";
if (!(v.l >= 0)) return "Pon los litros de agua caliente al día.";
var per = v.per > 0 ? v.per : 0;
var ka = v.l * dt * 1.163 / 1000, kd = ka + per;
var r = [["Consumo al día (kWh)", kd, "num"], ["Para calentar el agua que usas (kWh/día)", ka, "num"], ["Consumo al año (kWh)", kd * 365, "num"]];
if (v.p > 0) r.push(["Coste al día", kd * v.p, "eur"], ["Coste al mes (30 días)", kd * 30 * v.p, "eur"], ["Coste al año", kd * 365 * v.p, "eur"]);
if (v.cap > 0 && v.w > 0) r.push(["Tiempo para calentar el termo entero", v.cap * dt * 1.163 / v.w, "horas"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para subir un grado la temperatura de un litro de agua hacen falta 4,186 kJ, que son <strong>1,163 Wh</strong>. Una resistencia eléctrica convierte casi toda la electricidad en calor, así que:</p>
<code class="formula">kWh al día = litros × (temperatura del termo − temperatura del agua fría) × 1,163 ÷ 1.000 + pérdidas en espera<br>Horas para calentar = capacidad × diferencia de temperatura × 1,163 ÷ vatios</code>
<p>Las <strong>pérdidas en espera</strong> son el calor que se escapa por el aislamiento del depósito: el termo lo repone aunque no abras el grifo. En un termo de 80 a 100 litros suelen estar entre 0,7 y 1,5 kWh al día; el dato de tu modelo viene en su ficha de producto.</p>
<h2>Ejemplo</h2>
<p>Una casa que gasta 100 litros del termo a 60 °C con el agua de la red a 15 °C necesita 100 × 45 × 1,163 = 5,23 kWh al día, más 1 kWh de pérdidas: <strong>6,23 kWh al día</strong>, unos 2.275 kWh y 341 € al año a 0,15 €/kWh. Un termo de 80 litros con una resistencia de 1.500 W tarda unas 3 horas y 8 minutos en calentarse entero.</p>
<h2>Cómo interpretarlo</h2>
<p>El agua caliente suele ser uno de los gastos de luz más grandes de una casa con termo. Bajar la temperatura del termo reduce las pérdidas, pero por debajo de 60 °C aumenta el riesgo de legionela si el agua se queda mucho tiempo parada. Duchas más cortas, un reductor de caudal y programar el termo en las horas más baratas son las formas más efectivas de ahorrar.</p>
""",
        "faq": [
            ("¿Cuánto gasta un termo eléctrico al mes?", "Para una familia que use 100 litros de agua caliente al día, unos 190 kWh al mes, alrededor de 28 € a 0,15 €/kWh. Con más duchas o agua más fría en invierno, más."),
            ("¿Cuánto tarda en calentar un termo de 80 litros?", "Con una resistencia de 1.500 W y el agua a 15 °C, unas 3 horas para llevarlo a 60 °C."),
            ("¿Es mejor dejar el termo siempre encendido?", "Si tienes tarifa por horas, conviene programarlo para que caliente en las horas baratas. Apagarlo y encenderlo cada día solo ahorra las pérdidas en espera de las horas apagado."),
        ],
        "relacionadas": ["ducha-o-banera", "consumo-electrodomesticos", "precio-hora-luz", "calor-especifico"],
    },
    {
        "slug": "consumo-calefactor-electrico-anual",
        "titulo": "Cuánta luz gasta un calefactor o un radiador eléctrico",
        "titulo_seo": "Consumo de un calefactor, radiador de aceite o convector al día y en el invierno",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y el coste de un calefactor, un radiador de aceite o un convector según la potencia, las horas y el tiempo que está encendida la resistencia.",
        "palabras": ["cuanto gasta un calefactor", "consumo radiador de aceite", "cuanto gasta un radiador electrico al mes", "calefactor 2000w consumo", "convector consumo luz", "gasto estufa electrica"],
        "intro": "Pon la potencia del aparato (en la placa o la caja) y las horas al día que lo tienes encendido. Con termostato, la resistencia no está siempre funcionando: indica qué parte del tiempo calienta de verdad (un 100 % si está al máximo sin parar).",
        "campos": [
            {"id": "w", "etiqueta": "Potencia", "valor": 2000, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "f", "etiqueta": "Parte del tiempo que calienta la resistencia", "valor": 70, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "h", "etiqueta": "Horas encendido al día", "valor": 5, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "d", "etiqueta": "Días de uso en el invierno", "valor": 120, "paso": 1, "min": 0, "max": 366, "unidad": "días"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "scop", "etiqueta": "Rendimiento de una bomba de calor para comparar (SCOP, opcional)", "valor": 3.5, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.w > 0)) return "Pon la potencia del aparato en vatios.";
if (!(v.h > 0) || v.h > 24) return "Pon las horas al día (de 0 a 24).";
if (!(v.f > 0) || v.f > 100) return "Pon qué parte del tiempo calienta, entre 1 y 100 %.";
var kd = v.w / 1000 * v.h * v.f / 100, d = v.d > 0 ? v.d : 0;
var r = [["Consumo al día (kWh)", kd, "num"]];
if (d > 0) r.push(["Consumo en el invierno (kWh)", kd * d, "num"]);
if (v.p > 0) { r.push(["Coste al día", kd * v.p, "eur"], ["Coste al mes (30 días)", kd * 30 * v.p, "eur"]); if (d > 0) r.push(["Coste en el invierno", kd * d * v.p, "eur"]); }
if (v.p > 0 && v.scop > 1 && d > 0) r.push(["Mismo calor con bomba de calor (coste)", kd * d * v.p / v.scop, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un calefactor, un radiador de aceite, un convector o una estufa eléctrica convierten toda la electricidad en calor: 1 kWh de luz da 1 kWh de calor, da igual el tipo. Lo que gasta depende de la potencia y de cuánto tiempo funciona la resistencia:</p>
<code class="formula">kWh al día = vatios ÷ 1.000 × horas × parte del tiempo que calienta</code>
<p>Con el termostato, cuando la habitación llega a la temperatura elegida la resistencia se apaga y vuelve a encenderse al enfriarse. En una habitación bien aislada puede calentar la mitad del tiempo o menos; en una fría o con el aparato al mínimo de potencia y sin termostato, todo el tiempo.</p>
<p>Una bomba de calor (aire acondicionado con modo calor o aerotermia) da varios kWh de calor por cada kWh de luz: es su SCOP. Por eso se compara el mismo calor dividido entre ese rendimiento.</p>
<h2>Ejemplo</h2>
<p>Un calefactor de 2.000 W encendido 5 horas al día que calienta el 70 % del tiempo gasta 2 × 5 × 0,7 = <strong>7 kWh al día</strong>: 1,05 € al día a 0,15 €/kWh. En un invierno de 120 días son 840 kWh y 126 €. El mismo calor con una bomba de calor de SCOP 3,5 costaría unos 36 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Un radiador de aceite no gasta menos que un calefactor de la misma potencia: tarda más en calentar y guarda el calor un rato al apagarse. Lo que más reduce el gasto es calentar solo la habitación en la que estás, cerrar puertas y bajar uno o dos grados el termostato.</p>
""",
        "faq": [
            ("¿Cuánto gasta un calefactor de 2.000 W en una hora?", "Funcionando sin parar, 2 kWh: 0,30 € a 0,15 €/kWh. Con termostato, menos, porque la resistencia se apaga cuando la habitación está caliente."),
            ("¿Gasta menos un radiador de aceite que un calefactor?", "No: con la misma potencia y el mismo tiempo encendida la resistencia, gastan lo mismo. El de aceite da un calor más suave y tarda más en calentar y en enfriarse."),
            ("¿Qué calefacción eléctrica gasta menos?", "La bomba de calor, porque da de 3 a 4 kWh de calor por cada kWh de luz. Todos los aparatos de resistencia dan solo 1."),
        ],
        "relacionadas": ["gasto-calefaccion", "gasto-aire-acondicionado", "precio-hora-luz", "consumo-electrodomesticos"],
    },
    {
        "slug": "consumo-horno-electrico-anual",
        "titulo": "Cuánta luz gasta el horno eléctrico",
        "titulo_seo": "Consumo y coste del horno eléctrico por uso y al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula lo que gasta el horno eléctrico en cada uso y al año según la potencia, el precalentamiento, los minutos de cocción y las veces que lo usas.",
        "palabras": ["cuanto gasta un horno electrico", "consumo horno electrico por hora", "coste usar el horno", "horno kwh", "cuanto cuesta encender el horno una hora", "gasto luz horno"],
        "intro": "Pon la potencia del horno (en la placa de características, suele estar entre 2.000 y 3.500 W), los minutos de precalentamiento y de cocción. Una vez caliente, el termostato enciende y apaga las resistencias: indica qué parte del tiempo calientan (sobre la mitad es lo habitual).",
        "campos": [
            {"id": "w", "etiqueta": "Potencia del horno", "valor": 2500, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "pre", "etiqueta": "Minutos de precalentamiento", "valor": 10, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "m", "etiqueta": "Minutos de cocción", "valor": 50, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "f", "etiqueta": "Parte del tiempo que calientan las resistencias al cocinar", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "n", "etiqueta": "Usos a la semana", "valor": 3, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.w > 0)) return "Pon la potencia del horno en vatios.";
if (!(v.pre >= 0) || !(v.m >= 0) || !(v.pre + v.m > 0)) return "Pon los minutos de precalentamiento y de cocción.";
if (!(v.f >= 0) || v.f > 100) return "La parte del tiempo que calientan tiene que estar entre 0 y 100 %.";
var kw = v.w / 1000, ku = kw * v.pre / 60 + kw * v.m / 60 * v.f / 100;
var r = [["Consumo por uso (kWh)", ku, "num"]];
if (v.p > 0) r.push(["Coste por uso", ku * v.p, "eur"]);
if (v.n > 0) { var u = v.n * 52; r.push(["Consumo al año (kWh)", ku * u, "num"]); if (v.p > 0) r.push(["Coste al año", ku * u * v.p, "eur"], ["Coste al mes", ku * u * v.p / 12, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Durante el precalentamiento el horno funciona a toda potencia. Después, el termostato mantiene la temperatura encendiendo y apagando las resistencias, así que gasta solo una parte del tiempo:</p>
<code class="formula">kWh por uso = kW × minutos de precalentamiento ÷ 60 + kW × minutos de cocción ÷ 60 × parte del tiempo que calientan</code>
<p>La etiqueta energética de los hornos (Reglamento Delegado (UE) 65/2014) da el consumo de un ciclo de ensayo estándar en modo convencional y con ventilador, en kWh por ciclo, que sirve para comparar modelos. En casa el gasto depende de la temperatura, del tiempo y de las veces que abres la puerta.</p>
<h2>Ejemplo</h2>
<p>Un horno de 2.500 W con 10 minutos de precalentamiento y 50 minutos de cocción en los que calienta la mitad del tiempo gasta 2,5 × 10 ÷ 60 + 2,5 × 50 ÷ 60 × 0,5 = 0,42 + 1,04 = <strong>1,46 kWh</strong>, unos 0,22 € a 0,15 €/kWh. Usándolo 3 veces a la semana son 228 kWh y 34 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>El modo con ventilador permite cocinar a unos 20 °C menos que el convencional y gasta algo menos. Precalentar solo cuando la receta lo necesita, no abrir la puerta y aprovechar para hornear varias cosas a la vez ahorra luz. Para raciones pequeñas, un microondas o una freidora de aire gastan mucho menos.</p>
""",
        "faq": [
            ("¿Cuánto gasta un horno eléctrico en una hora?", "Un horno de 2.500 W gasta entre 1 y 1,5 kWh en una hora de uso con precalentamiento incluido: de 0,15 a 0,23 € a 0,15 €/kWh."),
            ("¿Gasta mucho precalentar el horno?", "Unos 10 minutos a toda potencia son 0,4 kWh en un horno de 2.500 W, unos 6 céntimos. En muchos asados y guisos al horno no hace falta."),
            ("¿Gasta menos el horno con ventilador?", "Sí, algo menos, porque reparte mejor el calor y permite bajar la temperatura unos 20 °C respecto al modo convencional."),
        ],
        "relacionadas": ["horno-convencional-ventilador", "coste-cocinar-induccion-gas", "consumo-electrodomesticos", "precio-hora-luz"],
    },
    {
        "slug": "consumo-plancha-ropa-anual",
        "titulo": "Cuánta luz gasta la plancha",
        "titulo_seo": "Consumo de la plancha de ropa o del centro de planchado por hora y al año",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y el coste de planchar con una plancha de vapor o un centro de planchado según la potencia, las horas a la semana y el termostato.",
        "palabras": ["cuanto gasta una plancha", "consumo plancha de ropa", "cuanto gasta planchar una hora", "centro de planchado consumo", "plancha 2400w consumo", "gasto luz planchar"],
        "intro": "Pon la potencia de la plancha (en la base o la caja, suele estar entre 2.000 y 3.000 W) y las horas que planchas a la semana. El termostato apaga la resistencia cuando la suela llega a la temperatura: indica qué parte del tiempo calienta de verdad.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de la plancha", "valor": 2200, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "f", "etiqueta": "Parte del tiempo que calienta la resistencia", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "h", "etiqueta": "Horas de planchado a la semana", "valor": 2, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.w > 0)) return "Pon la potencia de la plancha en vatios.";
if (!(v.f > 0) || v.f > 100) return "Pon qué parte del tiempo calienta, entre 1 y 100 %.";
if (!(v.h > 0)) return "Pon las horas que planchas a la semana.";
var kh = v.w / 1000 * v.f / 100, ks = kh * v.h, ka = ks * 52;
var r = [["Consumo al año (kWh)", ka, "num"], ["Consumo por hora de planchado (kWh)", kh, "num"], ["Consumo a la semana (kWh)", ks, "num"]];
if (v.p > 0) r.push(["Coste por hora", kh * v.p, "eur"], ["Coste al mes", ka * v.p / 12, "eur"], ["Coste al año", ka * v.p, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La plancha calienta la suela con una resistencia. Al principio funciona a toda potencia y, cuando llega a la temperatura elegida, el termostato la va encendiendo y apagando (es la luz que se enciende y se apaga). Por eso gasta menos que su potencia máxima:</p>
<code class="formula">kWh por hora = vatios ÷ 1.000 × parte del tiempo que calienta<br>kWh al año = kWh por hora × horas a la semana × 52</code>
<p>Con mucho vapor, la plancha calienta más tiempo porque convertir el agua en vapor también gasta energía. En un centro de planchado con calderín, la caldera funciona además mientras está encendido aunque no estés planchando.</p>
<h2>Ejemplo</h2>
<p>Una plancha de 2.200 W que calienta la mitad del tiempo gasta 1,1 kWh por hora de planchado. Con 2 horas a la semana son 114 kWh al año, <strong>unos 17 €</strong> a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>Planchar gasta poco comparado con la calefacción o el agua caliente, pero se puede ahorrar planchando toda la ropa de una vez (el calentamiento inicial se repite menos), empezando por las prendas que necesitan menos temperatura y apagándola unos minutos antes de acabar para aprovechar el calor de la suela.</p>
""",
        "faq": [
            ("¿Cuánto gasta una plancha en una hora?", "Una plancha de 2.200 W gasta entre 1 y 1,5 kWh por hora según el vapor y la temperatura: de 0,15 a 0,23 € a 0,15 €/kWh."),
            ("¿Gasta más un centro de planchado que una plancha?", "Suele tener más potencia y su caldera calienta todo el rato que está encendido, pero plancha más rápido. Por hora gasta algo más; por prenda puede quedar parecido."),
            ("¿Cómo gastar menos al planchar?", "Planchar todo de una vez, ordenar las prendas de menos a más temperatura, no usar más vapor del necesario y apagar la plancha un poco antes de terminar."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "precio-hora-luz", "consumo-secador-pelo-anual", "coste-lavadora-por-lavado"],
    },
    {
        "slug": "consumo-congelador-arcon-anual",
        "titulo": "Cuánta luz gasta un congelador o un arcón",
        "titulo_seo": "Consumo de un congelador o arcón congelador al año según la etiqueta y la temperatura",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y el coste anual de un congelador o un arcón a partir de la etiqueta energética y la temperatura del sitio donde está.",
        "palabras": ["cuanto gasta un congelador", "consumo arcon congelador", "cuanta luz gasta un arcon", "consumo congelador al año", "congelador en el garaje consumo", "kwh congelador etiqueta"],
        "intro": "Pon el consumo anual que indica la etiqueta energética (en kWh/año, también en la ficha del producto de la base de datos europea EPREL) y la temperatura media del sitio donde está el aparato: una cocina, un trastero o un garaje.",
        "campos": [
            {"id": "e", "etiqueta": "Consumo de la etiqueta energética", "valor": 230, "paso": "any", "min": 0, "unidad": "kWh/año"},
            {"id": "t", "etiqueta": "Temperatura media de la habitación", "valor": 28, "paso": "any", "unidad": "°C"},
            {"id": "s", "etiqueta": "Aumento del consumo por cada grado más de calor", "valor": 4, "paso": "any", "min": 0, "max": 15, "unidad": "%"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.e > 0)) return "Pon el consumo anual de la etiqueta en kWh/año.";
if (!(v.s >= 0) || v.s > 15) return "Pon el aumento por grado entre 0 y 15 %.";
var f = 1 + v.s / 100 * (v.t - 24);
if (f < 0.3) f = 0.3;
var ka = v.e * f;
var r = [["Consumo estimado al año (kWh)", ka, "num"], ["Consumo al día (kWh)", ka / 365, "num"], ["Diferencia con la etiqueta", (f - 1) * 100, "pct"]];
if (v.p > 0) r.push(["Coste al mes", ka * v.p / 12, "eur"], ["Coste al año", ka * v.p, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En la Unión Europea, el consumo de la etiqueta de frigoríficos y congeladores se mide según el Reglamento Delegado (UE) 2019/2016: el aparato se ensaya con la habitación a 16 °C y a 32 °C, y el consumo diario es la media de los dos ensayos. Por eso la cifra de la etiqueta corresponde a una habitación de unos 24 °C de media.</p>
<p>Cuanto más calor hace alrededor, más trabaja el compresor. La calculadora corrige la etiqueta con un porcentaje por grado (un 4 % por defecto, un valor orientativo que puedes cambiar):</p>
<code class="formula">kWh al año = kWh de la etiqueta × (1 + aumento por grado × (temperatura − 24))</code>
<h2>Ejemplo</h2>
<p>Un arcón con 230 kWh/año en la etiqueta, en un garaje a 28 °C de media: 230 × (1 + 0,04 × 4) = <strong>266,8 kWh al año</strong>, unos 40 € a 0,15 €/kWh. En un trastero fresco a 18 °C gastaría unos 175 kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: abrir la tapa a menudo, meter comida caliente, la escarcha acumulada o tener el aparato pegado a la pared o al sol hacen que gaste más. Comprueba también la clase climática de la etiqueta (SN, N, ST o T): un aparato de clase N o SN puede no funcionar bien en un garaje muy caluroso o muy frío.</p>
""",
        "faq": [
            ("¿Cuánto gasta un arcón congelador al año?", "Uno moderno de 200 a 300 litros gasta entre 150 y 300 kWh al año según la etiqueta: de 22 a 45 € a 0,15 €/kWh. Uno viejo puede gastar el doble."),
            ("¿Gasta más un congelador en el garaje?", "En verano sí, porque el compresor trabaja más con calor. En invierno, en un garaje frío gasta menos, pero si baja de la temperatura mínima de su clase climática puede funcionar mal."),
            ("¿Gasta menos un arcón que un congelador vertical?", "Suele gastar algo menos, porque al abrir la tapa el aire frío, que pesa más, se queda dentro."),
        ],
        "relacionadas": ["ahorro-cambiar-frigorifico", "consumo-electrodomesticos", "precio-hora-luz", "consumo-aparatos-en-espera"],
    },
    {
        "slug": "velocidad-corte-rpm",
        "titulo": "Calculadora de revoluciones (rpm) según la velocidad de corte",
        "titulo_seo": "Revoluciones del taladro, la fresadora o el torno según la velocidad de corte y el diámetro",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula las revoluciones por minuto del taladro, la fresa o el torno a partir de la velocidad de corte y el diámetro, y el avance en mm/min.",
        "palabras": ["velocidad de corte rpm", "calcular revoluciones taladro", "rpm segun diametro broca", "formula velocidad de corte", "rpm torno fresadora", "avance mm/min"],
        "intro": "Elige si quieres sacar las revoluciones o la velocidad de corte. Pon el diámetro de la broca, la fresa o la pieza (en el torno) y, si quieres el avance, cuántos milímetros avanza por vuelta.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "rpm", "opciones": [("rpm", "Las revoluciones (rpm)"), ("vc", "La velocidad de corte (m/min)")]},
            {"id": "vc", "etiqueta": "Velocidad de corte", "valor": 25, "paso": "any", "min": 0, "unidad": "m/min",
             "segun": {"modo": {"rpm": "Velocidad de corte", "vc": None}}},
            {"id": "n", "etiqueta": "Revoluciones por minuto", "valor": 800, "paso": "any", "min": 0, "unidad": "rpm",
             "segun": {"modo": {"rpm": None, "vc": "Revoluciones por minuto"}}},
            {"id": "d", "etiqueta": "Diámetro de la herramienta o de la pieza", "valor": 10, "paso": "any", "min": 0, "unidad": "mm", "ayuda": "En el taladro y la fresadora, el de la broca o la fresa; en el torno, el de la pieza."},
            {"id": "f", "etiqueta": "Avance por vuelta (opcional)", "valor": 0.1, "paso": "any", "min": 0, "unidad": "mm/vuelta", "ayuda": "En una fresa, multiplica el avance por diente por el número de dientes."},
        ],
        "calculo": r"""
if (!(v.d > 0)) return "Pon el diámetro en milímetros.";
var n, vc;
if (v.modo === "vc") { if (!(v.n > 0)) return "Pon las revoluciones por minuto."; n = v.n; vc = Math.PI * v.d * n / 1000; } else { if (!(v.vc > 0)) return "Pon la velocidad de corte."; vc = v.vc; n = vc * 1000 / (Math.PI * v.d); }
var r = v.modo === "vc" ? [["Velocidad de corte (m/min)", vc, "num"], ["Revoluciones por minuto", n, "num"]] : [["Revoluciones por minuto", n, "num"], ["Velocidad de corte (m/min)", vc, "num"]];
r.push(["Velocidad en el filo (m/s)", vc / 60, "num"]);
if (v.f > 0) r.push(["Avance (mm/min)", n * v.f, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La velocidad de corte es lo rápido que pasa el filo por el material, en metros por minuto. En cada vuelta el filo recorre la circunferencia, π × diámetro:</p>
<code class="formula">rpm = velocidad de corte × 1.000 ÷ (π × diámetro en mm)<br>velocidad de corte = π × diámetro × rpm ÷ 1.000<br>avance (mm/min) = rpm × avance por vuelta</code>
<h2>Ejemplo</h2>
<p>Una broca de 10 mm de acero rápido (HSS) en acero suave, a unos 25 m/min, tiene que girar a 25 × 1.000 ÷ (3,1416 × 10) ≈ <strong>796 rpm</strong>. Con un avance de 0,1 mm por vuelta, avanza unos 80 mm por minuto.</p>
<h2>Cómo interpretarlo</h2>
<p>La velocidad de corte adecuada la da el fabricante de la herramienta según el material de la herramienta y de la pieza. Como orientación, con herramientas de acero rápido se usan velocidades bajas en acero inoxidable y acero duro, algo más altas en acero suave, y bastante más altas en latón, aluminio y plásticos; con metal duro se puede ir varias veces más rápido. Cuanto más gruesa es la broca, menos revoluciones. Si la herramienta se calienta, chirría o se quema, baja las rpm.</p>
""",
        "faq": [
            ("¿Por qué una broca gruesa tiene que girar más despacio?", "Porque con el mismo giro su filo recorre más distancia por vuelta. Para mantener la misma velocidad de corte, las rpm bajan al subir el diámetro."),
            ("¿Qué pasa si voy demasiado rápido?", "La herramienta se calienta, pierde el filo y se puede quemar o romper. Si vas demasiado lento, cortas peor y tardas más, aunque la herramienta sufre menos."),
            ("¿Dónde encuentro la velocidad de corte?", "En el catálogo del fabricante de la broca o la fresa, según el material que vas a mecanizar. Empieza por el valor más bajo que indique."),
        ],
        "relacionadas": ["velocidad-angular-rpm", "relacion-transmision-engranajes", "poleas-polipasto-fuerza", "par-motor-nm-kgm"],
    },
{
        "slug": "dbm-a-milivatios",
        "titulo": "Conversor de dBm a milivatios (y de mW a dBm)",
        "titulo_seo": "dBm a mW y mW a dBm: conversor de potencia de wifi y radio",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Pasa una potencia de dBm a milivatios y vatios, o de milivatios a dBm. Útil para la potencia de un router wifi, una antena o la señal que recibe el móvil.",
        "palabras": ["dbm a mw", "mw a dbm", "dbm a vatios", "convertir dbm", "potencia wifi dbm", "que es un dbm", "dbw a dbm"],
        "intro": "Elige en qué unidad tienes la potencia y escribe el valor. Los dBm pueden ser negativos: la señal que recibe un móvil o un ordenador suele estar entre −30 y −90 dBm.",
        "campos": [
            {"id": "u", "etiqueta": "Tengo la potencia en", "tipo": "opciones", "valor": "dbm", "opciones": [("dbm", "dBm"), ("mw", "milivatios (mW)"), ("w", "vatios (W)"), ("dbw", "dBW")]},
            {"id": "x", "etiqueta": "Potencia", "valor": 20, "paso": "any"},
        ],
        "calculo": r"""
var x = +v.x, mw;
if (!isFinite(x)) return "Escribe la potencia.";
if (v.u === "dbm") mw = Math.pow(10, x / 10);
else if (v.u === "dbw") mw = Math.pow(10, (x + 30) / 10);
else { if (!(x > 0)) return "En milivatios o vatios la potencia tiene que ser mayor que cero."; mw = v.u === "w" ? x * 1000 : x; }
var dbm = 10 * Math.log10(mw);
var f = function (y) { if (y >= 0.01 && y < 1e7) return y.toLocaleString("es-ES", {maximumSignificantDigits: 4}); var e = Math.floor(Math.log10(y)), b = y / Math.pow(10, e); return b.toLocaleString("es-ES", {maximumSignificantDigits: 4}) + " × 10^" + e; };
return [["Potencia en dBm", dbm, "num"], ["Potencia en milivatios (mW)", f(mw), "texto"], ["Potencia en vatios (W)", f(mw / 1000), "texto"], ["Potencia en dBW", dbm - 30, "num"]];
""",
        "explicacion": """
<h2>Qué es un dBm</h2>
<p>El dBm expresa una potencia en decibelios respecto a 1 milivatio. Es una escala logarítmica: cada 10 dBm más, la potencia se multiplica por 10, y cada 3 dBm, casi por 2.</p>
<code class="formula">P (mW) = 10<sup>dBm ÷ 10</sup><br>dBm = 10 · log₁₀(P en mW)<br>dBW = dBm − 30</code>
<h2>Ejemplo</h2>
<p>20 dBm son 10<sup>2</sup> = <strong>100 mW</strong>, 0,1 W. 0 dBm es 1 mW, 30 dBm es 1 W y −70 dBm son 0,0000001 mW (10⁻⁷ mW), una señal wifi débil pero todavía usable.</p>
<h2>Cómo interpretarlo</h2>
<p>Las potencias de emisión se dan en valores positivos (un router wifi suele emitir entre 15 y 23 dBm) y las de recepción en negativos. Una señal wifi de −30 a −50 dBm es excelente, de −50 a −67 dBm es buena para vídeo y llamadas, hacia −70 dBm empieza a fallar y por debajo de −80 dBm apenas conecta. Al trabajar en dBm, las ganancias y las pérdidas de un enlace se suman y se restan, en lugar de multiplicarse.</p>
""",
        "faq": [
            ("¿Cuántos mW son 20 dBm?", "100 mW. Y 23 dBm son unos 200 mW, 17 dBm unos 50 mW."),
            ("¿Por qué la señal del móvil sale en negativo?", "Porque es muchísimo menor que 1 mW. −90 dBm son una milmillonésima de milivatio: el número negativo indica cuántas veces más pequeña es que 1 mW."),
            ("¿Qué diferencia hay entre dB y dBm?", "El dB solo compara dos potencias (una ganancia o una pérdida). El dBm es una potencia concreta, porque se compara siempre con 1 mW."),
        ],
        "relacionadas": ["alcance-wifi-paredes", "balance-perdidas-fibra-optica", "velocidad-wifi-real-estandar"],
    },
    {
        "slug": "gb-a-gib-capacidad-real-disco",
        "titulo": "Capacidad real de un disco: GB frente a GiB",
        "titulo_seo": "Por qué un disco de 1 TB marca 931 GB: conversor de GB a GiB y de TB a TiB",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto marcará en el ordenador un disco, un pendrive o una tarjeta según la capacidad anunciada, pasando de GB y TB decimales a GiB y TiB.",
        "palabras": ["gb a gib", "1 tb cuantos gb reales", "capacidad real disco duro", "por que mi disco tiene menos capacidad", "tb a tib", "gibibyte", "931 gb"],
        "intro": "Pon la capacidad que anuncia el fabricante (en GB o TB, potencias de 1.000) para ver lo que marcará el sistema (en potencias de 1.024), o al revés.",
        "campos": [
            {"id": "dir", "etiqueta": "Qué tengo", "tipo": "opciones", "valor": "dec", "opciones": [("dec", "La capacidad anunciada (GB, TB)"), ("bin", "Lo que marca el ordenador (GiB, TiB)")]},
            {"id": "x", "etiqueta": "Capacidad", "valor": 1, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "t", "opciones": [("m", "MB / MiB"), ("g", "GB / GiB"), ("t", "TB / TiB")]},
        ],
        "calculo": r"""
var x = +v.x, e = {m: 2, g: 3, t: 4}[v.u];
if (!(x > 0)) return "Pon la capacidad.";
var bytes = v.dir === "dec" ? x * Math.pow(1000, e) : x * Math.pow(1024, e);
var res = [["Bytes", Math.round(bytes).toLocaleString("es-ES"), "texto"]];
if (v.dir === "dec") {
  res.push(["En el ordenador (GiB, que Windows llama GB)", bytes / Math.pow(1024, 3), "num"]);
  res.push(["En el ordenador (TiB)", bytes / Math.pow(1024, 4), "num"]);
  res.push(["En el ordenador (MiB)", bytes / Math.pow(1024, 2), "num"]);
} else {
  res.push(["Capacidad anunciada (GB)", bytes / 1e9, "num"]);
  res.push(["Capacidad anunciada (TB)", bytes / 1e12, "num"]);
  res.push(["Capacidad anunciada (MB)", bytes / 1e6, "num"]);
}
res.push(["Diferencia entre las dos cifras", (1 - Math.pow(1000 / 1024, e)) * 100, "pct"]);
return res;
""",
        "explicacion": """
<h2>Dos formas de contar</h2>
<p>Los fabricantes de discos, pendrives y tarjetas usan el sistema internacional: 1 GB son 1.000.000.000 bytes y 1 TB, un billón. Windows y muchos programas cuentan en potencias de 1.024: lo que muestran como «GB» son en realidad gibibytes (GiB).</p>
<code class="formula">1 GB = 1.000³ bytes &nbsp;·&nbsp; 1 GiB = 1.024³ = 1.073.741.824 bytes<br>GiB = GB × 1.000³ ÷ 1.024³ = GB × 0,9313</code>
<h2>Ejemplo</h2>
<p>Un disco de 1 TB tiene 1.000.000.000.000 bytes. Dividido entre 1.024³, son <strong>931,32 GiB</strong>, que Windows enseña como «931 GB». Nadie se ha quedado con 69 GB: es la misma cantidad contada con otra unidad.</p>
<h2>Cómo interpretarlo</h2>
<p>La diferencia crece con el tamaño de la unidad: un 4,6 % en MB, un 6,9 % en GB y un 9,1 % en TB. Además, el sistema, la partición de recuperación y el formato ocupan algo de espacio, así que lo que queda libre es todavía un poco menos. macOS, desde 2009, cuenta en potencias de 1.000 y muestra la misma cifra que el fabricante.</p>
""",
        "faq": [
            ("¿Por qué mi disco de 1 TB marca 931 GB?", "Porque el fabricante cuenta 1 TB como un billón de bytes y Windows divide entre 1.024 en lugar de entre 1.000. Son 931 GiB, que Windows escribe «GB»."),
            ("¿Cuántos GB reales tiene un pendrive de 64 GB?", "Unos 59,6 GiB, que es lo que verás en Windows, menos el pequeño espacio que ocupa el formato."),
            ("¿Qué es un GiB?", "Un gibibyte: 1.024 × 1.024 × 1.024 bytes. El prefijo «gibi» lo creó la Comisión Electrotécnica Internacional para distinguirlo del gigabyte decimal."),
        ],
        "relacionadas": ["megabits-a-megabytes", "coste-por-tb-disco", "raid-capacidad", "vida-util-ssd"],
    },
    {
        "slug": "perdida-senal-espacio-libre",
        "titulo": "Pérdida de señal en el espacio libre (wifi y radio)",
        "titulo_seo": "Pérdida de trayecto en el espacio libre (FSPL): señal de wifi o radio según la distancia",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos decibelios pierde una señal de wifi o radio con la distancia y la frecuencia, y la potencia que llega al receptor sin obstáculos.",
        "palabras": ["perdida espacio libre", "fspl", "atenuacion señal distancia", "perdida señal wifi distancia", "balance de enlace radio", "señal recibida dbm"],
        "intro": "Pon la distancia y la frecuencia. Si sabes la potencia del emisor y la ganancia de las antenas, verás la señal que llega. El cálculo supone visión directa, sin paredes ni obstáculos.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia", "valor": 10, "paso": "any", "min": 0},
            {"id": "ud", "etiqueta": "Unidad de la distancia", "tipo": "opciones", "valor": "m", "opciones": [("m", "metros"), ("km", "kilómetros")]},
            {"id": "f", "etiqueta": "Frecuencia", "valor": 2.4, "paso": "any", "min": 0},
            {"id": "uf", "etiqueta": "Unidad de la frecuencia", "tipo": "opciones", "valor": "ghz", "opciones": [("ghz", "GHz"), ("mhz", "MHz")]},
            {"id": "pt", "etiqueta": "Potencia del emisor", "valor": 20, "paso": "any", "unidad": "dBm"},
            {"id": "gt", "etiqueta": "Ganancia de la antena del emisor", "valor": 2, "paso": "any", "unidad": "dBi"},
            {"id": "gr", "etiqueta": "Ganancia de la antena del receptor", "valor": 2, "paso": "any", "unidad": "dBi"},
        ],
        "calculo": r"""
var d = +v.d * (v.ud === "km" ? 1000 : 1), f = +v.f * (v.uf === "ghz" ? 1e9 : 1e6);
if (!(d > 0)) return "Pon la distancia.";
if (!(f > 0)) return "Pon la frecuencia.";
var L = 20 * Math.log10(d) + 20 * Math.log10(f) - 147.55;
var res = [["Pérdida en el espacio libre (dB)", L, "num"], ["Longitud de onda (cm)", 299792458 / f * 100, "num"]];
var pt = +v.pt, gt = +v.gt || 0, gr = +v.gr || 0;
if (isFinite(pt)) {
  var pr = pt + gt + gr - L, q;
  if (pr > -50) q = "Excelente"; else if (pr > -67) q = "Buena (vídeo y llamadas sin problema)"; else if (pr > -70) q = "Aceptable"; else if (pr > -80) q = "Débil: conexión inestable"; else q = "Muy débil: casi no conecta";
  res.push(["Señal recibida sin obstáculos (dBm)", pr, "num"]);
  res.push(["Calidad para wifi", q, "texto"]);
}
return res;
""",
        "explicacion": """
<h2>La fórmula de Friis</h2>
<p>Una onda de radio se reparte sobre una esfera cada vez mayor, así que la potencia que recoge una antena baja con el cuadrado de la distancia. Expresada en decibelios, la pérdida en el espacio libre (FSPL) es:</p>
<code class="formula">FSPL (dB) = 20 · log₁₀(d en m) + 20 · log₁₀(f en Hz) − 147,55<br>señal recibida (dBm) = potencia emitida + ganancia de las antenas − FSPL</code>
<h2>Ejemplo</h2>
<p>A 10 metros y 2,4 GHz la pérdida es de 20 + 187,6 − 147,55 = <strong>60 dB</strong>. Con un router de 20 dBm y antenas de 2 dBi en los dos lados llegan 20 + 2 + 2 − 60 = −36 dBm, una señal excelente.</p>
<h2>Cómo interpretarlo</h2>
<p>Cada vez que se dobla la distancia se pierden 6 dB, y a 5 GHz se pierden unos 6,4 dB más que a 2,4 GHz a la misma distancia. Es el mejor caso posible: dentro de casa, cada pared puede restar entre 3 y 15 dB, y el cuerpo humano, los muebles y los reflejos también cuentan. Para estimar el alcance en casa, usa la calculadora de alcance del wifi con paredes.</p>
""",
        "faq": [
            ("¿Cuánto se pierde al doblar la distancia?", "Unos 6 dB, que es la cuarta parte de la potencia."),
            ("¿Por qué el wifi de 5 GHz llega menos lejos?", "Por dos motivos: con la misma antena, la pérdida en el espacio libre es mayor a más frecuencia, y además las paredes atenúan más la señal de 5 GHz."),
            ("¿Qué señal wifi necesito?", "Para navegar basta con unos −70 dBm; para vídeo en directo y videollamadas conviene −67 dBm o más, y para la máxima velocidad, más de −50 dBm."),
        ],
        "relacionadas": ["dbm-a-milivatios", "alcance-wifi-paredes", "velocidad-wifi-real-estandar", "frecuencia-longitud-onda"],
    },
    {
        "slug": "longitud-antena-dipolo",
        "titulo": "Longitud de una antena dipolo o de cuarto de onda",
        "titulo_seo": "Longitud de una antena dipolo de media onda o de cuarto de onda según la frecuencia",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto debe medir una antena dipolo de media onda, una de cuarto de onda o una de 5/8 según la frecuencia, con el factor de velocidad del hilo.",
        "palabras": ["longitud antena dipolo", "calcular antena cuarto de onda", "antena media onda", "medida antena frecuencia", "antena 433 mhz longitud", "antena radioaficionado calculo"],
        "intro": "Pon la frecuencia a la que vas a emitir o recibir. El factor de velocidad corrige que en un hilo real la onda va algo más despacio que en el vacío: 0,95 es un valor típico para un hilo fino.",
        "campos": [
            {"id": "f", "etiqueta": "Frecuencia", "valor": 144, "paso": "any", "min": 0, "unidad": "MHz"},
            {"id": "k", "etiqueta": "Factor de velocidad", "valor": 0.95, "paso": "any", "min": 0.5, "max": 1},
        ],
        "calculo": r"""
var f = +v.f, k = +v.k;
if (!(f > 0)) return "Pon la frecuencia en MHz.";
if (!(k > 0 && k <= 1)) return "El factor de velocidad tiene que estar entre 0 y 1 (0,95 es lo normal).";
var l = 299.792458 / f, cm = function (x) { return x * 100; };
return [["Dipolo de media onda: largo total (cm)", cm(l / 2 * k), "num"], ["Cada brazo del dipolo (cm)", cm(l / 4 * k), "num"],
        ["Antena de cuarto de onda (cm)", cm(l / 4 * k), "num"], ["Antena de 5/8 de onda (cm)", cm(l * 5 / 8 * k), "num"],
        ["Longitud de onda en el vacío (cm)", cm(l), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La longitud de onda es la velocidad de la luz entre la frecuencia. Un dipolo resuena cuando mide media longitud de onda, y una antena vertical con plano de tierra, un cuarto. En un conductor real la onda va algo más despacio, por eso se multiplica por el factor de velocidad:</p>
<code class="formula">λ (m) = 299,79 ÷ f (MHz)<br>dipolo = λ ÷ 2 × k &nbsp;·&nbsp; cuarto de onda = λ ÷ 4 × k &nbsp;·&nbsp; 5/8 = λ × 5 ÷ 8 × k</code>
<h2>Ejemplo</h2>
<p>A 144 MHz, la longitud de onda es de 2,08 m. Un dipolo de media onda con k = 0,95 mide 2,08 ÷ 2 × 0,95 = <strong>98,9 cm</strong> en total, unos 49,5 cm por brazo. Es la conocida regla de 142,5 ÷ f para el dipolo en metros.</p>
<h2>Cómo interpretarlo</h2>
<p>Corta siempre la antena algo más larga y recórtala poco a poco midiendo la relación de ondas estacionarias (ROE): la altura, los objetos cercanos y el grosor del hilo cambian un poco el punto de resonancia. Un hilo más grueso necesita un factor algo menor. La antena de 5/8 necesita una bobina de adaptación en la base.</p>
""",
        "faq": [
            ("¿Cuánto mide una antena de 433 MHz?", "Una de cuarto de onda mide unos 16,4 cm con factor 0,95 (17,3 cm en el vacío). Es la que se usa en muchos mandos y módulos de radio."),
            ("¿Qué es el factor de velocidad?", "La fracción de la velocidad de la luz a la que viaja la onda por el conductor. En un hilo fino al aire es de 0,95 a 0,98; en un cable coaxial, de 0,66 a 0,85."),
            ("¿Para wifi también sirve?", "Sí: a 2,4 GHz un cuarto de onda mide unos 3 cm. Pero en esas frecuencias las medidas son tan pequeñas que conviene usar antenas fabricadas."),
        ],
        "relacionadas": ["frecuencia-longitud-onda", "perdida-senal-espacio-libre", "dbm-a-milivatios"],
    },
    {
        "slug": "capacidad-shannon-relacion-senal-ruido",
        "titulo": "Velocidad máxima de un canal según la relación señal/ruido",
        "titulo_seo": "Capacidad de Shannon: velocidad máxima de un canal según el ancho de banda y la relación señal/ruido",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la velocidad máxima teórica de un canal de wifi, 4G o cable según el ancho de banda y la relación señal/ruido (SNR), con el teorema de Shannon.",
        "palabras": ["capacidad de shannon", "relacion señal ruido", "snr db", "velocidad maxima canal", "shannon hartley", "snr wifi velocidad"],
        "intro": "Pon el ancho de banda del canal y la relación señal/ruido en dB. Si no la conoces, elige la otra opción y pon la señal y el ruido en dBm, que es lo que muestran muchos routers y programas de wifi.",
        "campos": [
            {"id": "b", "etiqueta": "Ancho de banda del canal", "valor": 20, "paso": "any", "min": 0, "unidad": "MHz"},
            {"id": "modo", "etiqueta": "Cómo pongo la señal", "tipo": "opciones", "valor": "snr", "opciones": [("snr", "Relación señal/ruido en dB"), ("dbm", "Señal y ruido en dBm")]},
            {"id": "snr", "etiqueta": "Relación señal/ruido (SNR)", "valor": 25, "paso": "any", "unidad": "dB", "segun": {"modo": {"snr": "Relación señal/ruido (SNR)", "dbm": "Señal recibida (dBm)"}}},
            {"id": "ru", "etiqueta": "Ruido de fondo", "valor": -90, "paso": "any", "unidad": "dBm", "segun": {"modo": {"snr": None, "dbm": "Ruido de fondo"}}},
        ],
        "calculo": r"""
var B = +v.b * 1e6, snrdb = v.modo === "dbm" ? (+v.snr) - (+v.ru) : +v.snr;
if (!(B > 0)) return "Pon el ancho de banda del canal en MHz.";
if (!isFinite(snrdb)) return "Pon la relación señal/ruido.";
var snr = Math.pow(10, snrdb / 10), C = B * Math.log2(1 + snr);
return [["Velocidad máxima teórica (Mbit/s)", C / 1e6, "num"], ["Bits por hercio (bit/s/Hz)", Math.log2(1 + snr), "num"],
        ["Relación señal/ruido (dB)", snrdb, "num"], ["Relación señal/ruido (veces)", snr, "num"]];
""",
        "explicacion": """
<h2>El teorema de Shannon-Hartley</h2>
<p>Ningún sistema puede mandar datos sin errores más deprisa que la capacidad del canal, que depende del ancho de banda B y de cuánto más fuerte es la señal que el ruido:</p>
<code class="formula">C = B · log₂(1 + S/N)<br>S/N (veces) = 10<sup>SNR en dB ÷ 10</sup> &nbsp;·&nbsp; SNR (dB) = señal (dBm) − ruido (dBm)</code>
<h2>Ejemplo</h2>
<p>Un canal wifi de 20 MHz con 25 dB de relación señal/ruido (316 veces): C = 20 × log₂(317) = 20 × 8,31 = <strong>166 Mbit/s</strong> como máximo teórico.</p>
<h2>Cómo interpretarlo</h2>
<p>Es un límite que ningún equipo alcanza: los sistemas reales se quedan por debajo por la codificación, las cabeceras y las retransmisiones, y el wifi además reparte el tiempo entre todos los aparatos. Doblar el ancho de banda dobla la capacidad; en cambio, mejorar la señal rinde cada vez menos: cada 3 dB más de SNR solo añaden 1 bit por hercio cuando la señal ya es buena. Con varias antenas (MIMO) se pueden mandar varios flujos a la vez y superar este límite por antena.</p>
""",
        "faq": [
            ("¿Qué relación señal/ruido es buena en wifi?", "Por encima de 25 dB es buena y por encima de 40 dB, excelente. Por debajo de 15 dB la conexión será lenta e inestable."),
            ("¿Por qué mi wifi no llega a la velocidad que sale?", "Porque es un máximo teórico. En la práctica se pierde por la codificación de errores, los protocolos y los demás aparatos que comparten el canal."),
            ("¿Qué pasa si el ruido es más fuerte que la señal?", "La SNR sale negativa, pero aún se pueden mandar datos, muy despacio. Es lo que hace el GPS, que recibe señales por debajo del ruido."),
        ],
        "relacionadas": ["perdida-senal-espacio-libre", "dbm-a-milivatios", "velocidad-wifi-real-estandar", "megabits-a-megabytes"],
    },
    {
        "slug": "ancho-banda-memoria-ram",
        "titulo": "Ancho de banda de la memoria RAM o de la tarjeta gráfica",
        "titulo_seo": "Calculadora de ancho de banda de memoria: RAM DDR4, DDR5 y GDDR de la gráfica en GB/s",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula el ancho de banda teórico en GB/s de la memoria RAM DDR4 o DDR5 según los MT/s y los canales, o de la VRAM de una gráfica según los Gbps y el bus.",
        "palabras": ["ancho de banda memoria ram", "ancho de banda ddr5", "gb/s memoria", "ancho de banda vram", "bus de memoria grafica", "mt/s a gb/s", "dual channel ancho de banda"],
        "intro": "Elige si es la RAM del ordenador o la memoria de una tarjeta gráfica. En la RAM, pon el número que acompaña a DDR (por ejemplo DDR5-6000) y los canales; en la gráfica, la velocidad por pin en Gbps y el ancho del bus.",
        "campos": [
            {"id": "tipo", "etiqueta": "Memoria", "tipo": "opciones", "valor": "ram", "opciones": [("ram", "RAM del ordenador (DDR4, DDR5)"), ("gpu", "Memoria de la tarjeta gráfica (GDDR, HBM)")]},
            {"id": "vel", "etiqueta": "Velocidad (MT/s, el número de DDR5-6000)", "valor": 6000, "paso": "any", "min": 0, "segun": {"tipo": {"ram": "Velocidad (MT/s, el número de DDR5-6000)", "gpu": "Velocidad efectiva por pin (Gbps)"}}},
            {"id": "can", "etiqueta": "Canales de memoria", "tipo": "opciones", "valor": "2", "opciones": [("1", "1 canal (un módulo)"), ("2", "2 canales (dual channel)"), ("4", "4 canales"), ("8", "8 canales (servidor)")], "segun": {"tipo": {"gpu": None}}},
            {"id": "bus", "etiqueta": "Ancho del bus de memoria", "valor": 256, "paso": 1, "min": 0, "unidad": "bits", "segun": {"tipo": {"ram": None}}},
        ],
        "calculo": r"""
var vel = +v.vel, gbs;
if (!(vel > 0)) return "Pon la velocidad de la memoria.";
if (v.tipo === "ram") {
  var can = +v.can || 1;
  gbs = vel * 64 / 8 * can / 1000;
  return [["Ancho de banda total (GB/s)", gbs, "num"], ["Por canal (GB/s)", vel * 8 / 1000, "num"], ["Ancho total del bus (bits)", 64 * can, "int"],
          ["Datos que se mueven en un fotograma a 60 FPS (GB)", gbs / 60, "num"]];
}
var bus = +v.bus;
if (!(bus > 0)) return "Pon el ancho del bus en bits (128, 192, 256, 384…).";
gbs = vel * bus / 8;
return [["Ancho de banda total (GB/s)", gbs, "num"], ["Ancho de banda (TB/s)", gbs / 1000, "num"], ["Datos que se mueven en un fotograma a 60 FPS (GB)", gbs / 60, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ancho de banda es cuántos datos puede mover la memoria por segundo: las transferencias por segundo por los bits que viajan en cada una, divididos entre 8 para pasar a bytes.</p>
<code class="formula">RAM: GB/s = MT/s × 64 bits × canales ÷ 8 ÷ 1.000<br>gráfica: GB/s = Gbps por pin × bits del bus ÷ 8</code>
<p>Cada canal de RAM DDR4 o DDR5 tiene 64 bits (en DDR5 son dos subcanales de 32). El número del nombre, como DDR5-6000, son megatransferencias por segundo, aunque a menudo se escriba «MHz». En las gráficas, el fabricante da la velocidad efectiva por pin (por ejemplo 21 Gbps en GDDR6X) y el ancho del bus.</p>
<h2>Ejemplo</h2>
<p>Dos módulos DDR5-6000 en dual channel: 6.000 × 64 × 2 ÷ 8 ÷ 1.000 = <strong>96 GB/s</strong>. Una gráfica con GDDR6 a 14 Gbps y bus de 256 bits: 14 × 256 ÷ 8 = 448 GB/s.</p>
<h2>Cómo interpretarlo</h2>
<p>Es un máximo teórico: en la práctica se consigue entre un 70 % y un 90 %. Poner los módulos en dual channel duplica el ancho de banda respecto a uno solo, y eso se nota en los gráficos integrados y en algunos juegos. En los modelos de IA que se ejecutan en local, el ancho de banda marca cuántos tokens por segundo salen.</p>
""",
        "faq": [
            ("¿MT/s y MHz es lo mismo en la RAM?", "No exactamente. La DDR hace dos transferencias por ciclo de reloj, así que DDR4-3200 funciona a 1.600 MHz reales y 3.200 MT/s. El número comercial son las MT/s."),
            ("¿Cuánto ancho de banda tiene la DDR4-3200 en dual channel?", "51,2 GB/s: 3.200 × 64 × 2 ÷ 8 ÷ 1.000."),
            ("¿Cuatro módulos son cuatro canales?", "No en un ordenador normal: la mayoría de placas tienen dos canales con dos ranuras cada uno. Con cuatro módulos sigues en dual channel."),
        ],
        "relacionadas": ["megabits-a-megabytes", "fps-a-milisegundos", "fuente-alimentacion-pc", "memoria-vram-modelo-ia"],
    },
    {
        "slug": "memoria-vram-modelo-ia",
        "titulo": "Memoria de vídeo (VRAM) que necesita un modelo de IA",
        "titulo_seo": "VRAM para un modelo de IA: cuánta memoria necesita un LLM según los parámetros y la cuantización",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánta memoria de la gráfica (VRAM) necesita un modelo de IA o LLM según los miles de millones de parámetros y la precisión: FP16, 8 bits o 4 bits.",
        "palabras": ["vram modelo ia", "cuanta vram necesita un llm", "memoria modelo 7b", "cuantizacion 4 bits memoria", "vram llama local", "gpu para ia local", "memoria entrenar modelo"],
        "intro": "Pon el tamaño del modelo en miles de millones de parámetros (el número de «7B», «70B»…), la precisión con la que lo vas a cargar y la memoria de tu tarjeta para saber si cabe.",
        "campos": [
            {"id": "p", "etiqueta": "Parámetros del modelo (miles de millones)", "valor": 8, "paso": "any", "min": 0, "unidad": "B"},
            {"id": "uso", "etiqueta": "Para qué", "tipo": "opciones", "valor": "inf", "opciones": [("inf", "Usarlo (inferencia)"), ("ent", "Entrenarlo completo (Adam, precisión mixta)")]},
            {"id": "q", "etiqueta": "Precisión de los pesos", "tipo": "opciones", "valor": "4", "opciones": [("32", "FP32 (4 bytes)"), ("16", "FP16 o BF16 (2 bytes)"), ("8", "8 bits (1 byte)"), ("4", "4 bits (medio byte)")], "segun": {"uso": {"ent": None}}},
            {"id": "ex", "etiqueta": "Margen para contexto y sistema", "valor": 20, "paso": "any", "min": 0, "unidad": "%", "ayuda": "Para el caché de contexto y el propio programa. Con contextos muy largos, súbelo."},
            {"id": "vr", "etiqueta": "Memoria de tu tarjeta gráfica", "valor": 12, "paso": "any", "min": 0, "unidad": "GB"},
        ],
        "calculo": r"""
var p = +v.p, ex = (+v.ex || 0) / 100, vr = +v.vr || 0;
if (!(p > 0)) return "Pon cuántos miles de millones de parámetros tiene el modelo.";
var bytes = v.uso === "ent" ? 16 : (+v.q) / 8;
var pesos = p * bytes, total = pesos * (1 + ex);
var res = [["Memoria necesaria (GB)", total, "num"], ["Solo los pesos del modelo (GB)", pesos, "num"], ["Bytes por parámetro", bytes, "num"]];
if (vr > 0) {
  res.push(["¿Cabe en tu tarjeta?", total <= vr ? "Sí, cabe entero en la gráfica" : "No cabe: haría falta repartirlo con la RAM o usar menos precisión", "texto"]);
  res.push(["Tarjetas como la tuya que harían falta", Math.ceil(total / vr), "int"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada parámetro del modelo ocupa en memoria según la precisión con que se guarda. Se multiplican los parámetros por los bytes de cada uno y se añade un margen para el caché del contexto (el «KV cache») y lo que reserva el programa:</p>
<code class="formula">memoria (GB) = miles de millones de parámetros × bytes por parámetro × (1 + margen)<br>FP32: 4 bytes · FP16/BF16: 2 · 8 bits: 1 · 4 bits: 0,5</code>
<p>Para entrenar un modelo completo con el optimizador Adam y precisión mixta se usa la regla habitual de unos 16 bytes por parámetro (pesos, gradientes y estados del optimizador), sin contar las activaciones, que dependen del tamaño del lote.</p>
<h2>Ejemplo</h2>
<p>Un modelo de 8B cuantizado a 4 bits ocupa 8 × 0,5 = 4 GB de pesos; con un 20 % de margen, unos <strong>4,8 GB</strong>, así que cabe en una gráfica de 8 o 12 GB. El mismo modelo en FP16 pide 8 × 2 × 1,2 = 19,2 GB. Uno de 70B a 4 bits necesita unos 42 GB.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: los formatos de 4 bits reales suelen ocupar algo más (entre 4,5 y 5 bits por peso) y un contexto muy largo puede necesitar varios GB extra. Si el modelo no cabe, los programas pueden repartir capas entre la gráfica y la RAM, pero va mucho más lento. La cuantización a 8 bits casi no pierde calidad; la de 4 bits pierde un poco.</p>
""",
        "faq": [
            ("¿Cuánta VRAM necesita un modelo de 7B?", "Unos 4 a 5 GB cuantizado a 4 bits, unos 8 a 9 GB a 8 bits y unos 16 a 17 GB en FP16, contando un margen para el contexto."),
            ("¿Qué significa la B de 7B o 70B?", "Miles de millones de parámetros (del inglés billion): 7B son 7.000 millones de pesos."),
            ("¿Puedo usar la RAM del ordenador en vez de la VRAM?", "Sí, pero la velocidad baja mucho porque la RAM tiene bastante menos ancho de banda que la memoria de la gráfica."),
        ],
        "relacionadas": ["precio-por-token-ia", "ancho-banda-memoria-ram", "coste-energia-mineria-gpu", "gb-a-gib-capacidad-real-disco"],
    },
    {
        "slug": "probabilidad-colision-hash-cumpleanos",
        "titulo": "Probabilidad de que dos identificadores o hashes coincidan",
        "titulo_seo": "Probabilidad de colisión de un hash o un UUID (paradoja del cumpleaños)",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la probabilidad de que se repitan dos hashes, UUID o códigos aleatorios según los bits y cuántos generas, con la paradoja del cumpleaños.",
        "palabras": ["probabilidad colision hash", "paradoja del cumpleaños hash", "colision uuid probabilidad", "cuantos ids aleatorios sin repetir", "birthday attack", "colision identificadores aleatorios"],
        "intro": "Elige cuántos bits aleatorios tiene cada identificador (o pon cuántos códigos distintos son posibles) y cuántos vas a generar.",
        "campos": [
            {"id": "b", "etiqueta": "Tipo de identificador", "tipo": "opciones", "valor": "32", "opciones": [("32", "32 bits (CRC32, un entero)"), ("48", "48 bits"), ("64", "64 bits"), ("122", "UUID versión 4 (122 bits aleatorios)"), ("128", "128 bits (MD5)"), ("160", "160 bits (SHA-1)"), ("256", "256 bits (SHA-256)"), ("otro", "Otro: pongo cuántos valores distintos hay")]},
            {"id": "nv", "etiqueta": "Valores distintos posibles", "valor": 1000000, "paso": "any", "min": 1, "ayuda": "Por ejemplo, un código de 6 cifras tiene 1.000.000 de valores; uno de 8 letras y números (36 símbolos), 36⁸ ≈ 2,8 billones.", "segun": {"b": {"32": None, "48": None, "64": None, "122": None, "128": None, "160": None, "256": None, "otro": "Valores distintos posibles"}}},
            {"id": "n", "etiqueta": "Cuántos identificadores generas", "valor": 100000, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var N = v.b === "otro" ? +v.nv : Math.pow(2, +v.b), n = +v.n;
if (!(N >= 1)) return "Pon cuántos valores distintos son posibles.";
if (!(n >= 0)) return "Pon cuántos identificadores vas a generar.";
var x = n * (n - 1) / (2 * N), p = n > N ? 1 : -Math.expm1(-x);
var n50 = Math.sqrt(2 * N * Math.LN2), n1 = Math.sqrt(2 * N * 0.01005);
var res = [["Probabilidad de al menos una coincidencia (%)", p * 100, "pct"],
           ["Coincidencias esperadas", x, "num"],
           ["Identificadores para un 50 % de probabilidad", n50, "num"],
           ["Identificadores para un 1 % de probabilidad", n1, "num"]];
if (p > 0 && p < 0.01) res.splice(1, 0, ["Es decir, 1 entre", 1 / p, "num"]);
return res;
""",
        "explicacion": """
<h2>La paradoja del cumpleaños</h2>
<p>En un grupo de solo 23 personas hay más de un 50 % de probabilidad de que dos cumplan años el mismo día. Con los identificadores aleatorios pasa lo mismo: las coincidencias aparecen mucho antes de agotar los valores posibles, porque lo que cuenta son las parejas que se pueden formar. La aproximación habitual es:</p>
<code class="formula">p ≈ 1 − e<sup>−n(n−1) / (2N)</sup><br>n para un 50 % ≈ 1,177 × √N</code>
<p>N es el número de valores posibles (2 elevado a los bits) y n el número de identificadores generados. Supone que se generan al azar y de forma uniforme, como hace un buen hash o un UUID versión 4.</p>
<h2>Ejemplo</h2>
<p>Con 100.000 identificadores de 32 bits (N ≈ 4.295 millones): n(n−1)/2N = 1,16 y p = 1 − e<sup>−1,16</sup> = <strong>68,8 %</strong>. Basta con unos 77.000 para llegar al 50 %. Con UUID v4, en cambio, harían falta unos 2,7 trillones (2,7 × 10<sup>18</sup>) para un 50 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Duplicar los bits eleva al cuadrado la cantidad que puedes generar con el mismo riesgo. Para identificadores de bases de datos o archivos, 64 bits se quedan cortos a partir de unos cientos de millones; 122 o 128 bits son de sobra para casi cualquier uso. En seguridad, esta paradoja es la base del «ataque de cumpleaños» contra funciones hash débiles.</p>
""",
        "faq": [
            ("¿Pueden repetirse dos UUID?", "En teoría sí, pero es tan improbable que en la práctica no pasa: generando mil millones por segundo durante 85 años habría un 50 % de probabilidad de una sola repetición."),
            ("¿Cuántos códigos de 6 cifras puedo generar sin repetir?", "Con un millón de valores posibles, a partir de unos 1.180 códigos al azar ya hay un 50 % de probabilidad de que alguno se repita."),
            ("¿Por qué se considera inseguro MD5?", "No solo por la paradoja del cumpleaños: se han encontrado métodos para fabricar colisiones a propósito mucho más rápido. Para seguridad se usa SHA-256 o superior."),
        ],
        "relacionadas": ["hash-sha256", "fortaleza-contrasena", "binario-decimal-hexadecimal", "probabilidad-loteria"],
    },
    {
        "slug": "fallo-disco-mtbf-afr",
        "titulo": "Probabilidad de que falle un disco duro según el MTBF o la tasa anual de fallos",
        "titulo_seo": "MTBF a tasa anual de fallos (AFR): probabilidad de que falle un disco o un SSD",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la probabilidad de que falle un disco duro o un SSD en un año, o alguno de varios discos en varios años, según su MTBF o su tasa anual de fallos.",
        "palabras": ["mtbf a afr", "probabilidad fallo disco duro", "tasa anual de fallos", "mtbf disco duro significado", "fiabilidad ssd mtbf", "fallo discos nas raid"],
        "intro": "Pon el MTBF que da el fabricante (en horas) o la tasa anual de fallos en porcentaje, cuántos discos tienes y durante cuántos años quieres saber el riesgo.",
        "campos": [
            {"id": "modo", "etiqueta": "Dato que tengo", "tipo": "opciones", "valor": "mtbf", "opciones": [("mtbf", "MTBF en horas"), ("afr", "Tasa anual de fallos (AFR) en %")]},
            {"id": "x", "etiqueta": "MTBF", "valor": 1000000, "paso": "any", "min": 0, "unidad": "horas", "segun": {"modo": {"mtbf": "MTBF", "afr": "Tasa anual de fallos"}}},
            {"id": "n", "etiqueta": "Número de discos", "valor": 8, "paso": 1, "min": 1},
            {"id": "a", "etiqueta": "Años", "valor": 5, "paso": "any", "min": 0},
            {"id": "h", "etiqueta": "Horas encendido al día", "valor": 24, "paso": "any", "min": 0, "max": 24, "unidad": "h", "segun": {"modo": {"afr": None}}},
        ],
        "calculo": r"""
var x = +v.x, n = Math.round(+v.n), a = +v.a, h = +v.h, afr, mtbf;
if (!(x > 0)) return v.modo === "mtbf" ? "Pon el MTBF en horas." : "Pon la tasa anual de fallos.";
if (!(n >= 1)) return "Pon cuántos discos tienes.";
if (!(a >= 0)) return "Pon cuántos años.";
if (v.modo === "mtbf") {
  if (!(h > 0 && h <= 24)) return "Pon las horas al día que está encendido, de 1 a 24.";
  mtbf = x; afr = -Math.expm1(-h * 365 / x);
} else {
  if (!(x < 100)) return "La tasa anual de fallos tiene que ser menor del 100 %.";
  afr = x / 100; mtbf = -8760 / Math.log(1 - afr);
}
var pa = -Math.expm1(n * a * Math.log(1 - afr));
return [["Probabilidad de que falle al menos uno (%)", pa * 100, "pct"], ["Tasa anual de fallos de cada disco (%)", afr * 100, "pct"],
        ["Fallos esperados en ese tiempo", n * a * afr, "num"], ["Probabilidad de que un disco aguante esos años (%)", Math.pow(1 - afr, a) * 100, "pct"],
        ["MTBF equivalente (horas)", mtbf, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El MTBF (tiempo medio entre fallos) no es la vida del disco: es una medida estadística de muchos discos durante su vida útil. Suponiendo una tasa de fallos constante, se pasa a probabilidad anual así:</p>
<code class="formula">AFR = 1 − e<sup>−horas al año ÷ MTBF</sup><br>probabilidad de que falle alguno = 1 − (1 − AFR)<sup>discos × años</sup></code>
<p>Si el disco está encendido 24 horas, un año son 8.760 horas. Con la tasa anual de fallos (AFR) se calcula directamente.</p>
<h2>Ejemplo</h2>
<p>Un disco con un MTBF de 1.000.000 de horas encendido todo el día tiene una AFR de 1 − e<sup>−0,00876</sup> = 0,87 %. Con 8 discos durante 5 años son 40 «años-disco»: 1 − (1 − 0,0087)<sup>40</sup> = <strong>29,5 %</strong> de probabilidad de que al menos uno falle.</p>
<h2>Cómo interpretarlo</h2>
<p>Las tasas reales suelen ser algo peores que las del fabricante: las estadísticas publicadas de grandes centros de datos rondan entre el 1 % y el 2 % anual en discos duros. Además, los fallos se concentran en los primeros meses y al final de la vida, a partir de 4 o 5 años. Con muchos discos, que falle alguno es casi seguro: por eso se usan RAID y copias de seguridad.</p>
""",
        "faq": [
            ("¿Un MTBF de un millón de horas significa que el disco dura 114 años?", "No. Significa que, en un grupo grande de discos dentro de su vida útil, falla de media uno por cada millón de horas de funcionamiento sumadas. Cada disco dura bastantes menos años."),
            ("¿Qué es la AFR?", "La tasa anual de fallos: el porcentaje de discos que se espera que fallen en un año. Muchos fabricantes la dan junto al MTBF."),
            ("¿Fallan menos los SSD?", "Suelen tener tasas anuales algo menores que los discos duros, pero también fallan, y su desgaste depende de cuántos datos se escriben."),
        ],
        "relacionadas": ["raid-capacidad", "copia-seguridad-tiempo", "coste-por-tb-disco", "uptime-disponibilidad"],
    },
    {
        "slug": "profundidad-de-campo-fotografia",
        "titulo": "Profundidad de campo y distancia hiperfocal",
        "titulo_seo": "Calculadora de profundidad de campo e hiperfocal según la focal, el diafragma y el sensor",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la profundidad de campo de una foto, desde dónde y hasta dónde sale nítida, y la distancia hiperfocal según la focal, el diafragma y el sensor.",
        "palabras": ["profundidad de campo", "calculadora profundidad de campo", "distancia hiperfocal", "hiperfocal calculadora", "dof fotografia", "zona nitida foto diafragma", "circulo de confusion"],
        "intro": "Pon la focal real del objetivo (la que pone en él, sin convertir), el número f del diafragma, la distancia a la que enfocas y el tamaño del sensor de tu cámara.",
        "campos": [
            {"id": "f", "etiqueta": "Distancia focal del objetivo", "valor": 50, "paso": "any", "min": 1, "unidad": "mm"},
            {"id": "n", "etiqueta": "Diafragma (número f)", "valor": 8, "paso": "any", "min": 0.5, "unidad": "f/"},
            {"id": "s", "etiqueta": "Distancia de enfoque al sujeto", "valor": 5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "sen", "etiqueta": "Sensor de la cámara", "tipo": "opciones", "valor": "0.03",
             "opciones": [("0.03", "Fotograma completo (full frame, 36 × 24 mm)"), ("0.02", "APS-C (factor 1,5: Nikon, Sony, Fujifilm)"), ("0.019", "APS-C de Canon (factor 1,6)"), ("0.015", "Micro Cuatro Tercios (factor 2)"), ("0.011", "Sensor de 1 pulgada (factor 2,7)"), ("0.05", "Formato medio 6 × 4,5")]},
        ],
        "calculo": r"""
var f = +v.f, N = +v.n, s = +v.s * 1000, c = +v.sen;
if (!(f > 0) || !(N > 0)) return "Pon la focal y el diafragma.";
if (!(s > f)) return "La distancia de enfoque tiene que ser mayor que la focal.";
var H = f * f / (N * c) + f;
var cerca = s * (H - f) / (H + s - 2 * f);
var m = function (x) { return x / 1000; };
var r = [];
if (s >= H) {
  r.push(["Profundidad de campo", "Infinita: todo sale nítido desde " + m(cerca).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m hasta el infinito", "texto"]);
} else {
  var lejos = s * (H - f) / (H - s);
  r.push(["Profundidad de campo (m)", m(lejos - cerca), "num"]);
  r.push(["Nítido hasta (m)", m(lejos), "num"]);
  r.push(["Zona nítida delante del sujeto (m)", m(s - cerca), "num"]);
  r.push(["Zona nítida detrás del sujeto (m)", m(lejos - s), "num"]);
}
r.splice(1, 0, ["Nítido desde (m)", m(cerca), "num"]);
r.push(["Distancia hiperfocal (m)", m(H), "num"]);
r.push(["Si enfocas a la hiperfocal, nítido desde (m)", m(H) / 2, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La profundidad de campo es la zona de la foto que se ve nítida por delante y por detrás del punto enfocado. Depende de la focal, del diafragma, de la distancia y del círculo de confusión, que es el tamaño máximo que puede tener un punto borroso para que todavía se vea nítido. Cuanto más pequeño es el sensor, más pequeño es el círculo de confusión. Las fórmulas son las de la óptica clásica:</p>
<code class="formula">hiperfocal H = f² ÷ (N · c) + f<br>nítido desde = s · (H − f) ÷ (H + s − 2f)<br>nítido hasta = s · (H − f) ÷ (H − s), o infinito si s ≥ H</code>
<p>con f la focal, N el número f, s la distancia de enfoque y c el círculo de confusión (0,03 mm en fotograma completo).</p>
<h2>Ejemplo</h2>
<p>Con un 50 mm a f/8 en una cámara de fotograma completo, enfocando a 5 m, la hiperfocal es de 10,47 m. La zona nítida va de 3,39 m a 9,53 m: una profundidad de campo de <strong>6,14 m</strong>. Si enfocas a 10,47 m, todo sale nítido desde 5,23 m hasta el infinito.</p>
<h2>Cómo interpretarlo</h2>
<p>Para retratos con el fondo desenfocado, busca poca profundidad de campo: focal larga, diafragma abierto (número f bajo) y sujeto cerca. Para paisajes, enfoca a la distancia hiperfocal con un diafragma cerrado y conseguirás la mayor zona nítida posible. El círculo de confusión es un convenio para una copia de unos 20 × 25 cm vista a unos 25 cm; si vas a ampliar mucho la foto, la zona nítida real es algo menor.</p>
""",
        "faq": [
            ("¿Qué es la distancia hiperfocal?", "Es la distancia de enfoque que da la mayor profundidad de campo posible: si enfocas ahí, todo sale nítido desde la mitad de esa distancia hasta el infinito. Se usa mucho en paisaje y en fotografía de calle."),
            ("¿Pongo la focal equivalente o la real?", "La real, la que pone en el objetivo. El tamaño del sensor ya se tiene en cuenta al elegir el círculo de confusión."),
            ("¿Por qué el móvil saca todo nítido?", "Porque su sensor es muy pequeño y su focal real es muy corta (unos pocos milímetros), así que la profundidad de campo es enorme. El modo retrato desenfoca el fondo por software."),
        ],
        "relacionadas": ["lentes-distancia-focal", "tamano-foto-raw-camara", "tamano-impresion-pixeles", "relacion-de-aspecto"],
    },
    {
        "slug": "exposicion-fotografica-ev",
        "titulo": "Valor de exposición (EV) y combinaciones equivalentes",
        "titulo_seo": "Calculadora de exposición fotográfica: valor EV y combinaciones equivalentes de diafragma, velocidad e ISO",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula el valor de exposición (EV) de una foto a partir del diafragma, la velocidad y el ISO, y las velocidades equivalentes con otros diafragmas.",
        "palabras": ["valor de exposicion", "calculadora ev fotografia", "exposicion equivalente", "triangulo de exposicion", "diafragma velocidad iso", "regla sunny 16", "ev100"],
        "intro": "Pon el diafragma, la velocidad de obturación (por ejemplo 1/125 o 2 para dos segundos) y el ISO de una foto bien expuesta. Verás su EV y qué velocidad necesitas con otros diafragmas o con otro ISO para conseguir la misma exposición.",
        "campos": [
            {"id": "n", "etiqueta": "Diafragma (número f)", "valor": 8, "paso": "any", "min": 0.5, "unidad": "f/"},
            {"id": "t", "etiqueta": "Velocidad de obturación (segundos)", "tipo": "texto", "valor": "1/125", "ejemplo": "Por ejemplo: 1/125, 1/30 o 2"},
            {"id": "iso", "etiqueta": "ISO", "valor": 100, "paso": "any", "min": 1},
            {"id": "iso2", "etiqueta": "ISO para las combinaciones equivalentes", "valor": 100, "paso": "any", "min": 1},
        ],
        "calculo": r"""
var N = +v.n, iso = +v.iso, iso2 = +v.iso2 || iso, s = String(v.t || "").replace(",", ".").replace(/\s|s$/g, ""), t;
if (s.indexOf("/") >= 0) { var p = s.split("/"); t = parseFloat(p[0]) / parseFloat(p[1]); } else t = parseFloat(s);
if (!(N > 0)) return "Pon el número f del diafragma.";
if (!(t > 0) || !isFinite(t)) return "Pon la velocidad en segundos, por ejemplo 1/125 o 2.";
if (!(iso > 0)) return "Pon el ISO.";
var ev = Math.log(N * N / t) / Math.LN2, ev100 = ev - Math.log(iso / 100) / Math.LN2;
var ft = function (x) { return x >= 1 ? x.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " s" : "1/" + Math.round(1 / x) + " s"; };
var r = [["Valor de exposición a ISO 100 (EV100)", ev100, "num"],
         ["Valor de exposición de los ajustes (sin contar el ISO)", ev, "num"]];
var evIso2 = ev100 + Math.log(iso2 / 100) / Math.LN2;
[1.4, 2, 2.8, 4, 5.6, 8, 11, 16, 22].forEach(function (a) { r.push(["f/" + String(a).replace(".", ",") + " a ISO " + iso2, ft(a * a / Math.pow(2, evIso2)), "texto"]); });
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El valor de exposición (EV) resume en un número la combinación de diafragma y velocidad. Cada punto de EV es un paso de luz: subir un EV deja entrar la mitad de luz. Para comparar fotos hechas con distinto ISO se usa el EV a ISO 100 (EV100), que indica cuánta luz había en la escena:</p>
<code class="formula">EV = log<sub>2</sub>(N² ÷ t)<br>EV100 = EV − log<sub>2</sub>(ISO ÷ 100)<br>velocidad equivalente con el diafragma N' = N'² ÷ 2<sup>EV</sup></code>
<p>con N el número f y t la velocidad en segundos.</p>
<h2>Ejemplo</h2>
<p>Una foto a f/8, 1/125 s e ISO 100 tiene un EV de log<sub>2</sub>(64 ÷ 0,008) = <strong>12,97</strong>, que se redondea a 13: la luz de un día nublado claro. La misma exposición se consigue a f/5,6 con 1/255 s (en la cámara, 1/250) o a f/11 con 1/66 s (1/60).</p>
<h2>Cómo interpretarlo</h2>
<p>Como referencia, un día de sol intenso ronda el EV 15 (de ahí la regla «sunny 16»: f/16 con una velocidad de 1 dividido entre el ISO), un interior bien iluminado el EV 7 u 8 y una calle de noche el EV 4 o 5. Al elegir entre combinaciones equivalentes, recuerda que el diafragma cambia la profundidad de campo y la velocidad congela o deja movido el movimiento. Las velocidades de las cámaras van en pasos de un tercio, así que elige la más cercana.</p>
""",
        "faq": [
            ("¿Qué es un paso de exposición?", "Es duplicar o dividir por dos la luz que llega al sensor: pasar de 1/125 a 1/250, de f/8 a f/11 o de ISO 100 a ISO 200 es un paso. Cada paso cambia el EV en un punto."),
            ("¿Qué es la regla sunny 16?", "Es una regla para días de sol sin fotómetro: a f/16, usa una velocidad de 1 dividido entre el ISO. Con ISO 100, f/16 a 1/100 s (o 1/125)."),
            ("¿Por qué un EV más alto significa menos luz en la foto?", "Porque un EV alto corresponde a un diafragma más cerrado o a una velocidad más rápida. Se usa en escenas con mucha luz; con poca luz necesitas EV bajos."),
        ],
        "relacionadas": ["profundidad-de-campo-fotografia", "tamano-foto-raw-camara", "fps-a-milisegundos", "lentes-distancia-focal"],
    },
    {
        "slug": "factor-recorte-sensor-focal",
        "titulo": "Factor de recorte: focal y diafragma equivalentes en full frame",
        "titulo_seo": "Calculadora del factor de recorte del sensor: focal equivalente, diafragma equivalente y ángulo de visión",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula la focal equivalente en full frame de un objetivo en un sensor APS-C, Micro Cuatro Tercios o de móvil, el diafragma equivalente y el ángulo de visión.",
        "palabras": ["factor de recorte", "focal equivalente", "crop factor", "focal equivalente aps-c", "equivalencia full frame", "diafragma equivalente", "angulo de vision objetivo"],
        "intro": "Pon la focal real del objetivo, su diafragma y el sensor de la cámara. Verás a qué focal de una cámara de fotograma completo (35 mm) equivale y con qué diafragma tendrías la misma profundidad de campo.",
        "campos": [
            {"id": "f", "etiqueta": "Focal real del objetivo", "valor": 35, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "n", "etiqueta": "Diafragma (número f)", "valor": 1.8, "paso": "any", "min": 0.5, "unidad": "f/"},
            {"id": "k", "etiqueta": "Sensor de la cámara", "tipo": "opciones", "valor": "1.5",
             "opciones": [("1", "Fotograma completo (factor 1)"), ("1.5", "APS-C (factor 1,5: Nikon, Sony, Fujifilm)"), ("1.6", "APS-C de Canon (factor 1,6)"), ("2", "Micro Cuatro Tercios (factor 2)"), ("2.7", "Sensor de 1 pulgada (factor 2,7)"), ("0.79", "Formato medio 44 × 33 mm (factor 0,79)"), ("otro", "Otro factor")]},
            {"id": "ko", "etiqueta": "Factor de recorte", "valor": 5.6, "paso": "any", "min": 0.1, "segun": {"k": {"1": None, "1.5": None, "1.6": None, "2": None, "2.7": None, "0.79": None, "otro": "Factor de recorte"}}},
        ],
        "calculo": r"""
var f = +v.f, N = +v.n, k = v.k === "otro" ? +v.ko : +v.k;
if (!(f > 0)) return "Pon la focal real del objetivo.";
if (!(N > 0)) return "Pon el diafragma.";
if (!(k > 0)) return "Pon el factor de recorte del sensor.";
var fe = f * k, ang = function (d) { return 2 * Math.atan(d / (2 * f)) * 180 / Math.PI; };
var diag = 43.27 / k, ancho = 36 / k, alto = 24 / k;
return [["Focal equivalente en fotograma completo (mm)", fe, "num"],
        ["Diafragma equivalente para la profundidad de campo", "f/" + (N * k).toLocaleString("es-ES", { maximumFractionDigits: 1 }), "texto"],
        ["Ángulo de visión en diagonal (grados)", ang(diag), "num"],
        ["Ángulo de visión horizontal (grados)", ang(ancho), "num"],
        ["Ángulo de visión vertical (grados)", ang(alto), "num"],
        ["Diagonal del sensor (mm)", diag, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un sensor más pequeño que el fotograma completo (36 × 24 mm) solo recoge la parte central de la imagen del objetivo, como si recortaras la foto. El factor de recorte es cuántas veces es más pequeña su diagonal. Para saber qué encuadre da un objetivo, se multiplica su focal por ese factor. Si quieres la misma profundidad de campo con el mismo encuadre, multiplica también el número f:</p>
<code class="formula">focal equivalente = focal real × factor de recorte<br>diafragma equivalente = número f × factor de recorte<br>ángulo de visión = 2 · arctan(dimensión del sensor ÷ (2 · focal))</code>
<h2>Ejemplo</h2>
<p>Un 35 mm f/1,8 en una cámara APS-C de factor 1,5 encuadra como un <strong>52,5 mm</strong> en fotograma completo, casi un 50 mm normal. Su profundidad de campo es como la de un 52,5 mm a f/2,7. El ángulo de visión en diagonal es de 44,8 grados.</p>
<h2>Cómo interpretarlo</h2>
<p>El factor de recorte no cambia la exposición: f/1,8 deja pasar la misma luz por unidad de superficie en cualquier sensor, así que la velocidad y el ISO son los mismos. Lo que cambia es el encuadre y la profundidad de campo. Por eso los móviles, con sensores muy pequeños, anuncian focales equivalentes de 24 o 26 mm aunque su focal real sea de unos pocos milímetros.</p>
""",
        "faq": [
            ("¿Un objetivo de 50 mm se convierte en un 75 mm en APS-C?", "No cambia su focal, que es una propiedad del objetivo, sino el encuadre: en APS-C ves lo mismo que verías con un 75 mm en una cámara de fotograma completo."),
            ("¿El diafragma equivalente cambia la exposición?", "No. Solo sirve para comparar la profundidad de campo y el desenfoque. Para la exposición, f/1,8 es f/1,8 en cualquier cámara."),
            ("¿Cuál es el factor de recorte de mi móvil?", "Depende del sensor de cada cámara. Si el fabricante da la focal real y la equivalente, divide la equivalente entre la real. Suele estar entre 3 y 7."),
        ],
        "relacionadas": ["profundidad-de-campo-fotografia", "lentes-distancia-focal", "tamano-foto-raw-camara", "exposicion-fotografica-ev"],
    },
    {
        "slug": "regla-500-fotografia-estrellas",
        "titulo": "Regla del 500 y regla NPF: exposición máxima para fotografiar estrellas",
        "titulo_seo": "Calculadora de la regla del 500 y NPF: tiempo máximo de exposición para fotos de estrellas sin trazas",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos segundos puedes exponer al fotografiar estrellas sin que salgan movidas, con la regla del 500, la del 300 y la regla NPF simplificada.",
        "palabras": ["regla del 500", "regla 500 estrellas", "regla npf", "fotografia estrellas tiempo exposicion", "via lactea exposicion", "astrofotografia segundos", "estrellas sin trazas"],
        "intro": "Pon la focal real del objetivo, el diafragma, el sensor y los megapíxeles de la cámara. La regla del 500 es la clásica; la NPF tiene en cuenta el tamaño de los píxeles y es más exigente con las cámaras modernas.",
        "campos": [
            {"id": "f", "etiqueta": "Focal real del objetivo", "valor": 24, "paso": "any", "min": 1, "unidad": "mm"},
            {"id": "n", "etiqueta": "Diafragma (número f)", "valor": 2.8, "paso": "any", "min": 0.5, "unidad": "f/"},
            {"id": "sen", "etiqueta": "Sensor de la cámara", "tipo": "opciones", "valor": "ff",
             "opciones": [("ff", "Fotograma completo (36 × 24 mm)"), ("apsc", "APS-C (23,6 × 15,6 mm, factor 1,5)"), ("canon", "APS-C de Canon (22,3 × 14,9 mm, factor 1,6)"), ("m43", "Micro Cuatro Tercios (17,3 × 13 mm)"), ("1p", "Sensor de 1 pulgada (13,2 × 8,8 mm)")]},
            {"id": "mp", "etiqueta": "Resolución de la cámara", "valor": 24, "paso": "any", "min": 0.1, "unidad": "megapíxeles"},
        ],
        "calculo": r"""
var S = {ff: [36, 24, 1], apsc: [23.6, 15.6, 1.5], canon: [22.3, 14.9, 1.6], m43: [17.3, 13, 2], "1p": [13.2, 8.8, 2.7]}[v.sen];
var f = +v.f, N = +v.n, mp = +v.mp;
if (!S) return "Elige el sensor.";
if (!(f > 0) || !(N > 0)) return "Pon la focal y el diafragma.";
if (!(mp > 0)) return "Pon los megapíxeles de la cámara.";
var p = Math.sqrt(S[0] * S[1] / (mp * 1e6)) * 1000;
var npf = (35 * N + 30 * p) / f;
return [["Exposición máxima con la regla NPF (s)", npf, "num"],
        ["Exposición máxima con la regla del 500 (s)", 500 / (f * S[2]), "num"],
        ["Exposición máxima con la regla del 300 (s)", 300 / (f * S[2]), "num"],
        ["Tamaño de cada píxel (micras)", p, "num"],
        ["Focal equivalente (mm)", f * S[2], "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Por la rotación de la Tierra, las estrellas se mueven en el cielo. Si la exposición es demasiado larga, salen como pequeñas rayas en lugar de puntos. La regla del 500 divide 500 entre la focal equivalente; con las cámaras de muchos megapíxeles se nota antes el movimiento, y por eso hay quien usa 300. La regla NPF, propuesta por Frédéric Michaud para la Sociedad Astronómica de Francia, tiene en cuenta el diafragma y el tamaño del píxel. Aquí se usa su versión simplificada, que supone estrellas cerca del ecuador celeste (el caso más exigente):</p>
<code class="formula">regla del 500: t = 500 ÷ (focal × factor de recorte)<br>regla NPF: t = (35 · N + 30 · p) ÷ focal<br>p (micras) = √(superficie del sensor ÷ número de píxeles)</code>
<h2>Ejemplo</h2>
<p>Con un 24 mm a f/2,8 en una cámara de fotograma completo de 24 megapíxeles, el píxel mide 6 micras. La regla NPF da (35 · 2,8 + 30 · 6) ÷ 24 = <strong>11,58 s</strong>. La regla del 500 permite 20,83 s, pero a esa velocidad las estrellas ya se verían alargadas al ampliar la foto.</p>
<h2>Cómo interpretarlo</h2>
<p>Usa la regla NPF si vas a ver la foto a tamaño completo o imprimirla grande, y la del 500 si solo la vas a ver en el móvil. Las estrellas cercanas a la Estrella Polar se mueven menos, así que en esa zona puedes exponer algo más. Con una montura de seguimiento (<em>star tracker</em>) puedes hacer exposiciones mucho más largas.</p>
""",
        "faq": [
            ("¿Qué focal uso para fotografiar la Vía Láctea?", "Lo habitual es un gran angular luminoso, de 14 a 24 mm en fotograma completo y f/2,8 o más abierto, para captar mucha luz sin que las estrellas se muevan."),
            ("¿Por qué la regla del 500 ya no funciona bien?", "Se pensó para la película y las primeras cámaras digitales. Con sensores de muchos megapíxeles, cada píxel es más pequeño y el movimiento de las estrellas se nota antes."),
            ("¿Qué ISO pongo?", "Con un diafragma muy abierto y unos 10 a 20 segundos, se suele trabajar entre ISO 1600 y 6400, según el ruido de tu cámara y la oscuridad del cielo."),
        ],
        "relacionadas": ["exposicion-fotografica-ev", "factor-recorte-sensor-focal", "profundidad-de-campo-fotografia", "tamano-foto-raw-camara"],
    },
    {
        "slug": "timelapse-fotos-duracion",
        "titulo": "Calculadora de timelapse: fotos, intervalo y duración",
        "titulo_seo": "Calculadora de timelapse: cuántas fotos hacer, cada cuánto y cuánto espacio ocupan",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántas fotos necesitas para un timelapse, cuánto tiempo tienes que estar disparando, cuánto ocupan y a qué velocidad se acelera la escena.",
        "palabras": ["calculadora timelapse", "intervalo timelapse", "cuantas fotos timelapse", "timelapse fotos por segundo", "duracion timelapse", "espacio timelapse", "intervalometro"],
        "intro": "Pon cuánto quieres que dure el vídeo final, a cuántos fotogramas por segundo, cada cuántos segundos haces una foto y lo que ocupa cada foto. Si sabes cuánto dura lo que quieres grabar, ponlo para conocer el intervalo ideal.",
        "campos": [
            {"id": "d", "etiqueta": "Duración del vídeo final", "valor": 20, "paso": "any", "min": 0, "unidad": "segundos"},
            {"id": "fps", "etiqueta": "Fotogramas por segundo del vídeo", "tipo": "opciones", "valor": "25", "opciones": [("24", "24 (cine)"), ("25", "25 (Europa, PAL)"), ("30", "30"), ("60", "60")]},
            {"id": "int", "etiqueta": "Intervalo entre fotos", "valor": 5, "paso": "any", "min": 0, "unidad": "segundos"},
            {"id": "mb", "etiqueta": "Lo que ocupa cada foto", "valor": 25, "paso": "any", "min": 0, "unidad": "MB"},
            {"id": "ev", "etiqueta": "Duración de lo que quieres grabar (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "minutos"},
        ],
        "calculo": r"""
var d = +v.d, fps = +v.fps, it = +v.int, mb = +v.mb || 0, ev = +v.ev || 0;
if (!(d > 0)) return "Pon cuánto quieres que dure el vídeo.";
if (!(it > 0)) return "Pon cada cuántos segundos haces una foto.";
var fotos = Math.ceil(d * fps), seg = fotos * it;
var hms = function (s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return (h ? h + " h " : "") + (h || m ? m + " min " : "") + x + " s"; };
var r = [["Fotos necesarias", fotos, "int"],
         ["Tiempo disparando", hms(seg), "texto"],
         ["Aceleración de la escena", "× " + (it * fps).toLocaleString("es-ES", { maximumFractionDigits: 1 }), "texto"]];
if (mb > 0) r.push(["Espacio que ocupan (GB)", fotos * mb / 1000, "num"]);
if (ev > 0) {
  r.push(["Intervalo ideal para que todo quepa en el vídeo (segundos)", ev * 60 / fotos, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un timelapse es un vídeo hecho con fotos tomadas a intervalos regulares. Cada foto es un fotograma, así que para un vídeo de una duración concreta necesitas tantas fotos como fotogramas tenga. El tiempo que estás disparando es el número de fotos por el intervalo:</p>
<code class="formula">fotos = duración del vídeo × fotogramas por segundo<br>tiempo disparando = fotos × intervalo<br>aceleración = intervalo × fotogramas por segundo<br>intervalo ideal = duración de lo grabado ÷ fotos</code>
<h2>Ejemplo</h2>
<p>Para un vídeo de 20 segundos a 25 fotogramas por segundo necesitas <strong>500 fotos</strong>. Con una foto cada 5 segundos, estarás disparando 41 min 40 s, y la escena se verá 125 veces más rápida. Si cada foto ocupa 25 MB, necesitas 12,5 GB en la tarjeta. Para que una puesta de sol de 60 minutos quepa en esos 20 segundos, el intervalo ideal es de 7,2 segundos.</p>
<h2>Cómo interpretarlo</h2>
<p>Como orientación, las nubes rápidas quedan bien con intervalos de 1 a 3 segundos, las puestas de sol con 3 a 10 y el movimiento de las estrellas con 20 a 30 (el intervalo tiene que ser más largo que la exposición). Deja siempre margen de batería y de tarjeta, y haz algunas fotos de más para poder recortar el principio y el final.</p>
""",
        "faq": [
            ("¿Cuántas fotos necesito para un timelapse de 10 segundos?", "A 25 fotogramas por segundo, 250 fotos; a 30, 300 fotos; a 24, 240 fotos."),
            ("¿Qué intervalo pongo en un timelapse?", "Depende de lo rápido que se mueva lo que grabas: de 1 a 3 segundos para gente o nubes rápidas, de 3 a 10 para puestas de sol y de 20 a 30 para las estrellas."),
            ("¿Es mejor hacer fotos en RAW o en JPEG?", "En RAW tienes más margen para corregir la exposición y el color, pero ocupan el doble o el triple. Para timelapses largos, el JPEG de alta calidad suele bastar."),
        ],
        "relacionadas": ["minutos-grabacion-tarjeta-sd", "tamano-foto-raw-camara", "fps-a-milisegundos", "regla-500-fotografia-estrellas"],
    },
    {
        "slug": "coste-por-foto-impresa-casa",
        "titulo": "Calculadora del coste de imprimir fotos en casa o en la tienda",
        "titulo_seo": "¿Cuánto cuesta imprimir una foto en casa? Tinta y papel frente a la tienda",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto te cuesta cada foto impresa en casa con la tinta y el papel, y compáralo con lo que pagas en una tienda o en una web de revelado.",
        "palabras": ["coste imprimir foto en casa", "cuanto cuesta imprimir una foto", "imprimir fotos en casa o revelar", "coste tinta por foto", "precio revelar fotos", "papel fotografico coste por hoja", "imprimir fotos 10x15"],
        "intro": "Pon lo que te cuestan los cartuchos y cuántas fotos dan, el precio del papel fotográfico y lo que cobra la tienda o la web por foto. Verás qué sale más barato para las fotos que quieres imprimir.",
        "campos": [
            {"id": "tinta", "etiqueta": "Precio de los cartuchos (todos los colores)", "valor": 45, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "rend", "etiqueta": "Fotos que imprimen esos cartuchos", "valor": 150, "paso": 1, "min": 0, "unidad": "fotos"},
            {"id": "papel", "etiqueta": "Precio del paquete de papel fotográfico", "valor": 10, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "hojas", "etiqueta": "Hojas del paquete", "valor": 50, "paso": 1, "min": 0, "unidad": "hojas"},
            {"id": "tienda", "etiqueta": "Precio por foto en la tienda o la web", "valor": 0.25, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "envio", "etiqueta": "Gastos de envío o desplazamiento del pedido", "valor": 3, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "n", "etiqueta": "Fotos que quieres imprimir", "valor": 50, "paso": 1, "min": 0, "unidad": "fotos"},
        ],
        "calculo": r"""
var tinta = +v.tinta || 0, rend = +v.rend, papel = +v.papel || 0, hojas = +v.hojas, tienda = +v.tienda || 0, envio = +v.envio || 0, n = Math.round(+v.n);
if (!(rend > 0)) return "Pon cuántas fotos imprimen los cartuchos.";
if (!(hojas > 0)) return "Pon cuántas hojas trae el paquete de papel.";
if (!(n > 0)) return "Pon cuántas fotos quieres imprimir.";
var porFoto = tinta / rend + papel / hojas;
var casa = porFoto * n, fuera = tienda * n + envio;
var r = [["Coste por foto en casa", porFoto, "eur"],
         ["Total imprimiendo en casa", casa, "eur"],
         ["Total en la tienda o la web", fuera, "eur"]];
if (casa < fuera) r.push(["Más barato", "En casa: ahorras " + (fuera - casa).toLocaleString("es-ES", { style: "currency", currency: "EUR" }), "texto"]);
else if (fuera < casa) r.push(["Más barato", "En la tienda o la web: ahorras " + (casa - fuera).toLocaleString("es-ES", { style: "currency", currency: "EUR" }), "texto"]);
else r.push(["Más barato", "Cuesta lo mismo", "texto"]);
if (tienda < porFoto) r.push(["Fotos a partir de las que compensa la tienda", Math.floor(envio / (porFoto - tienda)) + 1, "int"]);
else r.push(["Aviso", "Cada foto en casa cuesta lo mismo o menos que en la tienda: siempre compensa imprimir en casa", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coste de cada foto en casa es la parte de tinta que gasta más la hoja de papel. La tinta se reparte entre las fotos que imprimen los cartuchos; los fabricantes suelen dar ese rendimiento en fotos de 10 × 15 cm medido con la norma ISO/IEC 29103.</p>
<code class="formula">coste por foto en casa = precio de los cartuchos ÷ fotos que imprimen + precio del papel ÷ hojas<br>total en casa = coste por foto × fotos<br>total fuera = precio por foto × fotos + envío</code>
<h2>Ejemplo</h2>
<p>Con cartuchos de 45 € que imprimen 150 fotos, la tinta cuesta 0,30 € por foto. El papel, a 10 € las 50 hojas, añade 0,20 €. Cada foto en casa sale a <strong>0,50 €</strong> y 50 fotos cuestan 25 €. En una web a 0,25 € por foto con 3 € de envío pagas 15,50 €: ahorras 9,50 € revelándolas fuera.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la tienda cobra menos por foto que lo que te cuesta en casa, la calculadora te dice a partir de cuántas fotos compensa el pedido: por debajo de esa cifra, los gastos de envío hacen que te salga más barato imprimir en casa. En el ejemplo, la tienda compensa a partir de 13 fotos. Si cada foto en casa te cuesta menos que en la tienda, siempre te sale más barato imprimirlas tú. Ten en cuenta que las fotos de prueba y los atascos también gastan tinta y papel.</p>
""",
        "faq": [
            ("¿Dónde veo cuántas fotos imprime un cartucho?", "En la caja o en la web del fabricante, como rendimiento en fotos de 10 × 15 cm. Si solo indica páginas de texto, ese dato no sirve para fotos, que gastan mucha más tinta."),
            ("¿Las tintas compatibles salen más baratas?", "Suelen costar bastante menos por foto, pero la calidad y la duración de los colores pueden ser peores. Pon su precio y su rendimiento para compararlas."),
            ("¿Qué tamaño de foto tiene en cuenta?", "El que corresponda a los datos que pongas. Lo habitual es 10 × 15 cm; para tamaños mayores el gasto de tinta y el precio de la tienda son más altos."),
        ],
        "relacionadas": ["coste-por-pagina-impresora", "tamano-impresion-pixeles", "consumo-impresora-laser-tinta", "megapixeles-tras-recortar-foto"],
    },
    {
        "slug": "coste-hora-videojuego",
        "titulo": "Calculadora del coste por hora de un videojuego",
        "titulo_seo": "¿Cuánto te cuesta cada hora de juego? Videojuego, consola o suscripción",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuánto te cuesta cada hora de juego de un videojuego, una consola o una suscripción, y compáralo con otro ocio como el cine.",
        "palabras": ["coste por hora videojuego", "cuanto cuesta cada hora de juego", "precio por hora juego", "merece la pena comprar un juego", "coste suscripcion juegos por hora", "coste consola por hora", "euros por hora de juego"],
        "intro": "Pon lo que pagaste, la suscripción si la tienes, cuántas horas juegas al mes y durante cuántos meses. Si piensas venderlo después, pon por cuánto. Verás el coste real de cada hora de juego.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de compra (juego o consola)", "valor": 70, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "sub", "etiqueta": "Suscripción mensual (si pagas una)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "meses", "etiqueta": "Meses que lo vas a usar", "valor": 6, "paso": 1, "min": 0, "unidad": "meses"},
            {"id": "horas", "etiqueta": "Horas de juego al mes", "valor": 20, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "venta", "etiqueta": "Por cuánto lo venderás al final (opcional)", "valor": 20, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "otro", "etiqueta": "Coste por hora del ocio con el que comparas (cine, salir…)", "valor": 4.5, "paso": "any", "min": 0, "unidad": "€/hora"},
        ],
        "calculo": r"""
var precio = +v.precio || 0, sub = +v.sub || 0, meses = +v.meses, horas = +v.horas, venta = +v.venta || 0, otro = +v.otro || 0;
if (!(meses > 0)) return "Pon durante cuántos meses lo vas a usar.";
if (!(horas > 0)) return "Pon cuántas horas juegas al mes.";
var coste = precio + sub * meses - venta;
if (coste < 0) return "Lo que recuperas al venderlo es mayor que lo que pagas: revisa los datos.";
var h = horas * meses, ph = coste / h;
var r = [["Coste por hora de juego", ph, "eur"],
         ["Coste total", coste, "eur"],
         ["Horas de juego en total", h, "num"]];
if (otro > 0) {
  r.push(["Comparado con el otro ocio", ph < otro ? "Te sale " + (otro / ph).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " veces más barato por hora" : "Te sale más caro por hora que el otro ocio", "texto"]);
  r.push(["Horas del otro ocio que pagarías con el mismo dinero", coste / otro, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coste real es lo que pagas al comprarlo, más la suscripción de los meses que la mantengas, menos lo que recuperes si lo vendes. Eso se reparte entre todas las horas que juegas:</p>
<code class="formula">coste total = precio + suscripción × meses − precio de venta<br>horas = horas al mes × meses<br>coste por hora = coste total ÷ horas</code>
<h2>Ejemplo</h2>
<p>Un juego de 70 € al que juegas 20 horas al mes durante 6 meses y que luego vendes por 20 € te cuesta 50 € por 120 horas: <strong>0,42 € por hora</strong>. Una entrada de cine de 9 € para una película de 2 horas sale a 4,50 € la hora, unas 11 veces más.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuantas más horas juegues, más barato sale cada una: un juego caro que juegas mucho puede salir más barato que uno rebajado que abandonas pronto. Con una consola, pon su precio y las horas que juegas con ella en total, sumando todos los juegos; para saber lo que te cuesta cada juego, haz el cálculo aparte con el precio de cada uno. La luz que gasta la consola es aparte.</p>
""",
        "faq": [
            ("¿Cuánto es un buen coste por hora para un videojuego?", "Como referencia, por debajo de 1 € por hora ya sale más barato que casi cualquier ocio fuera de casa, como el cine, un concierto o una salida a cenar."),
            ("¿Compensa más una suscripción que comprar los juegos?", "Depende de cuántos juegos del catálogo uses. Calcula el coste por hora de la suscripción con las horas de todos los juegos que juegas con ella y compáralo con comprar solo los que de verdad te interesan."),
            ("¿Cuenta la luz que gasta la consola?", "No. Si quieres añadirla, calcula aparte el consumo de la consola y súmalo al coste total."),
        ],
        "relacionadas": ["coste-suscripciones-streaming-anual", "consumo-consola-anual", "tiempo-descarga-juego-consola", "coste-por-uso"],
    },
    {
        "slug": "coste-total-movil-al-ano",
        "titulo": "Calculadora de lo que cuesta tu móvil al año",
        "titulo_seo": "¿Cuánto cuesta de verdad tu móvil al año? Terminal, tarifa, funda y seguro",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula lo que te cuesta tu móvil al año y al mes, sumando el terminal repartido en los años que lo usas, la tarifa, los accesorios y el seguro.",
        "palabras": ["cuanto cuesta un movil al año", "coste total movil", "coste real del movil", "gasto anual movil tarifa", "coste movil al mes", "cuanto gasto en el movil", "movil caro o barato a largo plazo"],
        "intro": "Pon lo que pagaste por el móvil, cuántos años lo vas a usar y por cuánto lo venderás, y añade la tarifa, los accesorios y el seguro. Verás lo que te cuesta de verdad cada año y cada mes.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del móvil", "valor": 800, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "anios", "etiqueta": "Años que lo vas a usar", "valor": 3, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "venta", "etiqueta": "Por cuánto lo venderás al final (opcional)", "valor": 150, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tarifa", "etiqueta": "Tarifa mensual", "valor": 15, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "acc", "etiqueta": "Fundas, protectores y cargadores al año", "valor": 25, "paso": "any", "min": 0, "unidad": "€/año"},
            {"id": "seguro", "etiqueta": "Seguro del móvil", "valor": 0, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "rep", "etiqueta": "Reparaciones y otros gastos al año", "valor": 0, "paso": "any", "min": 0, "unidad": "€/año"},
        ],
        "calculo": r"""
var precio = +v.precio || 0, anios = +v.anios, venta = +v.venta || 0, tarifa = +v.tarifa || 0, acc = +v.acc || 0, seguro = +v.seguro || 0, rep = +v.rep || 0;
if (!(anios > 0)) return "Pon cuántos años vas a usar el móvil.";
if (venta > precio) return "El precio de venta no puede ser mayor que lo que pagaste.";
var terminal = (precio - venta) / anios;
var anual = terminal + tarifa * 12 + acc + seguro * 12 + rep;
return [["Coste al año", anual, "eur"],
        ["Coste al mes", anual / 12, "eur"],
        ["Coste al día", anual / 365, "eur"],
        ["Parte del terminal al año", terminal, "eur"],
        ["Tarifa al año", tarifa * 12, "eur"],
        ["Coste en todos los años de uso", anual * anios, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El terminal se reparte entre los años que lo usas, descontando lo que recuperas al venderlo. A eso se suman los gastos que se repiten cada año:</p>
<code class="formula">terminal al año = (precio − precio de venta) ÷ años de uso<br>coste al año = terminal al año + tarifa × 12 + accesorios + seguro × 12 + reparaciones</code>
<h2>Ejemplo</h2>
<p>Un móvil de 800 € que usas 3 años y vendes por 150 € te cuesta 216,67 € al año. Con una tarifa de 15 € al mes (180 € al año) y 25 € en fundas y protectores, el total es de <strong>421,67 € al año</strong>, unos 35,14 € al mes. En los 3 años habrás gastado 1.265 €.</p>
<h2>Cómo interpretarlo</h2>
<p>La forma más eficaz de bajar el coste es alargar los años de uso: el mismo móvil usado 4 años en lugar de 2 reduce a menos de la mitad lo que te cuesta el terminal cada año. Si lo compras a plazos con la operadora, pon el precio total que pagas con los intereses. Compara este resultado con un móvil más barato para ver cuánto te cuesta al mes la diferencia.</p>
""",
        "faq": [
            ("¿Cuánto se gasta de media en el móvil al mes?", "Depende mucho del terminal y la tarifa. Con un móvil de gama media que dura varios años y una tarifa sencilla, es fácil quedarse por debajo de 25 € al mes; con un móvil de gama alta que cambias cada dos años, se superan con facilidad los 50 €."),
            ("¿Compensa el seguro del móvil?", "Súmalo a lo largo de los años de uso y compáralo con lo que costaría la reparación más habitual, como la pantalla, y con la franquicia que tendrías que pagar."),
            ("¿Por cuánto se vende un móvil usado?", "Depende de la marca, el estado y los años. Mira lo que piden por tu modelo en webs de segunda mano para ponerlo en el cálculo."),
        ],
        "relacionadas": ["coste-financiar-movil-plazos", "precio-por-gb-tarifa-movil", "coste-carga-dispositivos-anual", "coste-por-uso"],
    },
    {
        "slug": "megapixeles-tras-recortar-foto",
        "titulo": "Calculadora de megapíxeles al recortar una foto o usar el zoom digital",
        "titulo_seo": "Megapíxeles que te quedan al recortar una foto o hacer zoom digital",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los megapíxeles y la resolución que te quedan al recortar una foto o usar el zoom digital, y el tamaño máximo para imprimirla bien.",
        "palabras": ["megapixeles al recortar foto", "zoom digital megapixeles", "resolucion tras recortar", "cuantos megapixeles pierdo con el zoom", "recorte foto calidad", "zoom digital 2x megapixeles", "megapixeles recorte imprimir"],
        "intro": "Pon los megapíxeles de tu cámara o tu móvil, la proporción de la foto y cuánto haces zoom o qué parte conservas al recortar. Verás la resolución que te queda y hasta qué tamaño puedes imprimirla.",
        "campos": [
            {"id": "mp", "etiqueta": "Megapíxeles de la foto original", "valor": 24, "paso": "any", "min": 0, "unidad": "MP"},
            {"id": "prop", "etiqueta": "Proporción de la foto", "tipo": "opciones", "valor": "1.5", "opciones": [("1.5", "3:2 (cámaras réflex y sin espejo)"), ("1.3333333333", "4:3 (la mayoría de móviles)"), ("1.7777777778", "16:9 (panorámica)"), ("1", "1:1 (cuadrada)")]},
            {"id": "modo", "etiqueta": "Qué haces", "tipo": "opciones", "valor": "zoom", "opciones": [("zoom", "Zoom digital"), ("recorte", "Recorto la foto manteniendo la proporción")]},
            {"id": "f", "etiqueta": "Aumentos del zoom digital", "valor": 2, "paso": "any", "min": 0,
             "segun": {"modo": {"zoom": "Aumentos del zoom digital (por ejemplo, 2 para 2×)", "recorte": "Parte del ancho que conservas (%)"}}},
        ],
        "calculo": r"""
var mp = +v.mp, a = +v.prop, f = +v.f;
if (!(mp > 0)) return "Pon los megapíxeles de la foto.";
if (!(a > 0)) a = 1.5;
var k;
if (v.modo === "recorte") { if (!(f > 0 && f <= 100)) return "Pon qué parte del ancho conservas, entre 1 y 100 %."; k = f / 100; }
else { if (!(f >= 1)) return "Pon los aumentos del zoom digital, 1 o más."; k = 1 / f; }
var w0 = Math.sqrt(mp * 1e6 * a), h0 = w0 / a;
var w = Math.round(w0 * k), h = Math.round(h0 * k);
var mpn = w * h / 1e6;
var cm = function (px) { return (px / 300 * 2.54).toLocaleString("es-ES", { maximumFractionDigits: 1 }); };
return [["Megapíxeles que te quedan", mpn, "num"],
        ["Resolución", w.toLocaleString("es-ES") + " × " + h.toLocaleString("es-ES") + " píxeles", "texto"],
        ["Píxeles que conservas", k * k * 100, "pct"],
        ["Tamaño máximo de impresión a 300 ppp", cm(w) + " × " + cm(h) + " cm", "texto"],
        ["Tamaño máximo de impresión a 150 ppp (pósteres)", (w / 150 * 2.54).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " × " + (h / 150 * 2.54).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " cm", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El zoom digital no acerca la imagen: recorta el centro de la foto y lo amplía. Si haces zoom de 2 aumentos, te quedas con la mitad del ancho y la mitad del alto, es decir, con la cuarta parte de los píxeles. Al recortar una foto manteniendo la proporción pasa lo mismo.</p>
<code class="formula">ancho original = √(megapíxeles × proporción)<br>parte conservada = 1 ÷ aumentos (o el % del ancho que conservas)<br>megapíxeles nuevos = megapíxeles × parte conservada²</code>
<h2>Ejemplo</h2>
<p>Una foto de 24 megapíxeles en 3:2 mide 6.000 × 4.000 píxeles. Con zoom digital de 2 aumentos te quedan 3.000 × 2.000 píxeles: <strong>6 megapíxeles</strong>, la cuarta parte. A 300 píxeles por pulgada se puede imprimir bien hasta unos 25,4 × 16,9 cm.</p>
<h2>Cómo interpretarlo</h2>
<p>Para verla en una pantalla Full HD bastan unos 2 megapíxeles, y para una 4K, unos 8. Para imprimir, 300 píxeles por pulgada es la calidad habitual de una foto vista de cerca; un póster que se mira a distancia queda bien con 150. Muchos móviles con varias cámaras cambian a otra lente al hacer zoom, y en ese caso no pierdes resolución como aquí; el cálculo vale para el zoom puramente digital o el recorte.</p>
""",
        "faq": [
            ("¿Cuántos megapíxeles pierdo con zoom digital 2x?", "Tres cuartas partes: te queda la cuarta parte. Con 4 aumentos te queda la dieciseisava parte, y con 10, la centésima."),
            ("¿Es lo mismo hacer zoom digital que recortar después?", "En resolución, sí: los dos se quedan con la misma parte de los píxeles. Recortar después te deja elegir el encuadre y conservar la foto completa por si acaso."),
            ("¿Cuántos megapíxeles necesito para imprimir una foto de 10 × 15 cm?", "Unos 2,2 megapíxeles a 300 píxeles por pulgada (1.800 × 1.200 píxeles)."),
        ],
        "relacionadas": ["tamano-impresion-pixeles", "factor-recorte-sensor-focal", "espacio-fotos-movil", "coste-por-foto-impresa-casa"],
    },
    {
        "slug": "ampliar-o-cambiar-ordenador",
        "titulo": "Calculadora: ¿ampliar el ordenador o comprar uno nuevo?",
        "titulo_seo": "¿Compensa ampliar la RAM o el SSD o comprar un ordenador nuevo?",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Compara el coste por año de ampliar la RAM o el SSD de tu ordenador con el de comprar uno nuevo, según los años que te durará cada opción.",
        "palabras": ["ampliar ram o comprar ordenador nuevo", "compensa ampliar ordenador", "cambiar ssd o comprar portatil", "merece la pena ampliar la ram", "renovar ordenador o mejorar", "ampliar portatil viejo", "coste por año ordenador"],
        "intro": "Pon lo que te cuesta la ampliación y cuántos años más te durará el ordenador con ella, y el precio del nuevo y los años que te durará. Si vendes el viejo al comprar el nuevo, pon por cuánto.",
        "campos": [
            {"id": "amp", "etiqueta": "Coste de la ampliación (RAM, SSD, montaje)", "valor": 90, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "aa", "etiqueta": "Años más que te durará con la ampliación", "valor": 2, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "nuevo", "etiqueta": "Precio del ordenador nuevo", "valor": 800, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "an", "etiqueta": "Años que te durará el nuevo", "valor": 6, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "venta", "etiqueta": "Por cuánto venderías el viejo ahora (opcional)", "valor": 100, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var amp = +v.amp || 0, aa = +v.aa, nuevo = +v.nuevo || 0, an = +v.an, venta = +v.venta || 0;
if (!(aa > 0)) return "Pon cuántos años más te durará el ordenador ampliado.";
if (!(an > 0)) return "Pon cuántos años te durará el ordenador nuevo.";
var ca = amp / aa, cn = Math.max(0, nuevo - venta) / an;
var veredicto = ca < cn ? "Compensa ampliar" : (cn < ca ? "Compensa comprar uno nuevo" : "Sale igual");
return [["Qué compensa", veredicto, "texto"],
        ["Coste por año ampliando", ca, "eur"],
        ["Coste por año con uno nuevo", cn, "eur"],
        ["Diferencia por año", Math.abs(cn - ca), "eur"],
        ["Precio máximo de la ampliación para que compense", cn * aa, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para comparar dos opciones que duran distinto tiempo, se reparte el coste de cada una entre los años que te sirve. Si al comprar el nuevo vendes el viejo, ese dinero se descuenta del precio:</p>
<code class="formula">coste por año ampliando = coste de la ampliación ÷ años más que dura<br>coste por año con uno nuevo = (precio del nuevo − venta del viejo) ÷ años que dura</code>
<h2>Ejemplo</h2>
<p>Ampliar la RAM y cambiar el disco por un SSD por 90 € y alargar el ordenador 2 años sale a <strong>45 € al año</strong>. Un ordenador nuevo de 800 €, vendiendo el viejo por 100 € y usándolo 6 años, sale a 116,67 € al año. Compensa ampliar: ahorras unos 71,67 € al año, siempre que el ordenador ampliado te sirva para lo que haces.</p>
<h2>Cómo interpretarlo</h2>
<p>Ampliar suele compensar cuando el ordenador va lento por falta de memoria o por tener un disco duro mecánico, y el procesador todavía da la talla. Si el problema es el procesador, la gráfica, la batería o que ya no recibe actualizaciones del sistema, la ampliación alarga poco su vida. Sé realista con los años: un ordenador ampliado muy viejo puede fallar antes de lo previsto, y entonces sumarías el coste de los dos.</p>
""",
        "faq": [
            ("¿Qué mejora más un ordenador viejo, la RAM o el SSD?", "Si todavía tiene un disco duro mecánico, el cambio a SSD es la mejora que más se nota al arrancar y abrir programas. La RAM ayuda sobre todo si trabajas con muchas pestañas o programas a la vez."),
            ("¿Se puede ampliar cualquier portátil?", "No. Muchos portátiles finos llevan la memoria soldada a la placa y no se puede cambiar. Míralo en las especificaciones del fabricante antes de comprar la pieza."),
            ("¿Cuántos años dura un ordenador?", "Un ordenador de sobremesa suele dar servicio de 5 a 8 años y un portátil, de 4 a 6, según el uso y la gama. Depende también de que siga recibiendo actualizaciones del sistema."),
        ],
        "relacionadas": ["vida-util-ssd", "consumo-ordenador", "coste-por-tb-disco", "fuente-alimentacion-pc"],
    },
    {
        "slug": "duracion-pilas-raton-teclado",
        "titulo": "Calculadora de cuánto duran las pilas de un ratón o un teclado inalámbrico",
        "titulo_seo": "¿Cuánto duran las pilas del ratón o el teclado inalámbrico? Meses según mAh y consumo",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos días y meses duran las pilas de tu ratón o teclado inalámbrico según su capacidad, el consumo y las horas de uso, y lo que gastas al año.",
        "palabras": ["cuanto duran las pilas del raton", "duracion pilas teclado inalambrico", "pilas raton inalambrico meses", "consumo raton inalambrico mA", "autonomia raton pilas", "cuanto dura una pila AA en un raton", "pilas al año raton"],
        "intro": "Pon los mAh de cada pila, cuántas lleva y cómo van conectadas, lo que consume el aparato usándolo y en reposo, y las horas que lo usas al día. Si no sabes el consumo, deja los valores de ejemplo, que son los de un ratón actual de bajo consumo.",
        "campos": [
            {"id": "mah", "etiqueta": "Capacidad de cada pila", "valor": 2000, "paso": "any", "min": 0, "unidad": "mAh"},
            {"id": "n", "etiqueta": "Número de pilas", "valor": 1, "paso": 1, "min": 1, "unidad": "pilas"},
            {"id": "con", "etiqueta": "Cómo van conectadas (si lleva más de una)", "tipo": "opciones", "valor": "serie", "opciones": [("serie", "En serie, una detrás de otra (lo habitual)"), ("paralelo", "En paralelo")]},
            {"id": "uso", "etiqueta": "Consumo mientras lo usas", "valor": 2, "paso": "any", "min": 0, "unidad": "mA"},
            {"id": "rep", "etiqueta": "Consumo en reposo", "valor": 0.05, "paso": "any", "min": 0, "unidad": "mA"},
            {"id": "h", "etiqueta": "Horas de uso al día", "valor": 8, "paso": "any", "min": 0, "max": 24, "unidad": "horas"},
            {"id": "precio", "etiqueta": "Precio de cada pila", "valor": 0.6, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var mah = +v.mah, n = Math.max(1, Math.round(+v.n)), uso = +v.uso || 0, rep = +v.rep || 0, h = +v.h || 0, precio = +v.precio || 0;
if (!(mah > 0)) return "Pon la capacidad de cada pila en mAh.";
if (h > 24) return "Las horas de uso al día no pueden pasar de 24.";
var cap = v.con === "paralelo" ? mah * n : mah;
var dia = uso * h + rep * (24 - h);
if (!(dia > 0)) return "Pon el consumo del aparato.";
var dias = cap / dia;
return [["Duración de las pilas", dias / 30.4375, "meses"],
        ["Días", dias, "num"],
        ["Pilas al año", n * 365 / dias, "num"],
        ["Coste en pilas al año", n * 365 / dias * precio, "eur"],
        ["Consumo al día (mAh)", dia, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La duración es la carga de las pilas dividida entre lo que gasta el aparato cada día. Si las pilas van en serie (lo habitual en teclados y ratones de dos pilas), se suman los voltios pero no los mAh, así que la capacidad es la de una sola pila. Si van en paralelo, sí se suman los mAh.</p>
<code class="formula">consumo al día (mAh) = consumo en uso × horas de uso + consumo en reposo × (24 − horas de uso)<br>días = capacidad ÷ consumo al día</code>
<h2>Ejemplo</h2>
<p>Un ratón con una pila AA de 2.000 mAh que consume 2 mA mientras lo usas y 0,05 mA en reposo, usado 8 horas al día, gasta 16,8 mAh al día. La pila dura unos 119 días: <strong>3,9 meses</strong>. Al año gastas unas 3,1 pilas, unos 1,84 € a 0,60 € la pila.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación. Las pilas alcalinas dan menos capacidad cuanto más consume el aparato y cuanto más frío hace, y muchos aparatos dejan de funcionar antes de que la pila esté vacía del todo, cuando baja el voltaje. Las pilas recargables de NiMH tienen menos voltaje (1,2 V) y algunos aparatos avisan antes de batería baja con ellas. Los teclados con luz o los ratones para juegos con mucha frecuencia de sondeo consumen mucho más.</p>
""",
        "faq": [
            ("¿Cuánto consume un ratón inalámbrico?", "Los ratones actuales de bajo consumo gastan unos pocos miliamperios al moverlos y casi nada en reposo. Los ratones para juegos de alta frecuencia o con luces pueden consumir diez veces más. El consumo exacto lo da el fabricante o se puede medir con un multímetro."),
            ("¿Cuántos mAh tiene una pila AA o AAA?", "Una pila AA alcalina tiene entre unos 2.000 y 2.800 mAh y una AAA, entre unos 1.000 y 1.200, según la marca y el consumo del aparato. Las recargables de NiMH suelen tener unos 1.900 a 2.500 mAh en AA y unos 800 a 1.000 en AAA."),
            ("¿Duran más si apago el ratón?", "Sí, si lo apagas con el interruptor cuando no lo usas, el consumo en reposo desaparece. Pon 0 en el consumo en reposo para verlo."),
        ],
        "relacionadas": ["pilas-recargables-o-desechables", "duracion-bateria-portatil", "edpi-sensibilidad-raton", "consumo-aparatos-en-espera"],
    },
{
        "slug": "cambiar-bateria-o-movil-nuevo",
        "titulo": "¿Cambiar la batería del móvil o comprar uno nuevo?",
        "titulo_seo": "¿Compensa cambiar la batería del móvil o comprar uno nuevo? Calculadora",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Compara lo que cuesta al año cambiar la batería del móvil y alargar su vida con lo que cuesta comprar uno nuevo, descontando lo que sacas por el viejo.",
        "palabras": ["cambiar bateria movil o comprar nuevo", "merece la pena cambiar bateria movil", "precio cambio bateria iphone", "alargar vida movil", "cambiar bateria compensa", "movil nuevo o reparar"],
        "intro": "Pon lo que cuesta cambiar la batería y cuántos años más crees que te durará el móvil con ella. Para el nuevo, su precio, los años que lo usarías y lo que sacarías vendiendo el viejo.",
        "campos": [
            {"id": "pb", "etiqueta": "Precio del cambio de batería", "valor": 70, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ab", "etiqueta": "Años más que te durará con la batería nueva", "valor": 2, "paso": "any", "min": 0.1, "unidad": "años"},
            {"id": "pn", "etiqueta": "Precio del móvil nuevo", "valor": 600, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "an", "etiqueta": "Años que usarías el nuevo", "valor": 4, "paso": "any", "min": 0.1, "unidad": "años"},
            {"id": "vv", "etiqueta": "Lo que sacas vendiendo el viejo", "valor": 80, "paso": "any", "min": 0, "unidad": "€", "ayuda": "Si te lo quedas o lo regalas, pon 0. Con la batería nueva se suele vender algo mejor, pero aquí no se cuenta."},
        ],
        "calculo": r"""
var pb = +v.pb, ab = +v.ab, pn = +v.pn, an = +v.an, vv = +v.vv;
if (!(ab > 0 && an > 0)) return "Pon los años de uso de cada opción.";
if (vv > pn) return "Lo que sacas por el viejo no puede superar el precio del nuevo.";
var cb = pb / ab, cn = (pn - vv) / an;
var r = [["Batería nueva: coste al año", cb, "eur"], ["Móvil nuevo: coste al año", cn, "eur"],
         [cb <= cn ? "Cambiar la batería te ahorra al año" : "El móvil nuevo te ahorra al año", Math.abs(cn - cb), "eur"]];
if (cn > 0) r.push(["La batería compensa si el móvil aguanta al menos", Math.ceil(pb / cn * 12) + " meses", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se compara lo que te cuesta cada año de uso con cada opción:</p>
<code class="formula">batería = precio del cambio ÷ años extra<br>móvil nuevo = (precio del nuevo − venta del viejo) ÷ años de uso<br>la batería compensa si el móvil dura más de: precio del cambio ÷ coste anual del nuevo</code>
<h2>Ejemplo</h2>
<p>Cambiar la batería por 70 € y alargar el móvil 2 años sale a 35 € al año. Un móvil de 600 €, vendiendo el viejo por 80 € y usándolo 4 años, sale a 520 ÷ 4 = 130 € al año. Cambiar la batería ahorra <strong>95 € al año</strong>, y compensa en cuanto el móvil aguante 7 meses más (70 ÷ 130 × 12 = 6,5).</p>
<h2>Cómo interpretarlo</h2>
<p>Una batería pierde capacidad con los ciclos de carga: cuando baja de un 80 % se nota que dura poco, y a veces el móvil se ralentiza para no apagarse. Si lo demás funciona bien, cambiarla suele ser lo más barato y lo que menos residuos genera. Lo que no arregla es lo que falta: actualizaciones de seguridad que ya no llegan, poco almacenamiento o una cámara que se ha quedado corta.</p>
""",
        "faq": [
            ("¿Cuándo hay que cambiar la batería del móvil?", "Cuando su capacidad baja del 80 % de la original, se apaga con carga o no llega al final del día. Muchos móviles muestran la salud de la batería en los ajustes."),
            ("¿Cuántos años puede durar un móvil?", "Depende de la marca y de los años de actualizaciones que dé. Con una batería nueva, muchos móviles aguantan bien 5 años o más."),
            ("¿Es mejor el servicio oficial o una tienda de reparación?", "El oficial suele ser más caro, pero usa piezas originales y no da avisos de pieza desconocida. En otra tienda, pregunta por la garantía de la batería."),
        ],
        "relacionadas": ["ciclos-carga-bateria-vida", "coste-total-movil-al-ano", "espacio-fotos-movil"],
    },
    {
        "slug": "lumenes-proyector-segun-sala",
        "titulo": "Lúmenes que necesita un proyector según la sala",
        "titulo_seo": "¿Cuántos lúmenes necesito en un proyector? Calculadora según pantalla y luz",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula cuántos lúmenes ANSI necesita un proyector según el tamaño de la imagen, la ganancia de la pantalla y la luz que hay en la sala.",
        "palabras": ["cuantos lumenes necesita un proyector", "lumenes proyector salon", "lumenes ansi pantalla 100 pulgadas", "proyector sala con luz lumenes", "brillo proyector calcular", "foot lamberts proyector"],
        "intro": "Pon el tamaño de la imagen en pulgadas, su formato, la ganancia de la pantalla (1 en una pared blanca o una pantalla normal) y cuánta luz hay en la sala.",
        "campos": [
            {"id": "d", "etiqueta": "Diagonal de la imagen", "valor": 100, "paso": "any", "min": 1, "unidad": "pulgadas"},
            {"id": "f", "etiqueta": "Formato", "tipo": "opciones", "valor": "1.7778", "opciones": [("1.7778", "16:9 (cine en casa, televisión)"), ("1.6", "16:10 (presentaciones)"), ("1.3333", "4:3"), ("2.3333", "21:9 (cinemascope)")]},
            {"id": "g", "etiqueta": "Ganancia de la pantalla", "valor": 1, "paso": "any", "min": 0.1, "ayuda": "Pared blanca o pantalla mate: 1. Pantallas de alta ganancia: 1,3-1,5. Grises para salas con luz: 0,8-1."},
            {"id": "luz", "etiqueta": "Luz de la sala", "tipo": "opciones", "valor": "16", "opciones": [("16", "A oscuras, como un cine (16 fL)"), ("30", "Penumbra, persianas bajadas (30 fL)"), ("50", "Luz ambiente, salón de día con luz suave (50 fL)"), ("80", "Muy iluminada, aula u oficina (80 fL)")]},
            {"id": "mg", "etiqueta": "Margen por desgaste y modo eco", "valor": 20, "paso": "any", "min": 0, "unidad": "%", "ayuda": "La lámpara pierde brillo con las horas y los modos de imagen reales dan menos lúmenes que los anunciados."},
        ],
        "calculo": r"""
var d = +v.d * 0.0254, r = +v.f, g = +v.g, fl = +v.luz, mg = +v.mg / 100;
if (!(d > 0 && g > 0)) return "Pon el tamaño de la imagen y la ganancia de la pantalla.";
var h = d / Math.sqrt(1 + r * r), w = h * r, a = w * h, ft2 = a * 10.7639;
var lm = fl * ft2 / g;
return [["Lúmenes ANSI recomendados", lm * (1 + mg), "int"], ["Lúmenes sin margen", lm, "int"],
        ["Ancho de la imagen (m)", w, "num"], ["Alto de la imagen (m)", h, "num"], ["Superficie (m²)", a, "num"],
        ["Brillo en la pantalla (nits, cd/m²)", fl * 3.426, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El brillo de la imagen depende de los lúmenes del proyector, de lo grande que es la imagen (la luz se reparte en más superficie) y de la ganancia de la pantalla. En la unidad que usan los instaladores, el foot-lambert (fL):</p>
<code class="formula">lúmenes = brillo deseado (fL) × superficie (pies²) ÷ ganancia</code>
<p>Para una sala de cine a oscuras la referencia es de unos 16 fL (unos 55 nits). Con luz en la sala hace falta mucho más brillo para que la imagen no se vea lavada.</p>
<h2>Ejemplo</h2>
<p>Una imagen de 100 pulgadas en 16:9 mide 2,21 × 1,25 m: 2,76 m², que son 29,7 pies². A oscuras y con ganancia 1: 16 × 29,7 = 475 lúmenes; con un 20 % de margen, unos <strong>570 lúmenes ANSI</strong>. En un salón con luz ambiente (50 fL) harían falta unos 1.780.</p>
<h2>Cómo interpretarlo</h2>
<p>Fíjate en los lúmenes ANSI, no en los "lúmenes de la fuente de luz" ni en otras cifras que algunos fabricantes inflan. Más lúmenes de los necesarios en una sala a oscuras cansan la vista: muchos proyectores tienen modos más suaves. Con luz en la sala, además de brillo ayuda mucho una pantalla que rechace la luz ambiente.</p>
""",
        "faq": [
            ("¿Cuántos lúmenes necesito para 100 pulgadas?", "A oscuras, con unos 500 a 700 lúmenes ANSI basta. En un salón con algo de luz, entre 1.500 y 2.500, y con mucha luz, más de 3.000."),
            ("¿Qué es la ganancia de una pantalla?", "Cuánto refleja hacia el espectador comparado con una superficie blanca mate, que vale 1. Una ganancia de 1,3 da un 30 % más de brillo de frente, pero menos desde los lados."),
            ("¿Son iguales los lúmenes ANSI y los ISO?", "Se miden de forma parecida y dan valores similares. Desconfía de los proyectores baratos que anuncian miles de lúmenes sin decir cuáles."),
        ],
        "relacionadas": ["tamano-imagen-proyector", "consumo-proyector-anual", "lux-a-lumenes", "distancia-ideal-television"],
    },
    {
        "slug": "coste-web-anual-dominio-hosting",
        "titulo": "Cuánto cuesta tener una web al año",
        "titulo_seo": "Coste anual de una web: dominio, hosting, plantilla, plugins y mantenimiento",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Suma lo que cuesta mantener una web al año y al mes: dominio, hosting, plantilla, plugins o licencias, correo y mantenimiento, el primer año y los siguientes.",
        "palabras": ["cuanto cuesta tener una web", "coste anual pagina web", "precio dominio y hosting al año", "coste mantener web", "cuanto cuesta una web al mes", "gastos de una pagina web", "coste wordpress al año"],
        "intro": "Pon lo que pagas (o vas a pagar) por cada parte de la web. Usa los precios de renovación, no los de oferta del primer año, para ver lo que te costará de verdad. Deja a 0 lo que no tengas.",
        "campos": [
            {"id": "dom", "etiqueta": "Dominio (renovación al año)", "valor": 15, "unidad": "€/año", "min": 0, "paso": "any"},
            {"id": "host", "etiqueta": "Hosting", "valor": 8, "unidad": "€/mes", "min": 0, "paso": "any"},
            {"id": "pla", "etiqueta": "Plantilla o diseño (pago único)", "valor": 60, "unidad": "€", "min": 0, "paso": "any"},
            {"id": "anos", "etiqueta": "Años que piensas usar ese diseño", "valor": 3, "unidad": "años", "min": 1, "paso": 1},
            {"id": "lic", "etiqueta": "Plugins, licencias y extensiones", "valor": 50, "unidad": "€/año", "min": 0, "paso": "any"},
            {"id": "mail", "etiqueta": "Correo profesional", "valor": 0, "unidad": "€/mes", "min": 0, "paso": "any"},
            {"id": "mant", "etiqueta": "Mantenimiento o soporte", "valor": 0, "unidad": "€/mes", "min": 0, "paso": "any"},
            {"id": "otros", "etiqueta": "Otros gastos (copias de seguridad, CDN, imágenes…)", "valor": 0, "unidad": "€/año", "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var dom = +v.dom || 0, host = +v.host || 0, pla = +v.pla || 0, an = Math.round(+v.anos), lic = +v.lic || 0, mail = +v.mail || 0, mant = +v.mant || 0, ot = +v.otros || 0;
if (!(an >= 1)) return "Pon cuántos años vas a usar el diseño (1 o más).";
var fijo = dom + host * 12 + lic + mail * 12 + mant * 12 + ot, anual = fijo + pla / an;
if (!(anual > 0)) return "Pon al menos un gasto.";
var partes = [["Dominio", dom], ["Hosting", host * 12], ["Diseño (repartido)", pla / an], ["Plugins y licencias", lic], ["Correo", mail * 12], ["Mantenimiento", mant * 12], ["Otros", ot]];
var mx = partes.slice().sort(function (a, b) { return b[1] - a[1]; })[0];
return [["Coste medio al año", anual, "eur"], ["Coste medio al mes", anual / 12, "eur"], ["Primer año (con el diseño entero)", fijo + pla, "eur"],
  ["Cada año siguiente (sin volver a pagar el diseño)", fijo, "eur"], ["Total en " + an + " años", fijo * an + pla, "eur"],
  ["Lo que más pesa", mx[0] + " (" + Math.round(mx[1] / anual * 100) + " %)", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se pasan todos los gastos a euros al año y se suman. El diseño o la plantilla, que se paga una vez, se reparte entre los años que lo vas a usar:</p>
<code class="formula">gasto fijo al año = dominio + hosting × 12 + licencias + correo × 12 + mantenimiento × 12 + otros<br>coste medio al año = gasto fijo + diseño ÷ años de uso<br>primer año = gasto fijo + diseño entero</code>
<h2>Ejemplo</h2>
<p>Una web con dominio de 15 € al año, hosting de 8 € al mes, una plantilla de 60 € para 3 años y 50 € de plugins cuesta 161 € fijos al año, más 20 € del diseño repartido: <strong>181 € al año</strong>, unos 15 € al mes. El primer año pagas 221 € y en 3 años, 543 €. Lo que más pesa es el hosting, con 96 € (el 53 %).</p>
<h2>Cómo interpretarlo</h2>
<p>Muchos dominios y alojamientos tienen un precio muy bajo el primer año y luego renuevan al doble o al triple: compara siempre el precio de renovación. Si no sabes mantener la web tú mismo, el mantenimiento (actualizaciones, copias y seguridad) suele ser el gasto más alto. Una web hecha a medida por una agencia cuesta mucho más al principio; ponlo en «Plantilla o diseño».</p>
""",
        "faq": [
            ("¿Cuánto cuesta un dominio .es o .com?", "Depende del registrador. Fíjate en el precio de renovación, que es el que pagarás cada año, y en si incluye la protección de datos del titular."),
            ("¿El IVA está incluido?", "Usa los precios con IVA si eres un particular. Si eres una empresa o un autónomo y te deduces el IVA, usa los precios sin IVA."),
            ("¿Merece la pena un constructor de webs todo incluido?", "Pon su cuota mensual en hosting y deja el resto a 0 salvo el dominio si no va incluido. Suelen ser más caros que un hosting básico, pero no necesitas plantilla ni mantenimiento."),
        ],
        "relacionadas": ["trafico-web-hosting", "tarifa-mantenimiento-web", "peso-imagen-web"],
    },
    {
        "slug": "ancho-banda-pantalla-hdmi",
        "titulo": "Calculadora de ancho de banda de vídeo: ¿qué HDMI o DisplayPort necesito?",
        "titulo_seo": "Ancho de banda de vídeo según resolución, Hz y bits de color: qué HDMI o DisplayPort hace falta",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula el ancho de banda que necesita una pantalla según la resolución, los hercios y la profundidad de color, y si basta con HDMI 2.0, 2.1 o DisplayPort.",
        "palabras": ["ancho de banda hdmi", "que hdmi necesito", "hdmi 2.1 o 2.0", "4k 120hz hdmi", "displayport 1.4 ancho de banda", "calculadora ancho de banda video", "4k 144hz que cable", "gbps resolucion hz"],
        "intro": "Elige la resolución de la pantalla, pon los hercios y elige la profundidad de color y el submuestreo de croma. Verás los Gbps que hacen falta y qué conexiones lo aguantan sin compresión.",
        "campos": [
            {"id": "r", "etiqueta": "Resolución", "tipo": "opciones", "valor": "3840x2160",
             "opciones": [("1920x1080", "1920 × 1080 (Full HD)"), ("2560x1440", "2560 × 1440 (QHD)"), ("3440x1440", "3440 × 1440 (ultrapanorámico)"), ("3840x2160", "3840 × 2160 (4K UHD)"), ("5120x1440", "5120 × 1440 (superpanorámico)"), ("5120x2880", "5120 × 2880 (5K)"), ("7680x4320", "7680 × 4320 (8K)")]},
            {"id": "hz", "etiqueta": "Frecuencia de refresco", "valor": 120, "paso": "any", "min": 1, "unidad": "Hz"},
            {"id": "b", "etiqueta": "Profundidad de color", "tipo": "opciones", "valor": "10", "opciones": [("8", "8 bits por canal (SDR)"), ("10", "10 bits por canal (HDR)"), ("12", "12 bits por canal")]},
            {"id": "c", "etiqueta": "Submuestreo de croma", "tipo": "opciones", "valor": "444", "opciones": [("444", "RGB / 4:4:4 (sin pérdida, para PC)"), ("422", "4:2:2"), ("420", "4:2:0 (habitual en vídeo)")]},
        ],
        "calculo": r"""
var p = String(v.r).split("x"), H = +p[0], V = +p[1], hz = +v.hz, b = +v.b, c = String(v.c);
if (!(H > 0 && V > 0)) return "Elige una resolución.";
if (!(hz > 0)) return "Pon la frecuencia de refresco.";
if (hz * 460e-6 >= 0.9) return "Esa frecuencia es demasiado alta para calcularla con este método.";
var bpp = b * (c === "444" ? 3 : c === "422" ? 2 : 1.5);
var Vt = Math.ceil(V / (1 - hz * 460e-6)), Ht = H + 80, clk = Ht * Vt * hz, gbps = clk * bpp / 1e9, bruto = H * V * hz * bpp / 1e9;
var L = [["HDMI 1.4 (8,16 Gbps útiles)", 8.16], ["HDMI 2.0 (14,4 Gbps útiles)", 14.4], ["HDMI 2.1 FRL de 48 Gbps (42,67 útiles)", 42.67],
  ["DisplayPort 1.2 HBR2 (17,28 Gbps útiles)", 17.28], ["DisplayPort 1.4 HBR3 (25,92 Gbps útiles)", 25.92], ["DisplayPort 2.1 UHBR10 (38,69 Gbps útiles)", 38.69], ["DisplayPort 2.1 UHBR20 (77,37 Gbps útiles)", 77.37]];
var r = [["Ancho de banda necesario (Gbps)", gbps, "num"]], min = null;
L.forEach(function (x) { if (!min && x[0].indexOf("HDMI") === 0 && gbps <= x[1]) min = x[0]; });
r.push(["HDMI mínimo sin compresión", min ? min.split(" (")[0] : "Ninguno: hace falta DSC o bajar Hz, bits o croma", "texto"]);
L.forEach(function (x) { r.push([x[0], gbps <= x[1] ? "Sí (usa el " + Math.round(gbps / x[1] * 100) + " %)" : "No sin DSC", "texto"]); });
r.push(["Reloj de píxel (MHz)", clk / 1e6, "num"], ["Datos de imagen sin márgenes (Gbps)", bruto, "num"], ["Bits por píxel", bpp, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una pantalla recibe cada segundo todos sus píxeles tantas veces como hercios tiene, más unos pequeños márgenes de sincronización (el «blanking»). La calculadora usa los márgenes reducidos del estándar VESA CVT-RB2, que es el que suelen usar los monitores de PC:</p>
<code class="formula">bits por píxel = bits por canal × 3 (4:4:4), × 2 (4:2:2) o × 1,5 (4:2:0)<br>píxeles por línea = horizontal + 80 · líneas = vertical ÷ (1 − Hz × 460 µs)<br>ancho de banda = píxeles por línea × líneas × Hz × bits por píxel</code>
<p>Después se compara con la capacidad útil de cada conexión, que es menor que la anunciada por la codificación de la señal: HDMI 1.4 y 2.0 y DisplayPort 1.x pierden un 20 % (8b/10b), HDMI 2.1 un 11 % (16b/18b) y DisplayPort 2.1 un 3 % (128b/132b).</p>
<h2>Ejemplo</h2>
<p>Un monitor 4K a 120 Hz con color de 10 bits en RGB necesita unos <strong>32,3 Gbps</strong>. No cabe en HDMI 2.0 (14,4) ni en DisplayPort 1.4 (25,92) sin compresión, pero sí en <strong>HDMI 2.1</strong> (usa el 76 %) y en DisplayPort 2.1. El mismo monitor a 60 Hz y 8 bits necesita unos 12,5 Gbps y le basta HDMI 2.0.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la conexión no llega, la tarjeta gráfica y la pantalla pueden usar DSC (Display Stream Compression), una compresión casi imperceptible que permite, por ejemplo, 4K a 144 Hz por DisplayPort 1.4. También se puede bajar a 4:2:2 o 4:2:0, que en vídeo no se nota pero en PC difumina el texto de color. Los televisores usan márgenes algo mayores (temporización CTA-861), así que necesitan un poco más. El cable también cuenta: para 48 Gbps hace falta un cable HDMI certificado Ultra High Speed.</p>
""",
        "faq": [
            ("¿Qué HDMI necesito para 4K a 120 Hz?", "HDMI 2.1. Con 10 bits en RGB hacen falta unos 32 Gbps, más del doble de lo que da HDMI 2.0. Con HDMI 2.0 solo se llega a 4K 120 Hz con 4:2:0 y 8 bits."),
            ("¿DisplayPort 1.4 aguanta 4K a 144 Hz?", "Solo con compresión DSC o bajando a 4:2:2 con 8 bits. Sin comprimir, 4K a 144 Hz y 10 bits pide unos 39 Gbps y DisplayPort 1.4 da 25,92."),
            ("¿El cable importa o solo el puerto?", "Importan los dos. Un puerto HDMI 2.1 con un cable antiguo de alta velocidad se queda en 18 Gbps. Busca cables Ultra High Speed para HDMI 2.1 y cables DP80 para UHBR20."),
        ],
        "relacionadas": ["ppi-pantalla", "fps-a-milisegundos", "pulgadas-pantalla", "bitrate-streaming-obs"],
    },
    {
        "slug": "consumo-nas-anual",
        "titulo": "Cuánta luz gasta un NAS encendido todo el año",
        "titulo_seo": "Consumo de un NAS: kWh y euros al año según los discos y la hibernación",
        "categoria": "tecnologia-e-informatica",
        "descripcion": "Calcula los kWh y lo que cuesta al año un NAS encendido las 24 horas según los discos, su consumo girando y en reposo, y las horas de hibernación.",
        "palabras": ["cuanto gasta un nas", "consumo nas al año", "consumo nas synology", "nas gasta mucha luz", "consumo disco duro nas", "hibernacion discos nas ahorro", "coste electrico nas"],
        "intro": "Pon el consumo del NAS sin discos (viene en su ficha), cuántos discos tiene, lo que gasta cada disco girando y en reposo (en la ficha del disco) y cuántas horas al día están girando.",
        "campos": [
            {"id": "b", "etiqueta": "Consumo del NAS sin discos", "valor": 10, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Un NAS doméstico de 2 a 4 bahías suele gastar de 5 a 15 W sin contar los discos; uno con procesador de PC, de 15 a 30 W."},
            {"id": "n", "etiqueta": "Número de discos", "valor": 4, "paso": 1, "min": 0},
            {"id": "wa", "etiqueta": "Consumo de cada disco girando", "valor": 5, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Discos de 3,5″: de 3 a 8 W según el modelo. SSD: de 1 a 3 W."},
            {"id": "wr", "etiqueta": "Consumo de cada disco en reposo (hibernando)", "valor": 0.8, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "h", "etiqueta": "Horas al día con los discos girando", "valor": 10, "paso": "any", "min": 0, "max": 24, "unidad": "h",
             "ayuda": "Si no tienes activada la hibernación de los discos, pon 24."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var b = +v.b, n = Math.round(+v.n), wa = +v.wa, wr = +v.wr || 0, h = +v.h, p = +v.p;
if (!(b >= 0) || !(n >= 0) || !(wa >= 0) || wr < 0) return "Los consumos y el número de discos no pueden ser negativos.";
if (!(b + n * wa > 0)) return "Pon el consumo del NAS o de los discos.";
if (!(h >= 0 && h <= 24)) return "Las horas al día tienen que estar entre 0 y 24.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var pa = b + n * wa, pr = b + n * wr, kd = (pa * h + pr * (24 - h)) / 1000, k = kd * 365, k24 = pa * 24 * 365 / 1000;
var r = [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Coste al mes", k * p / 12, "eur"], ["Potencia con los discos girando (W)", pa, "num"],
  ["Potencia con los discos en reposo (W)", pr, "num"], ["Potencia media (W)", kd * 1000 / 24, "num"], ["De eso, los discos (kWh al año)", n * (wa * h + wr * (24 - h)) * 365 / 1000, "num"]];
if (h < 24) r.push(["Lo que ahorras al año con la hibernación", (k24 - k) * p, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">potencia girando = NAS sin discos + discos × vatios girando<br>potencia en reposo = NAS sin discos + discos × vatios en reposo<br>kWh al año = (potencia girando × horas + potencia en reposo × (24 − horas)) ÷ 1.000 × 365</code>
<p>Un NAS está encendido todo el año, así que lo que cuenta es su consumo medio, no el máximo. Los discos mecánicos gastan bastante mientras giran, aunque no se esté leyendo ni escribiendo nada. Si activas la hibernación, se paran tras un rato sin uso y gastan menos de 1 W cada uno.</p>
<h2>Ejemplo</h2>
<p>Un NAS de 10 W con 4 discos de 5 W girando 10 horas al día y a 0,8 W en reposo el resto: 30 W × 10 h + 13,2 W × 14 h = 484,8 Wh al día, 177 kWh al año. A 0,15 €/kWh, <strong>unos 26,54 € al año</strong>. Sin hibernación, con los discos siempre girando, serían 263 kWh y 39,42 €.</p>
<h2>Cómo interpretarlo</h2>
<p>La hibernación ahorra luz y ruido, pero cada arranque de los discos tarda unos segundos y los desgasta un poco: si el NAS se usa a todas horas, puede no compensar. Los discos con más capacidad suelen gastar lo mismo que los pequeños, así que pocos discos grandes gastan menos que muchos pequeños para la misma capacidad. Si quieres ver el consumo real, mídelo con un enchufe medidor durante unos días.</p>
""",
        "faq": [
            ("¿Cuánta luz gasta un NAS al año?", "Uno doméstico de 2 a 4 discos gasta normalmente entre 100 y 300 kWh al año, de 15 a 45 € a 0,15 €/kWh."),
            ("¿Merece la pena la hibernación de los discos?", "Si el NAS pasa muchas horas sin uso, sí: con 4 discos de 5 W que pasan 10 horas al día parados se ahorran unos 60 kWh al año, unos 9 €. Si se usa todo el día, los arranques constantes no compensan."),
            ("¿Gastan menos los SSD en un NAS?", "Sí: un SSD gasta de 1 a 3 W frente a los 3-8 W de un disco mecánico, pero cuesta mucho más por terabyte."),
        ],
        "relacionadas": ["almacenamiento-nas-anios", "coste-electrico-servidor", "consumo-router-wifi-anual", "coste-por-tb-disco"],
    },
]

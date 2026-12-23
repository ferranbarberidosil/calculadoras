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
]

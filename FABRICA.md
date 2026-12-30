# La fábrica: instrucciones para Claude

Estas son las instrucciones para Claude (o para cualquier IA que trabaje en este proyecto). **Modo actual: publicación directa.** Desde el 18/12/2026 Ferran ha pedido publicar las calculadoras nuevas sin revisión previa: **no** les pongas `"revisar": True`. Para que no se cuele ningún error, `probar.py` tiene que salir bien y tienes que comprobar a mano al menos un resultado de cada calculadora. Si Ferran vuelve a pedir que se revisen, se usa el sistema de "Revisión y aprobación". Úsalas cuando el usuario pida "sigue la fábrica", "añade calculadoras" o algo parecido, o cuando se ejecute la tarea programada de la fábrica.

## Objetivo

**Pausa por AdSense (30/12/2026):** AdSense ha rechazado la web por «contenido de poco valor». Ferran ha pedido que **no se creen calculadoras nuevas** hasta que AdSense apruebe la web: solo se mejoran las que ya existen (ejemplos resueltos, FAQ útiles, títulos y descripciones). No reactives la fábrica sin que él lo pida.

**Objetivo de Ferran (22/12/2026):** llegar a **100 calculadoras en cada categoría**, una categoría tras otra, empezando por **Ahorro e inversión**. Cuando una categoría llegue a 100, sigue con la que tenga menos calculadoras. Las ideas de la categoría en curso están en `ideas-ferran.md` y tienen prioridad.

**Apartados nuevos (23/12/2026):** Ferran ha pedido más apartados como «Día a día». Se han creado Ciencia, Tecnología e informática, Cocina y recetas, Deporte y entrenamiento y Jardín y campo (en `config.py`). Las calculadoras que ya existen **no se mueven** de apartado. Los nuevos se llenan con calculadoras nuevas, empezando por el que tenga menos, con las ideas de `ideas-ferran.md`. Cada apartado nuevo va en su propio archivo de `calculadoras/` (por ejemplo `ciencia.py`). Un apartado sin calculadoras no sale en la web hasta que tenga la primera.

Hay que ampliar la web con calculadoras útiles que la gente busque en Google, sin perder calidad. Es mejor tener pocas calculadoras correctas que muchas con errores.

## El ciclo automático (una tanda)

0. **Avisar de que empiezas.** Ejecuta `python3 fabrica.py --empezar`, haz commit y push. Así el panel muestra "Trabajando ahora". Al terminar la tanda, haz el paso 8.
1. **Mirar qué funciona.** Si en `datos/` hay exportaciones de Google Search Console (CSV de "Páginas" y "Consultas"), léelas. Fíjate en:
   - las páginas con más clics e impresiones;
   - las búsquedas con muchas impresiones que no tienen una calculadora exacta.
2. **Rellenar la cola.** Abre `cola.md`. Si quedan menos de 15 pendientes, añade al final ideas nuevas:
   - variantes de las que más funcionan (otros países hispanohablantes, casos concretos, calculadoras complementarias);
   - si todavía no hay datos, lo que más se busca en cada categoría.
   Si una búsqueda de los datos encaja mejor que lo que hay en la cola, súbela arriba. No repitas ningún `slug` que ya exista en `calculadoras/`.
3. **Elegir la tanda.** Coge las **15 primeras** pendientes: primero las de `ideas-ferran.md`, que las ha pedido Ferran y tienen prioridad, y después las de `cola.md`. Al hacer una de `ideas-ferran.md`, táchala allí (`- [x]`) y apúntala también en "Hechas" de `cola.md`.
4. **Comprobar los datos oficiales.** Si una calculadora depende de leyes, tramos fiscales, tipos o cotizaciones, busca la fuente oficial vigente: agencia tributaria, seguridad social o banco central del país. Pon en el texto la fuente y el año. Si no encuentras una fuente oficial, sáltala, déjala en la cola con la nota `(sin fuente)` y pasa a la siguiente.
5. **Escribirlas.** Añádelas al final de la lista del archivo de su categoría, en `calculadoras/`, con el mismo formato que las demás:
   - `slug` en minúsculas con guiones, con las palabras que la gente busca (`sueldo-neto-mexico`);
   - `titulo` claro; `descripcion` de menos de 160 caracteres; `palabras` para el buscador;
   - `intro`, `explicacion` (qué hace, la fórmula y cómo se interpretan los resultados) y de 2 a 4 `faq` reales;
   - `calculo` en JavaScript. Recibe `v` con los valores de los campos y devuelve una lista `[etiqueta, valor, formato]`, o un texto de aviso si los datos no sirven. Formatos: `eur`, `eur0`, `pct`, `num`, `int`, `anios`, `meses`, `dias`, `horas` y `texto`. Tipos de campo: `numero`, `fecha` (valor `"hoy"` para la fecha actual), `opciones` y `texto` (texto libre, por ejemplo una lista de números o un número romano; admite `ejemplo` como texto de muestra);
   - `relacionadas`: de 2 a 4 slugs que ya existan;
   - `"revisar": True` solo si el modo actual es de revisión (ahora **no**, ver arriba). Con esa marca, la calculadora queda como borrador en `docs/revision/`.
   Para calculadoras de otros países, pon la moneda local en `unidad` (MXN, ARS, COP…). Si hace falta una categoría nueva, añádela en `config.py`.
6. **Revisar.** Ejecuta `python3 probar.py`: todas tienen que salir `ok`. De cada calculadora nueva, calcula a mano un resultado y comprueba que coincide. Si alguna falla y no la puedes arreglar, quítala y déjala en la cola.
7. **Dejar para revisar.** Ejecuta `python3 fabrica.py`, mueve las hechas a "Hechas" en `cola.md` (formato `- [x] slug — publicada el AAAA-MM-DD`), añade una línea a `registro.md` y sube los cambios a GitHub en la rama `main`:
   `git add -A && git commit -m "Fábrica: N calculadoras nuevas" && git push`
   Los borradores aparecen en el panel (`/fabrica/`), en el apartado "Para revisar". No salen en la web, ni en el sitemap, ni en Google.
8. **Avisar de que terminas.** Ejecuta `python3 fabrica.py --terminar`, haz commit y push, aunque la tanda haya acabado con errores.
9. **Informar.** Resume qué calculadoras has dejado para revisar, con el enlace al panel: https://todocalcula.es/fabrica/

## Revisión y aprobación (solo cuando Ferran lo pida)

- **Aprobar**: cuando Ferran diga que aprueba una o todas, quita `"revisar": True` de esas calculadoras, ejecuta `probar.py` y `fabrica.py`, y súbelo. Entonces se publican en la web y en el sitemap.
- **Cambios**: si pide cambios, aplícalos y deja la calculadora con `"revisar": True` para que la vuelva a mirar.
- **Rechazar**: si no la quiere, bórrala del archivo de su categoría y apúntala en `cola.md` como `- [x] slug — descartada`.
- Nunca quites `"revisar": True` sin su aprobación expresa.

## Reglas de calidad

- **No edites nunca la carpeta `docs/` a mano**: `fabrica.py` la borra y la crea de nuevo cada vez. El dominio, el ads.txt y los códigos de AdSense y Analytics se configuran en `config.py` (`DOMINIO`, `ADS_TXT` y `ANALYTICS_HTML`).

- No copies textos de otras webs: escribe siempre desde cero.
- Ninguna cifra legal sin una fuente oficial vigente.
- Nada de relleno: cada calculadora tiene que responder a una pregunta concreta.
- Cada campo tiene que tener un nombre que cualquiera entienda ("Radio", "Altura", "Sueldo bruto anual"); nunca "Medida A" ni "Valor 1". Si el significado de un campo cambia según una opción, usa `"segun"`. Por ejemplo, `"segun": {"fig": {"cilindro": "Radio", "cubo": None}}` cambia el nombre del campo, y `None` lo oculta. Si hay unidades, deja elegirlas o indícalas en `unidad`.
- No publiques nada si `probar.py` falla.
- Gasta pocos recursos: no vuelvas a leer archivos que no necesitas y no regeneres lo que ya está bien.

# La fábrica: instrucciones para Claude

Estas son instrucciones para Claude (o para cualquier IA que trabaje en este proyecto). Úsalas cuando el usuario pida "sigue la fábrica", "añade calculadoras" o algo similar.

## Objetivo

Hay que ampliar la web con calculadoras útiles que la gente busque en Google, sin perder calidad. Es mejor tener pocas calculadoras correctas que muchas con errores.

## El proceso (repítelo en cada tanda)

1. **Mirar qué funciona.** Si en la carpeta `datos/` hay exportaciones de Google Search Console (CSV de "Páginas" y "Consultas"), léelas. Busca:
   - las páginas con más clics e impresiones;
   - las búsquedas con muchas impresiones pero sin una calculadora exacta para ellas.
   Si no hay datos, empieza por las calculadoras más buscadas de cada categoría.
2. **Pensar calculadoras parecidas.** Por cada calculadora que funcione, piensa en:
   - variantes por país hispanohablante (España, México, Argentina, Colombia, Chile, Perú…) cuando la normativa cambie de un país a otro;
   - variantes por caso concreto ("hipoteca a 40 años", "sueldo neto con 14 pagas"…);
   - calculadoras complementarias que respondan a la siguiente pregunta del usuario.
   Descarta lo que ya existe: revisa los `slug` de `calculadoras/`.
3. **Comprobar los datos oficiales.** Si una calculadora depende de leyes, tramos fiscales, tipos o cotizaciones, busca la fuente oficial vigente (agencia tributaria, seguridad social, banco central del país). Cita la fuente y el año en el texto. Si no encuentras una fuente oficial, no hagas la calculadora.
4. **Escribirlas.** Añádelas en el archivo de su categoría dentro de `calculadoras/`, con el mismo formato que las demás:
   - `slug` en minúsculas con guiones, con las palabras que la gente busca (`sueldo-neto-mexico`);
   - `titulo` claro; `descripcion` de menos de 160 caracteres;
   - `intro`, `explicacion` (que diga qué hace, la fórmula y cómo se interpretan los resultados) y entre 2 y 4 `faq` reales;
   - `calculo` en JavaScript: recibe `v` con los valores de los campos y devuelve una lista `[etiqueta, valor, formato]` o, si los datos no sirven, un texto de aviso. Los formatos posibles son: `eur`, `eur0`, `pct`, `num`, `int`, `anios`, `meses`, `dias`, `horas` y `texto`;
   - `relacionadas`: de 2 a 4 slugs que ya existan.
   Para otros países, añade un campo de moneda o ajusta la `unidad` (MXN, ARS, COP…).
5. **Revisar.** Ejecuta `python3 probar.py`. Todas las calculadoras tienen que salir `ok`. Calcula a mano uno de los resultados de cada calculadora nueva y comprueba que coincide.
6. **Publicar.** Ejecuta `python3 fabrica.py` y sube los cambios a GitHub (`git add -A && git commit -m "Nuevas calculadoras" && git push`). El `sitemap.xml` se actualiza solo; Google lo vuelve a leer por su cuenta.
7. **Informar.** Resume al usuario qué calculadoras has añadido y por qué.

## Reglas de calidad

- No copies textos de otras webs: escribe siempre los textos desde cero.
- Ninguna cifra legal sin fuente oficial vigente.
- Nada de relleno: cada calculadora tiene que resolver una pregunta concreta.
- Tandas de 10 a 30 calculadoras. Que `probar.py` pase antes de publicar.

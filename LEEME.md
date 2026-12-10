# Web de calculadoras + fábrica

Es una web estática de calculadoras en español, pensada para atraer visitas desde Google. Se publica gratis en GitHub Pages.

## Qué hay en cada carpeta

| Carpeta / archivo | Para qué sirve |
|---|---|
| `calculadoras/` | Las calculadoras. Cada archivo `.py` contiene una lista de calculadoras de una categoría. |
| `assets/` | El diseño (CSS), el motor de cálculo (`app.js`) y el buscador. |
| `config.py` | El nombre de la web, la dirección y las categorías. **Cámbialo antes de publicar.** |
| `fabrica.py` | Genera la web en `docs/`: páginas, portada, categorías, `sitemap.xml` y `robots.txt`. |
| `probar.py` | Prueba todas las fórmulas con Node.js y avisa si alguna falla. |
| `docs/` | La web ya generada. Es lo que publica GitHub Pages. |
| `FABRICA.md` | Las instrucciones para que Claude añada calculadoras nuevas por su cuenta. |

## Publicarla en GitHub Pages (una sola vez)

1. Crea un repositorio nuevo en GitHub, por ejemplo `calculadoras`.
2. En `config.py`, cambia `BASE_URL` por `https://TU-USUARIO.github.io/calculadoras`. Si quieres, cambia también `SITE_NAME`.
3. Ejecuta `python3 fabrica.py` para volver a generar `docs/` con tu dirección.
4. Sube toda la carpeta al repositorio.
5. En GitHub, ve a **Settings → Pages**. En "Build and deployment", elige **Deploy from a branch**, la rama `main` y la carpeta **`/docs`**. Guarda.
6. Al cabo de uno o dos minutos, la web estará en tu dirección.

## Que Google la encuentre (y ver las visitas)

1. Entra en [Google Search Console](https://search.google.com/search-console) y añade la propiedad con tu dirección (tipo "Prefijo de la URL").
2. Elige verificar con **etiqueta HTML**. Copia solo el valor de `content="..."` en `GOOGLE_VERIFICATION` dentro de `config.py`. Después genera la web y súbela.
3. En **Sitemaps**, envía `sitemap.xml`.
4. Search Console te enseña cada día los clics que llegan desde Google, separados por página y por búsqueda. Hace el papel del "dashboard" del vídeo.

## Añadir calculadoras

Pídeselo a Claude con algo como *"sigue FABRICA.md y añade 20 calculadoras nuevas"*. Si prefieres hacerlo a mano, copia una calculadora parecida dentro de `calculadoras/`, cámbiala y ejecuta:

```
python3 probar.py
python3 fabrica.py
```

Después sube los cambios a GitHub.

## Ganar dinero (cuando tenga visitas)

- **Anuncios:** solicita Google AdSense cuando la web tenga algo de tráfico y pega su código en `ANALYTICS_HTML` de `config.py`, o en la plantilla.
- **Afiliación:** añade enlaces a bancos, brókers o comparadores en las calculadoras que encajen (hipoteca, inversión, préstamos).

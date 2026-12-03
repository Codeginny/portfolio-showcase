# Mi Portfolio — Análisis UX/UI

Mi portfolio profesional: **14 casos de estudio** de producto, desarrollo full-stack, diseño UX/UI y datos, contados en primera persona con capturas anotadas, decisiones, métricas y dashboards con datos reales.

> Este repositorio es la presentación del portfolio: muestra cómo quedó, qué hace, el análisis UX/UI que le hice al propio sitio y los cambios que apliqué después. El código está en un repositorio privado.

**En este README:** [Cómo se ve](#cómo-se-ve) · [Análisis UX/UI](#análisis-uxui) · [Cambios aplicados](#cambios-aplicados) · [Auditoría SEO](#auditoría-seo) · [Funciones](#funciones) · [Stack](#stack)

---

## Cómo se ve

### Portada
Un titular de cuatro palabras resume el perfil y, al lado, la tarjeta con foto, rol, modalidad y descarga del CV. Fondo oscuro con formas líquidas y el degradado naranja → rosa → violeta → celeste que identifica a todo el sitio.

![Portada del portfolio](capturas/01-inicio.png)

### Elegí por dónde empezar
Debajo de la portada, un único selector separa el trabajo en **Desarrollo & Diseño UX/UI** y **Producto, Proyectos & Datos**; cada recorrido se despliega con sus proyectos.

![Selector de recorridos](capturas/03-inicio-recorridos.png)

### Marcas
Dos carruseles con los logos de las marcas con las que trabajé, todos en blanco para que ninguno le gane al resto.

![Carrusel de marcas](capturas/04-inicio-marcas.png)

### Contacto
Una propuesta directa, mail y WhatsApp a la vista y un formulario de cuatro campos con el botón en el degradado del sitio.

![Sección de contacto](capturas/05-contacto.png)

### Menú lateral
El ícono de menú abre un panel con las cinco secciones y la actual resaltada; la cruz conserva el mismo degradado.

![Menú lateral abierto](capturas/06-menu-lateral.png)

### Proyectos
Grilla filtrable por recorrido. Cada tarjeta lleva la portada con la identidad de marca de su proyecto.

![Grilla de proyectos](capturas/07-proyectos.png)

### Cada ficha, un caso de estudio
El gancho del caso primero y, enseguida, los botones para ver la demo, el código o el archivo de Figma. Al costado, tipo, rol, estado y stack.

![Encabezado de una ficha](capturas/08-ficha-encabezado.png)

Los casos de producto muestran PRD, historias con criterios en Gherkin, backlog priorizado con RICE y árbol de métricas:

![Parte de producto de Vértice](capturas/09-ficha-producto.png)

Cinco proyectos tienen un dashboard con datasets públicos reales, en la paleta de cada marca y con recortes anotados:

![Dashboard de Pulso](capturas/10-ficha-dashboard.png)

Y los de gestión, el cronograma real, la matriz RACI, el registro de riesgos y el informe semanal:

![Cronograma de L-Tech PMO](capturas/11-ficha-gantt.png)

Cada ficha cierra con una sección de **Seguridad**: qué cuidé para que el proyecto no se pueda romper ni abusar (autenticación, validación, límites de intentos, datos ficticios en las demos).

![Sección de seguridad de L-Tech PMO](capturas/18-ficha-seguridad.png)

### Educación y experiencia

![Educación](capturas/12-educacion.png)

![Experiencia](capturas/13-experiencia.png)

### En el celular
Todo el sitio se adapta a 390 px: navegación apilada, menú lateral, fichas y formulario a todo el ancho.

![Portada, menú, ficha y contacto en el celular](capturas/celular.png)

---

## Análisis UX/UI

Revisé el sitio terminado como lo haría con el producto de un cliente: qué decisiones funcionan, por qué y qué cambiar. Las capturas de esta sección son de **la versión analizada**, antes de los cambios.

**Cómo leer las capturas:** las etiquetas con el **degradado del portfolio** marcan lo que funciona; las **celestes**, las oportunidades de mejora.

### Resumen

| | Hallazgo | Impacto | Prioridad | Estado |
|---|---|---|---|---|
| ✅ | El perfil se entiende en cinco segundos: titular de cuatro palabras + tarjeta con rol, modalidad y CV | Alto | — | — |
| ✅ | Una sola acción principal por pantalla, siempre con el degradado (Contactame, Descargar CV, Enviar mensaje) | Alto | — | — |
| ✅ | Las fichas ponen la demo y el código arriba: no hace falta leer el caso entero para probar el proyecto | Alto | — | — |
| 🔷 | La elección de recorrido aparece dos veces en el inicio (tarjetas y selector 01/02) | Medio | Alta | ✔ Resuelto |
| 🔷 | Al abrir el menú lateral, la página se corre y corta el titular | Medio | Alta | ✔ Resuelto |
| 🔷 | Mezcla de idiomas: «HOME» en las fichas, «Product · Project · BI» en el inicio | Bajo | Media | ✔ Resuelto |
| 🔷 | En el celular, cuatro botones grandes empujan el titular fuera de la primera pantalla | Medio | Media | ✔ Resuelto |
| 🔷 | El texto que se escribe solo no tiene versión estática para lectores de pantalla | Bajo | Baja | ✔ Resuelto |

### 1. Portada: jerarquía y primera impresión
El ojo va primero al titular, después a la foto y por último a las acciones. El contacto se distingue del resto de la navegación sólo por el color, sin agregar elementos.

![Análisis de la portada](analisis/a01-portada.png)

### 2. Elegir por dónde empezar
Las tarjetas de áreas son claras y toda la superficie es clickeable. El problema está más abajo: el mismo selector vuelve a aparecer, con etiquetas en inglés.

![Análisis de las tarjetas de áreas](analisis/a02-areas.png)

![Análisis del selector de recorridos](analisis/a03-recorridos.png)

### 3. Contacto: bajar la fricción
Tres vías de contacto y un formulario corto con etiquetas siempre visibles. El único color fuera de la paleta es el verde de WhatsApp: se mantiene porque se reconoce al instante, pero le resta peso al botón principal.

![Análisis del contacto](analisis/a04-contacto.png)

### 4. Navegación lateral
El menú es simple y marca dónde estás. La mejora es técnica: el panel tiene que superponerse en vez de desplazar el contenido.

![Análisis del menú lateral](analisis/a05-menu.png)

### 5. Fichas de proyecto
La ficha responde las preguntas de un recruiter en orden: qué es (gancho), dónde lo pruebo (botones) y con qué está hecho (ficha técnica).

![Análisis de una ficha](analisis/a06-ficha.png)

### 6. Celular
La navegación apilada es cómoda para el pulgar, pero ocupa toda la primera pantalla.

![Análisis de la portada en el celular](analisis/a07-celular.png)

---

## Cambios aplicados

Con el análisis hecho, prioricé los cambios por lo que nota un recruiter que entra al sitio y por el esfuerzo de cada uno. Primero los que se ven en los primeros segundos (portada en el celular, idioma), después la arquitectura de información y al final el menú, que era el único con riesgo de romper algo.

### 1. Portada compacta en el celular
**Qué cambié:** en pantallas de hasta 680 px la portada muestra sólo el botón Proyectos y el titular. Educación, Experiencia, Contacto y la etiqueta «Preparada para el siguiente reto» siguen disponibles en el menú lateral.

**Por qué:** muchos recruiters abren el link desde el celular. Antes, la primera pantalla eran cuatro botones y una etiqueta; el titular, que es lo que presenta el perfil, quedaba abajo. Ahora se ve apenas entra.

![Antes y después de la portada en el celular](cambios/c01-portada-celular.png)

### 2. Un solo selector de recorrido
**Qué cambié:** saqué las tarjetas de áreas que estaban debajo de la portada y dejé el selector «Elegí por dónde empezar», que además despliega los proyectos de cada área. Educación y las marcas pasaron a ir después.

**Por qué:** la misma elección aparecía dos veces seguidas. Eso alarga la página y obliga a decidir dos veces; con un solo punto de entrada la arquitectura queda más clara.

![Antes y después del selector de recorridos](cambios/c02-selector.png)

### 3. Todas las etiquetas en español
**Qué cambié:** «Product · Project · BI» pasó a «Producto · Proyectos · Datos» y la etiqueta vertical de las fichas dice «INICIO» en vez de «HOME».

**Por qué:** un sitio en español con etiquetas sueltas en inglés se lee descuidado, y la consistencia de idioma es un detalle que quien revisa portfolios de UX mira.

![Antes y después de las etiquetas](cambios/c04-etiquetas.png)

### 4. Menú lateral superpuesto
**Qué cambié:** al abrir el menú, el panel entra desde la derecha y queda encima de la página, oscurecida, en lugar de empujar todo el contenido hacia la izquierda.

**Por qué:** el corrimiento cortaba el titular («ISEÑO», «ÓDIGO») y daba sensación de pantalla rota. Superponer el panel mantiene el contexto y se siente más estable.

![Antes y después del menú lateral](cambios/c03-menu.png)

### 5. Texto animado accesible
**Qué cambié:** la frase que se escribe sola debajo del titular ahora tiene una versión completa para lectores de pantalla y, si el sistema tiene activado «reducir movimiento», se muestra fija.

**Por qué:** un lector de pantalla leía letras sueltas a medio escribir, y la animación constante molesta a quien es sensible al movimiento. No cambia lo que ve la mayoría, pero hace el sitio usable para más personas.

---

## Auditoría SEO

Después de los cambios de UX/UI audité el sitio como lo haría un buscador: títulos, descripciones, encabezados, imágenes, indexación, datos estructurados y peso. Prioricé cada hallazgo como crítico, importante o mejora y lo corregí.

| | Hallazgo | Prioridad | Corrección | Estado |
|---|---|---|---|---|
| 🔴 | No había `robots.txt` ni `sitemap.xml` | Crítica | Se generan solos e incluyen todas las fichas | ✔ Resuelto |
| 🔴 | Sin dominio base, canonical ni Open Graph | Crítica | Al compartir un link se ve título, descripción e imagen | ✔ Resuelto |
| 🔴 | Las fichas no tenían descripción y su título mezclaba inglés («\| Projects») | Crítica | Título del caso y descripción tomada de su resumen | ✔ Resuelto |
| 🔴 | El `h1` de cada ficha era «¿Listo para tu próximo proyecto?» | Crítica | El título del caso es el `h1`; el llamado a la acción, `h2` | ✔ Resuelto |
| 🟡 | Todas las páginas tenían la misma descripción | Importante | Una descripción propia por página | ✔ Resuelto |
| 🟡 | Sin datos estructurados | Importante | JSON-LD de persona y de cada caso de estudio | ✔ Resuelto |
| 🟡 | Imágenes sin texto alternativo o con uno genérico | Importante | `alt` descriptivo; vacío sólo en lo decorativo | ✔ Resuelto |
| 🟡 | 56 capturas de más de 500 KB en PNG/JPG | Importante | Pasadas a WebP: de 37,9 MB a 6 MB | ✔ Resuelto |
| 🟢 | Fuentes con pesos sin uso y avisos de conexión innecesarios | Mejora | Menos archivos de fuente por página | ✔ Resuelto |
| 🟢 | Nada pensado para buscadores con IA | Mejora | `llms.txt` con el resumen de cada caso | ✔ Resuelto |

Además borré las imágenes de la plantilla que no se usaban: la carpeta de imágenes bajó de 143 MB a 107 MB.

---

## Funciones

- **Casos de estudio integrales**: problema, decisiones con su porqué, desafíos, métricas y versión 2.0, divididos por área (producto, full-stack, diseño, datos, gestión).
- **Capturas anotadas**: recortes con zoom y etiquetas numeradas en los colores de cada proyecto.
- **Dashboards con datos reales**, citando fuente y licencia de cada dataset.
- **Artefactos de producto y gestión** en la ficha: PRD, Gherkin, RICE, árbol de métricas, Gantt, RACI, riesgos, informe semanal y sistema de diseño.
- **Botones de demo, código y Figma** al principio de cada ficha.
- **Banners HD** en WebP con versión de 1280 px, que se renderizan en el servidor y cargan primero.
- **Filtros por recorrido** en la grilla de proyectos.
- **Sección de seguridad** en cada ficha, con lo que cuida cada proyecto.
- **SEO completo**: títulos y descripciones por página, Open Graph, JSON-LD, sitemap, robots y `llms.txt`.
- **Formulario de contacto**, mail y WhatsApp directo.
- **Contenido en Markdown**: cada caso es un archivo con frontmatter, así se suman proyectos sin tocar código.

## Stack

| | |
|---|---|
| Framework | Next.js 14 (App Router), React 18 |
| Estilos | SCSS modular, con componentes propios para los casos de estudio |
| Contenido | Markdown con frontmatter (gray-matter + remark) |
| Imágenes | WebP y PNG generados con Playwright y Pillow |
| Datos | Python, Pandas, matplotlib, SQL (SQLite) |

## Proyectos que aparecen

Vértice · Pulso · L-Tech PMO · TurnosAR · Visu Hotel · Hybrid-Score · Synthetica Health · Offix · Tradex · Última Milla · Lupa Mayorista · Lunaria · Asistente de postulaciones · Alice vs Zombies

Varios tienen su propio repositorio público en [github.com/Codeginny](https://github.com/Codeginny).

## Cómo se generan las imágenes

```bash
npm install playwright
BASE_URL=http://localhost:3011 node herramientas/capturas.mjs   # capturas/
python3 herramientas/galeria.py                                # capturas/celular.png (necesita Pillow)
python3 herramientas/analizar.py                               # analisis/ (sobre antes/, la versión analizada)
python3 herramientas/antes_despues.py                          # cambios/
```

## Licencia

© 2026 Virginia Ponce. Todos los derechos reservados.

Este repositorio es público sólo para mostrar mi trabajo como portfolio y para evaluación técnica. No se otorga permiso para copiar, modificar, distribuir ni usar este código, total o parcialmente, sin mi autorización por escrito. Ver [LICENSE](LICENSE).

# Portfolio de Virginia Ponce

Mi portfolio profesional: **14 casos de estudio** de producto, desarrollo full-stack, diseño UX/UI y datos, contados en primera persona con capturas anotadas, decisiones, métricas y dashboards con datos reales.

> Este repositorio es la presentación del portfolio: muestra cómo quedó, qué hace y un análisis UX/UI del propio sitio. El código está en un repositorio privado.

**En este README:** [Cómo se ve](#cómo-se-ve) · [Análisis UX/UI](#análisis-uxui) · [Funciones](#funciones) · [Stack](#stack)

---

## Cómo se ve

### Portada
Un titular de cuatro palabras resume el perfil y, al lado, la tarjeta con foto, rol, modalidad y descarga del CV. Fondo oscuro con formas líquidas y el degradado naranja → rosa → violeta → celeste que identifica a todo el sitio.

![Portada del portfolio](capturas/01-inicio.png)

### Dos recorridos
Debajo de la portada, dos tarjetas separan el trabajo en **Desarrollo & Diseño UX/UI** y **Producto, Proyectos & Datos**, cada una con su número, su color y su flecha.

![Tarjetas de las dos áreas](capturas/02-inicio-areas.png)

![Selector de recorridos y marcas](capturas/03-inicio-recorridos.png)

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

### Educación y experiencia

![Educación](capturas/12-educacion.png)

![Experiencia](capturas/13-experiencia.png)

### En el celular

<p>
  <img src="capturas/14-celular-inicio.png" alt="Portada en el celular" width="220" />
  <img src="capturas/15-celular-menu.png" alt="Menú en el celular" width="220" />
  <img src="capturas/16-celular-ficha.png" alt="Ficha en el celular" width="220" />
  <img src="capturas/17-celular-contacto.png" alt="Contacto en el celular" width="220" />
</p>

---

## Análisis UX/UI

Revisé el sitio terminado como lo haría con el producto de un cliente: qué decisiones funcionan, por qué, y qué cambiaría en la próxima versión.

**Cómo leer las capturas:** las etiquetas con el **degradado del portfolio** marcan lo que funciona; las **celestes**, las oportunidades de mejora.

### Resumen

| | Hallazgo | Impacto | Prioridad |
|---|---|---|---|
| ✅ | El perfil se entiende en cinco segundos: titular de cuatro palabras + tarjeta con rol, modalidad y CV | Alto | — |
| ✅ | Una sola acción principal por pantalla, siempre con el degradado (Contactame, Descargar CV, Enviar mensaje) | Alto | — |
| ✅ | Las fichas ponen la demo y el código arriba: no hace falta leer el caso entero para probar el proyecto | Alto | — |
| 🔷 | La elección de recorrido aparece dos veces en el inicio (tarjetas y selector 01/02) | Medio | Alta |
| 🔷 | Al abrir el menú lateral, la página se corre y corta el titular | Medio | Alta |
| 🔷 | Mezcla de idiomas: «HOME» en las fichas, «Product · Project · BI» en el inicio | Bajo | Media |
| 🔷 | En el celular, cuatro botones grandes empujan el titular fuera de la primera pantalla | Medio | Media |
| 🔷 | El texto que se escribe solo no tiene versión estática para lectores de pantalla | Bajo | Baja |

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

### Próxima versión
1. Dejar un solo selector de recorrido en el inicio.
2. Menú lateral superpuesto, sin desplazar la página.
3. Todas las etiquetas en español («INICIO», «Producto · Proyectos · Datos»).
4. En el celular, navegación compacta en un menú y el contacto como único botón grande.
5. Versión estática del texto animado para lectores de pantalla.

---

## Funciones

- **Casos de estudio integrales**: problema, decisiones con su porqué, desafíos, métricas y versión 2.0, divididos por área (producto, full-stack, diseño, datos, gestión).
- **Capturas anotadas**: recortes con zoom y etiquetas numeradas en los colores de cada proyecto.
- **Dashboards con datos reales**, citando fuente y licencia de cada dataset.
- **Artefactos de producto y gestión** en la ficha: PRD, Gherkin, RICE, árbol de métricas, Gantt, RACI, riesgos, informe semanal y sistema de diseño.
- **Botones de demo, código y Figma** al principio de cada ficha.
- **Banners HD** en WebP con versión de 1280 px, que se renderizan en el servidor y cargan primero.
- **Filtros por recorrido** en la grilla de proyectos.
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
BASE_URL=http://localhost:3010 node herramientas/capturas.mjs   # capturas/
python3 herramientas/analizar.py                               # analisis/ (necesita Pillow)
```

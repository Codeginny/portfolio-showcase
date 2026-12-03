# Portfolio de Virginia Ponce

Mi portfolio profesional: **14 casos de estudio** de producto, desarrollo full-stack, diseño UX/UI y datos, contados en primera persona con capturas anotadas, decisiones, métricas y dashboards con datos reales.

> Este repositorio es la presentación del portfolio. El código del sitio vive en un repositorio privado porque la base visual es una plantilla comercial (Arter, de ThemeForest) cuya licencia no permite publicar su código. Todo el contenido, los casos, las capturas, los dashboards y las funciones que se describen abajo son trabajo mío.

## Cómo se ve

### Inicio
Presentación, áreas de trabajo y acceso directo a los proyectos, la educación y la experiencia.

![Inicio del portfolio](capturas/01-inicio.png)

### Proyectos
Grilla filtrable por recorrido: **Desarrollo & Diseño UX/UI** y **Producto, Proyectos & Datos**. Cada tarjeta tiene su portada con la identidad de marca del proyecto.

![Grilla de proyectos](capturas/02-proyectos.png)

### Cada ficha, un caso de estudio
Arriba, el gancho del caso y enseguida los botones para ver la demo, el código o el archivo de Figma; al costado, tipo, rol, estado y stack. Un índice lleva a cada parte del caso.

![Encabezado de una ficha](capturas/03-ficha-encabezado.png)

### Producto: PRD, historias y priorización
Los casos de producto muestran el trabajo que se le entrega a un equipo: PRD de una página, historias con criterios de aceptación en Gherkin, backlog priorizado con RICE y árbol de métricas.

![Parte de producto de Vértice](capturas/04-ficha-producto.png)

### Datos: dashboards con datasets públicos reales
Cinco proyectos tienen un dashboard hecho con Python, Pandas y matplotlib sobre datasets públicos (Online Retail II, Hotel Booking Demand, Medical Appointment No Shows y otros), con la paleta de cada marca y recortes anotados que explican qué decisión sale de cada gráfico.

![Dashboard de Pulso en su ficha](capturas/05-ficha-dashboard.png)

### Gestión: cronograma, RACI y riesgos
Los casos de gestión incluyen el cronograma real del proyecto, la matriz RACI, el registro de riesgos con probabilidad × impacto y el informe de estado semanal.

![Cronograma de L-Tech PMO](capturas/06-ficha-gantt.png)

### En el celular
Todo el sitio se adapta a 390 px: navegación apilada, tablas y gráficos a todo el ancho.

<p>
  <img src="capturas/07-celular-inicio.png" alt="Inicio en el celular" width="300" />
  &nbsp;
  <img src="capturas/08-celular-ficha.png" alt="Ficha en el celular" width="300" />
</p>

## Funciones

- **Casos de estudio integrales**: problema, decisiones con su porqué, desafíos, métricas y versión 2.0, divididos por área (producto, full-stack, diseño, datos, gestión).
- **Capturas anotadas**: recortes con zoom y etiquetas numeradas en los colores de cada proyecto.
- **Dashboards con datos reales**, citando fuente y licencia de cada dataset.
- **Artefactos de producto y gestión** visibles en la ficha: PRD, Gherkin, RICE, árbol de métricas, Gantt, RACI, riesgos, informe semanal, sistema de diseño con tokens y estados.
- **Botones de demo, código y Figma** al principio de cada ficha.
- **Banners HD** en WebP con versión de 1280 px, que se renderizan en el servidor y cargan primero.
- **Filtros por recorrido** en la grilla de proyectos y fichas enlazadas entre sí.
- **Contenido en Markdown**: cada caso es un archivo con frontmatter, así se suman proyectos sin tocar código.

## Stack

| | |
|---|---|
| Framework | Next.js 14 (App Router), React 18 |
| Estilos | SCSS modular sobre la plantilla Arter, con componentes propios para los casos (`.art-case-*`) |
| Contenido | Markdown con frontmatter (gray-matter + remark) |
| Imágenes | WebP y PNG generados con Playwright y Pillow |
| Datos | Python, Pandas, matplotlib, SQL (SQLite) |

## Proyectos que aparecen

Vértice · Pulso · L-Tech PMO · TurnosAR · Visu Hotel · Hybrid-Score · Synthetica Health · Offix · Tradex · Última Milla · Lupa Mayorista · Lunaria · Asistente de postulaciones · Alice vs Zombies

Varios tienen su propio repositorio público en [github.com/Codeginny](https://github.com/Codeginny).

## Capturas

Se generan desde el portfolio corriendo en local:

```bash
npm install playwright
BASE_URL=http://localhost:3010 node herramientas/capturas.mjs
```

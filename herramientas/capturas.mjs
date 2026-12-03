// Saca las capturas del README desde el portfolio corriendo en local.
// Uso: BASE_URL=http://localhost:3010 node herramientas/capturas.mjs
import { chromium } from "playwright";
import { fileURLToPath } from "node:url";
import path from "node:path";

const BASE = process.env.BASE_URL ?? "http://localhost:3010";
const SALIDA = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "capturas");
const ESCRITORIO = { ancho: 1440, alto: 900 };
const CELULAR = { ancho: 390, alto: 844, escala: 3 };

// elemento: se centra en pantalla · bloque: "start" lo pega arriba · accion: qué tocar antes de la foto
const TOMAS = [
  { nombre: "01-inicio", ruta: "/", ...ESCRITORIO },
  { nombre: "03-inicio-recorridos", ruta: "/", ...ESCRITORIO, elemento: ".art-area-group__title", bloque: "start" },
  { nombre: "04-inicio-marcas", ruta: "/", ...ESCRITORIO, elemento: ".art-brands-strip" },
  { nombre: "05-contacto", ruta: "/", ...ESCRITORIO, elemento: "#contacto", bloque: "start" },
  { nombre: "06-menu-lateral", ruta: "/", ...ESCRITORIO, accion: "menu" },
  { nombre: "07-proyectos", ruta: "/projects", ...ESCRITORIO },
  { nombre: "08-ficha-encabezado", ruta: "/projects/vertice", ...ESCRITORIO, elemento: ".art-case-pitch", bloque: "start" },
  { nombre: "09-ficha-producto", ruta: "/projects/vertice", ...ESCRITORIO, elemento: "#producto", bloque: "start" },
  { nombre: "10-ficha-dashboard", ruta: "/projects/pulso", ...ESCRITORIO, elemento: 'img[src*="pulso/dashboard.png"]' },
  { nombre: "11-ficha-gantt", ruta: "/projects/ltech-pmo", ...ESCRITORIO, elemento: ".art-case-gantt" },
  { nombre: "18-ficha-seguridad", ruta: "/projects/ltech-pmo", ...ESCRITORIO, elemento: "#seguridad", bloque: "start", margen: 120 },
  { nombre: "12-educacion", ruta: "/history", ...ESCRITORIO },
  { nombre: "13-experiencia", ruta: "/experience", ...ESCRITORIO },
  { nombre: "14-celular-inicio", ruta: "/", ...CELULAR },
  { nombre: "15-celular-menu", ruta: "/", ...CELULAR, accion: "menu" },
  { nombre: "16-celular-ficha", ruta: "/projects/turnosar", ...CELULAR, elemento: ".art-case-pitch", bloque: "start", margen: 230 },
  { nombre: "17-celular-contacto", ruta: "/", ...CELULAR, elemento: ".art-contact__title", bloque: "start", margen: 110 },
];

const navegador = await chromium.launch();
for (const t of TOMAS) {
  const pagina = await navegador.newPage({ viewport: { width: t.ancho, height: t.alto }, deviceScaleFactor: t.escala ?? 2 });
  await pagina.goto(BASE + t.ruta, { waitUntil: "networkidle" });
  // Las imágenes cargan en diferido: se recorre la página para que aparezcan todas
  await pagina.evaluate(async () => {
    const marco = document.querySelector("#scrollbar") ?? document.scrollingElement;
    for (let y = 0; y < marco.scrollHeight; y += 500) { marco.scrollTop = y; window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 70)); }
    marco.scrollTop = 0; window.scrollTo(0, 0);
  });
  await pagina.waitForTimeout(600);
  if (t.elemento) {
    await pagina.evaluate(({ sel, bloque, margen }) => {
      document.querySelector(sel).scrollIntoView({ block: bloque ?? "center" });
      // margen: deja aire arriba del elemento (por la barra fija y el título que lo precede)
      const marco = document.querySelector("#scrollbar");
      if (margen) { if (marco) marco.scrollTop -= margen; window.scrollBy(0, -margen); }
    }, { sel: t.elemento, bloque: t.bloque, margen: t.margen });
  }
  if (t.accion === "menu") await pagina.click(".art-menu-bar-btn");
  await pagina.waitForTimeout(1300);
  await pagina.screenshot({ path: path.join(SALIDA, `${t.nombre}.png`) });
  await pagina.close();
  console.log(t.nombre);
}
await navegador.close();

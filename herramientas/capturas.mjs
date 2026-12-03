// Saca las capturas del README desde el portfolio corriendo en local.
// Uso: BASE_URL=http://localhost:3010 node herramientas/capturas.mjs
import { chromium } from "playwright";
import { fileURLToPath } from "node:url";
import path from "node:path";

const BASE = process.env.BASE_URL ?? "http://localhost:3010";
const SALIDA = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "capturas");

const TOMAS = [
  { nombre: "01-inicio", ruta: "/", ancho: 1440, alto: 900 },
  { nombre: "02-proyectos", ruta: "/projects", ancho: 1440, alto: 900, bajar: 0 },
  { nombre: "03-ficha-encabezado", ruta: "/projects/vertice", ancho: 1440, alto: 900, elemento: ".art-case-pitch", margen: 260 },
  { nombre: "04-ficha-producto", ruta: "/projects/vertice", ancho: 1440, alto: 900, elemento: "#producto", margen: 120 },
  { nombre: "05-ficha-dashboard", ruta: "/projects/pulso", ancho: 1440, alto: 900, elemento: 'img[src*="pulso/dashboard.png"]', margen: 160 },
  { nombre: "06-ficha-gantt", ruta: "/projects/ltech-pmo", ancho: 1440, alto: 900, elemento: ".art-case-gantt", margen: 160 },
  { nombre: "07-celular-inicio", ruta: "/", ancho: 390, alto: 844, escala: 3 },
  { nombre: "08-celular-ficha", ruta: "/projects/turnosar", ancho: 390, alto: 844, escala: 3, elemento: ".art-case-pitch", margen: 120 },
];

const navegador = await chromium.launch();
for (const t of TOMAS) {
  const pagina = await navegador.newPage({ viewport: { width: t.ancho, height: t.alto }, deviceScaleFactor: t.escala ?? 2 });
  await pagina.goto(BASE + t.ruta, { waitUntil: "networkidle" });
  // Las imágenes cargan en diferido: se recorre la página para que aparezcan todas
  await pagina.evaluate(async () => {
    for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 80)); }
    window.scrollTo(0, 0);
  });
  if (t.elemento) {
    await pagina.evaluate(({ sel, margen }) => {
      const el = document.querySelector(sel);
      window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - margen);
    }, { sel: t.elemento, margen: t.margen ?? 0 });
  }
  await pagina.waitForTimeout(1200);
  await pagina.screenshot({ path: path.join(SALIDA, `${t.nombre}.png`) });
  await pagina.close();
  console.log(t.nombre);
}
await navegador.close();

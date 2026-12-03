"""
Recortes anotados del análisis UX/UI, con los colores del portfolio:
degradado naranja → rosa → violeta para lo que funciona y celeste para las mejoras.

Uso: python3 herramientas/analizar.py   (lee antes/, la versión analizada; escribe analisis/)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
FUENTE = Path.home() / ".local/share/fonts/Manrope-ExtraBold.ttf"
FONDO, BORDE, TINTA, CELESTE = "#0A0A12", "#2A2840", "#0A0A12", "#38BDF8"
DEGRADE = ["#FF8A3D", "#FF4FA3", "#8B5CF6"]
K = 1.19  # las coordenadas se midieron sobre la captura vista al 84 %

# (captura, recorte x0, y0, x1, y1, [(x, y, tipo, texto)]) · tipo: "+" funciona, "m" mejora
ANALISIS = {
    "a01-portada": ("01-inicio.png", (75, 70, 2215, 1440), [
        (2128, 150, "+", "El contacto se separa del resto del menú con su propio degradado: es la acción principal"),
        (790, 590, "+", "Cuatro palabras resumen el perfil antes de leer una línea: diseño, código, datos y producto"),
        (1868, 1255, "+", "La tarjeta junta foto, rol, modalidad y descarga del CV: todo lo que busca un recruiter en cinco segundos"),
        (730, 1130, "m", "El texto que se escribe solo queda a medias si se lee rápido: conviene una versión estática para lectores de pantalla"),
        (1990, 1117, "m", "El chip de idiomas ocupa dos líneas y rompe el ritmo de los otros: acortarlo a «Español nativo · Inglés B1»"),
    ]),
    "a02-areas": ("02-inicio-areas.png", (75, 540, 2215, 1320), [
        (600, 760, "+", "Dos recorridos con número, color e ícono propios: se elige por dónde empezar en un clic"),
        (160, 977, "+", "La flecha repite el color de cada área y deja claro que toda la tarjeta es un enlace"),
        (1142, 1247, "+", "Un siguiente paso centrado para quien quiere seguir leyendo sin elegir área"),
    ]),
    "a03-recorridos": ("03-inicio-recorridos.png", (170, 140, 2120, 570), [
        (200, 245, "m", "Repite la elección de las tarjetas de arriba: con un solo selector la página queda más corta"),
        (392, 423, "m", "«Product · Project · BI» está en inglés en un sitio en español: «Producto · Proyectos · Datos»"),
        (2017, 247, "+", "El botón redondo con «+» invita a desplegar sin ocupar espacio"),
    ]),
    "a04-contacto": ("05-contacto.png", (160, 360, 2120, 1270), [
        (1050, 540, "+", "Título con degradado y una propuesta concreta: dice qué rol busca y qué ofrece"),
        (875, 1056, "+", "Mail y WhatsApp a la vista, además del formulario: tres vías para quien tiene apuro"),
        (1205, 447, "+", "Cuatro campos con etiqueta visible siempre, no sólo el placeholder"),
        (885, 1176, "m", "El verde de WhatsApp es el único color fuera de la paleta: se reconoce, pero compite con «Enviar mensaje»"),
    ]),
    "a05-menu": ("06-menu-lateral.png", (0, 25, 2400, 1480), [
        (1995, 597, "+", "Menú con las cinco secciones y la actual resaltada"),
        (2140, 86, "+", "La cruz conserva el degradado del ícono de menú: se entiende que es el mismo botón"),
        (45, 650, "m", "Al abrirse, la página se corre y corta el titular: el panel tendría que superponerse sin mover el contenido"),
    ]),
    "a06-ficha": ("08-ficha-encabezado.png", (75, 25, 2400, 560), [
        (100, 150, "+", "El gancho del caso va primero, en una tarjeta destacada"),
        (385, 385, "+", "Los botones de demo, código y Figma quedan arriba: no hace falta leer todo para probar el proyecto"),
        (1522, 200, "+", "La ficha técnica al costado responde tipo, rol, estado y stack de un vistazo"),
        (2323, 175, "m", "La etiqueta vertical dice «HOME» en las fichas e «INICIO» en el inicio: usar siempre la versión en español"),
    ]),
}
CELULAR = ("14-celular-inicio.png", (40, 300, 1130, 2532), [
    (1085, 452, "+", "Botones apilados a todo el ancho: áreas táctiles cómodas para el pulgar"),
    (615, 1521, "m", "Cuatro botones grandes empujan el titular fuera de la primera pantalla: en celular alcanza con un menú y el contacto"),
])


def envolver(d, texto, fuente, ancho):
    lineas, actual = [], ""
    for palabra in texto.split():
        prueba = f"{actual} {palabra}".strip()
        if d.textlength(prueba, font=fuente) > ancho and actual:
            lineas.append(actual)
            actual = palabra
        else:
            actual = prueba
    return lineas + [actual]


def degradado(ancho, alto):
    """Píldora con el degradado del portfolio, de izquierda a derecha."""
    img = Image.new("RGB", (ancho, alto))
    cols = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in DEGRADE]
    for x in range(ancho):
        t = x / max(ancho - 1, 1) * (len(cols) - 1)
        i = min(int(t), len(cols) - 2)
        f = t - i
        color = tuple(round(cols[i][j] + (cols[i + 1][j] - cols[i][j]) * f) for j in range(3))
        ImageDraw.Draw(img).line([(x, 0), (x, alto)], fill=color)
    return img


def anotar(nombre, archivo, caja, notas, escala):
    base = Image.open(RAIZ / "antes" / archivo).convert("RGB")
    x0, y0, x1, y1 = (round(v * escala) for v in caja)
    zona = base.crop((x0, y0, x1, y1))
    ancho_img = 1200 if zona.width > zona.height else 620
    k = ancho_img / zona.width
    zona = zona.resize((ancho_img, round(zona.height * k)), Image.LANCZOS)
    fuente = ImageFont.truetype(str(FUENTE), 28)
    fnum = ImageFont.truetype(str(FUENTE), 26)
    columna, margen = 600, 50
    alto = max(zona.height, 80 + 175 * len(notas)) + 2 * margen
    lienzo = Image.new("RGB", (margen + ancho_img + 60 + columna + margen, alto), FONDO)
    lienzo.paste(zona, (margen, margen))
    d = ImageDraw.Draw(lienzo)
    d.rounded_rectangle((margen - 2, margen - 2, margen + ancho_img + 2, margen + zona.height + 2), 18, outline=BORDE, width=3)
    cx, paso = margen + ancho_img + 60, (alto - 2 * margen) / len(notas)
    for i, (px, py, tipo, texto) in enumerate(notas, 1):
        texto = texto.replace(" %", " %")
        lineas = envolver(d, texto, fuente, columna - 110)
        h = 38 * len(lineas) + 40
        ty = round(margen + paso * (i - 1) + (paso - h) / 2)
        mascara = Image.new("L", (columna, h), 0)
        ImageDraw.Draw(mascara).rounded_rectangle((0, 0, columna - 1, h - 1), 22, fill=255)
        if tipo == "+":
            lienzo.paste(degradado(columna, h), (cx, ty), mascara)
            tinta, punto = "#FFFFFF", "#FF4FA3"
        else:
            lienzo.paste(Image.new("RGB", (columna, h), CELESTE), (cx, ty), mascara)
            tinta, punto = TINTA, CELESTE
        d = ImageDraw.Draw(lienzo)
        d.ellipse((cx + 20, ty + 20, cx + 66, ty + 66), fill=TINTA if tipo == "m" else "#FFFFFF")
        d.text((cx + 43, ty + 43), str(i), font=fnum, fill=CELESTE if tipo == "m" else "#FF4FA3", anchor="mm")
        for j, l in enumerate(lineas):
            d.text((cx + 86, ty + 20 + 38 * j), l, font=fuente, fill=tinta)
        ax = margen + (px * escala - x0) * k
        ay = margen + (py * escala - y0) * k
        d.ellipse((ax - 24, ay - 24, ax + 24, ay + 24), fill=punto, outline="#FFFFFF", width=4)
        d.text((ax, ay), str(i), font=fnum, fill="#FFFFFF" if tipo == "+" else TINTA, anchor="mm")
    lienzo.save(RAIZ / "analisis" / f"{nombre}.png")
    print(nombre)


for nombre, (archivo, caja, notas) in ANALISIS.items():
    anotar(nombre, archivo, caja, notas, K)
anotar("a07-celular", *CELULAR, 1)

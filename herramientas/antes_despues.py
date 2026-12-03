"""
Láminas de antes y después de cada cambio aplicado tras el análisis UX/UI.

Uso: python3 herramientas/antes_despues.py   (lee antes/ y capturas/, escribe cambios/)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
FUENTE = Path.home() / ".local/share/fonts/Manrope-ExtraBold.ttf"
FONDO, CELESTE = (10, 10, 18), (56, 189, 248)
DEGRADE = [(255, 138, 61), (255, 79, 163), (139, 92, 246)]

# nombre: (captura de antes, captura de después, recorte x0, y0, x1, y1 en píxeles de la captura o None)
CAMBIOS = {
    "c01-portada-celular": ("14-celular-inicio.png", "14-celular-inicio.png", (0, 0, 1170, 2100)),
    "c02-selector": ("02-inicio-areas.png", "03-inicio-recorridos.png", (90, 0, 2790, 1500)),
    "c03-menu": ("06-menu-lateral.png", "06-menu-lateral.png", None),
    "c04-etiquetas": ("03-inicio-recorridos.png", "03-inicio-recorridos.png", (200, 160, 2520, 680)),
}


def pildora(texto, ancho, alto, degradado):
    img = Image.new("RGB", (ancho, alto), CELESTE)
    if degradado:
        d = ImageDraw.Draw(img)
        for x in range(ancho):
            t = x / (ancho - 1) * (len(DEGRADE) - 1)
            i = min(int(t), len(DEGRADE) - 2)
            f = t - i
            d.line([(x, 0), (x, alto)], fill=tuple(round(DEGRADE[i][j] + (DEGRADE[i + 1][j] - DEGRADE[i][j]) * f) for j in range(3)))
    mascara = Image.new("L", (ancho, alto), 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, ancho - 1, alto - 1), alto // 2, fill=255)
    fuente = ImageFont.truetype(str(FUENTE), int(alto * 0.5))
    ImageDraw.Draw(img).text((ancho / 2, alto / 2), texto, font=fuente, fill=(255, 255, 255) if degradado else FONDO, anchor="mm")
    return img, mascara


def lamina(nombre, antes, despues, caja):
    imgs = []
    for carpeta, archivo in (("antes", antes), ("capturas", despues)):
        img = Image.open(RAIZ / carpeta / archivo).convert("RGB")
        imgs.append(img.crop(caja) if caja else img)
    vertical = imgs[0].height > imgs[0].width
    ancho_img = 560 if vertical else 1100
    imgs = [i.resize((ancho_img, round(i.height * ancho_img / i.width)), Image.LANCZOS) for i in imgs]
    margen, sep, alto_tag = 50, 60, 64
    alto_img = max(i.height for i in imgs)
    lienzo = Image.new("RGB", (2 * margen + 2 * ancho_img + sep, 2 * margen + alto_tag + 30 + alto_img), FONDO)
    d = ImageDraw.Draw(lienzo)
    for k, (img, texto) in enumerate(zip(imgs, ("Antes", "Después"))):
        x = margen + k * (ancho_img + sep)
        tag, mascara = pildora(texto, 240, alto_tag, k == 1)
        lienzo.paste(tag, (x, margen), mascara)
        y = margen + alto_tag + 30
        lienzo.paste(img, (x, y))
        d.rounded_rectangle((x - 2, y - 2, x + img.width + 2, y + img.height + 2), 16, outline=(42, 40, 64), width=3)
    (RAIZ / "cambios").mkdir(exist_ok=True)
    lienzo.save(RAIZ / "cambios" / f"{nombre}.png")
    print(nombre)


for nombre, (antes, despues, caja) in CAMBIOS.items():
    lamina(nombre, antes, despues, caja)

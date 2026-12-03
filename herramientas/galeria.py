"""
Lámina con las cuatro capturas de celular enmarcadas como teléfonos, con su título debajo.

Uso: python3 herramientas/galeria.py   (lee capturas/14..17, escribe capturas/celular.png)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
FUENTE = Path.home() / ".local/share/fonts/Manrope-ExtraBold.ttf"
FONDO = (10, 10, 18)
DEGRADE = [(255, 138, 61), (255, 79, 163), (139, 92, 246), (56, 189, 248)]
TELEFONOS = [("14-celular-inicio.png", "Portada"), ("15-celular-menu.png", "Menú"),
             ("16-celular-ficha.png", "Ficha de proyecto"), ("17-celular-contacto.png", "Contacto")]
ANCHO_PANTALLA, ALTO_PANTALLA, MARCO, SEPARACION, MARGEN = 390, 844, 14, 70, 90


def color_degrade(t):
    t = t * (len(DEGRADE) - 1)
    i = min(int(t), len(DEGRADE) - 2)
    f = t - i
    return tuple(round(DEGRADE[i][j] + (DEGRADE[i + 1][j] - DEGRADE[i][j]) * f) for j in range(3))


def telefono(archivo):
    """Captura dentro de un marco de teléfono con esquinas redondeadas y la isla arriba."""
    pantalla = Image.open(RAIZ / "capturas" / archivo).convert("RGB").resize((ANCHO_PANTALLA, ALTO_PANTALLA), Image.LANCZOS)
    w, h = ANCHO_PANTALLA + 2 * MARCO, ALTO_PANTALLA + 2 * MARCO
    tel = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(tel)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 62, fill=(28, 27, 40), outline=(70, 66, 96), width=3)
    mascara = Image.new("L", pantalla.size, 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, ANCHO_PANTALLA - 1, ALTO_PANTALLA - 1), 48, fill=255)
    tel.paste(pantalla, (MARCO, MARCO), mascara)
    d.rounded_rectangle((w / 2 - 55, MARCO + 12, w / 2 + 55, MARCO + 44), 16, fill=(5, 5, 8))
    return tel


def main():
    tels = [telefono(a) for a, _ in TELEFONOS]
    tw, th = tels[0].size
    ancho = 2 * MARGEN + len(tels) * tw + (len(tels) - 1) * SEPARACION
    alto = MARGEN + th + 150
    lienzo = Image.new("RGB", (ancho, alto), FONDO)
    # Resplandor suave con el degradado del portfolio detrás de los teléfonos
    brillo = Image.new("RGB", (ancho, alto), FONDO)
    db = ImageDraw.Draw(brillo)
    for i in range(len(tels)):
        cx = MARGEN + i * (tw + SEPARACION) + tw / 2
        db.ellipse((cx - tw * 0.55, MARGEN + th * 0.2, cx + tw * 0.55, MARGEN + th * 0.85), fill=tuple(c // 4 for c in color_degrade(i / 3)))
    lienzo = Image.blend(lienzo, brillo.filter(ImageFilter.GaussianBlur(90)), 1)
    d = ImageDraw.Draw(lienzo)
    fuente = ImageFont.truetype(str(FUENTE), 34)
    for i, (tel, (_, titulo)) in enumerate(zip(tels, TELEFONOS)):
        x = MARGEN + i * (tw + SEPARACION)
        lienzo.paste(tel, (x, MARGEN), tel)
        cx, ty = x + tw / 2, MARGEN + th + 50
        d.ellipse((cx - d.textlength(titulo, font=fuente) / 2 - 30, ty + 8, cx - d.textlength(titulo, font=fuente) / 2 - 14, ty + 24),
                  fill=color_degrade(i / 3))
        d.text((cx + 10, ty + 16), titulo, font=fuente, fill=(250, 250, 252), anchor="mm")
    lienzo.save(RAIZ / "capturas" / "celular.png")
    print("capturas/celular.png")


if __name__ == "__main__":
    main()

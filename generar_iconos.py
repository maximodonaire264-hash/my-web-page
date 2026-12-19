"""Genera los íconos del sitio (emblema "AF") en app/static/img/.

Uso:  py -m pip install pillow     (una sola vez)
      py generar_iconos.py

Para cambiar los colores, editá FONDO y LETRAS y volvé a correrlo.
"""
from pathlib import Path
from PIL import Image, ImageDraw

FONDO = "#1D4E7A"   # azul del emblema
LETRAS = "#F0BE5E"  # amarillo de las letras
SALIDA = Path("app/static/img")

# Geometría de las letras sobre una grilla de 64 x 64.
A_EXTERIOR = [(8, 50), (17, 14), (25, 14), (34, 50), (27, 50), (25, 42), (17, 42), (15, 50)]
A_HUECO = [(21, 26), (23.5, 36), (18.5, 36)]
F = [(38, 14), (56, 14), (56, 21), (45, 21), (45, 29), (52, 29), (52, 35), (45, 35), (45, 50), (38, 50)]
AUMENTO = 1.1  # las letras ocupan más del cuadro para leerse mejor en tamaños chicos


def dibujar(tam, redondeo=0.0, aumento=AUMENTO):
    """Dibuja el emblema en tam x tam píxeles (con suavizado)."""
    ss = 8                       # sobremuestreo para bordes suaves
    n = tam * ss
    k = n / 64
    img = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if redondeo:
        d.rounded_rectangle([0, 0, n - 1, n - 1], radius=redondeo * n, fill=FONDO)
    else:
        d.rectangle([0, 0, n, n], fill=FONDO)

    def mover(pts):
        return [(((x - 32) * aumento + 32) * k, ((y - 32) * aumento + 32) * k) for x, y in pts]

    d.polygon(mover(A_EXTERIOR), fill=LETRAS)
    d.polygon(mover(A_HUECO), fill=FONDO)
    d.polygon(mover(F), fill=LETRAS)
    return img.resize((tam, tam), Image.LANCZOS)


SALIDA.mkdir(parents=True, exist_ok=True)

# Pestaña del navegador: esquinas redondeadas y fondo transparente.
dibujar(256, redondeo=9 / 64).save(
    SALIDA / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)]
)

# Pantalla de inicio: cuadrado completo (iOS y Android les aplican su propia máscara).
# Las letras van un poco más chicas para que ninguna esquina quede cortada.
dibujar(180, aumento=0.95).convert("RGB").save(SALIDA / "apple-touch-icon.png")
dibujar(192, aumento=0.95).convert("RGB").save(SALIDA / "icon-192.png")
dibujar(512, aumento=0.95).convert("RGB").save(SALIDA / "icon-512.png")
print("Íconos generados en", SALIDA)

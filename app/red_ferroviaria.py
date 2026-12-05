"""Copia local de los GeoJSON publicados por Buenos Aires Data."""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

ARCHIVO_RED = "red-ferroviaria.geojson"
ORIGEN = (
    "https://cdn.buenosaires.gob.ar/datosabiertos/datasets/"
    "transporte-y-obras-publicas/estaciones-ferrocarril/"
)


def descargar(nombre, geometria):
    with urlopen(ORIGEN + nombre, timeout=30) as respuesta:
        coleccion = json.load(respuesta)
    elementos = coleccion["features"]
    if coleccion["type"] != "FeatureCollection" or not elementos:
        raise ValueError(f"Colección vacía o inválida en {nombre}")
    for elemento in elementos:
        if elemento["geometry"]["type"] != geometria:
            raise ValueError(f"Geometría inesperada en {nombre}")
        yield elemento["properties"], elemento["geometry"]["coordinates"]


def coordenada(punto):
    lng, lat = punto[:2]
    if not (-180 <= lng <= 180 and -90 <= lat <= 90):
        raise ValueError("Coordenada fuera de rango")
    return [round(lng, 5), round(lat, 5)]


def trazado(puntos):
    if len(puntos) < 2:
        raise ValueError("Trazado incompleto")
    # Douglas-Peucker: conserva los extremos y las curvas que se apartan
    # más de 0,00008 grados (hasta unos 9 m en el AMBA) del segmento.
    puntos = [coordenada(punto) for punto in puntos]
    ultimo = len(puntos) - 1
    conservar = {0, ultimo}
    segmentos = [(0, ultimo)]
    while segmentos:
        inicio, fin = segmentos.pop()
        x, y = puntos[inicio]
        dx, dy = puntos[fin][0] - x, puntos[fin][1] - y
        largo2 = dx * dx + dy * dy
        max_error2 = 0.00008 ** 2
        corte = None
        for i in range(inicio + 1, fin):
            px, py = puntos[i][0] - x, puntos[i][1] - y
            t = min(1, max(0, (px * dx + py * dy) / largo2)) if largo2 else 0
            error2 = (px - t * dx) ** 2 + (py - t * dy) ** 2
            if error2 > max_error2:
                corte, max_error2 = i, error2
        if corte is not None:
            conservar.add(corte)
            segmentos.extend(((inicio, corte), (corte, fin)))
    return [puntos[i] for i in sorted(conservar)]


def elemento(tipo, coordenadas, **datos):
    return {"type": "Feature", "geometry": {"type": tipo, "coordinates": coordenadas},
            "properties": datos}


def actualizar_red(destino):
    elementos = []
    for datos, puntos in descargar("red-de-ferrocarril.geojson", "LineString"):
        elementos.append(elemento("LineString", trazado(puntos),
                                  linea=datos["linea_2"].strip(), ramal=datos["ramal"].strip(),
                                  destino=datos["cartel"]))
    for datos, punto in descargar("estaciones_ferroviarias.geojson", "Point"):
        elementos.append(elemento("Point", coordenada(punto), nombre=datos["nombre"].strip(),
                                  linea=datos["linea"].split(",")[0].strip(),
                                  ramal=datos["ramal"], zona=datos["barrio"] or datos["localidad"]))

    temporal = NamedTemporaryFile(mode="w", encoding="utf-8", dir=destino.parent, delete=False)
    ruta = Path(temporal.name)
    try:
        with temporal as salida:
            json.dump({"type": "FeatureCollection", "features": elementos},
                      salida, ensure_ascii=False, separators=(",", ":"))
        ruta.replace(destino)
    finally:
        ruta.unlink(missing_ok=True)

import argparse
from pathlib import Path

from app import create_app, db
from app.catalogo_inicial import FICHAS
from app.models import Tren, TipoTren
from app.red_ferroviaria import ARCHIVO_RED, actualizar_red


def cargar_catalogo():
    # Las bases creadas con el seed anterior conservan los enlaces a sus fichas.
    anteriores = {
        "csr-mitre.jpg": ("Tren de ejemplo 1", 1950, "Fabricante A", "Locomotora"),
        "baldwin.jpg": ("Tren de ejemplo 2", 1980, "Fabricante B", "Pasajeros"),
    }
    for imagen, ficha in FICHAS.items():
        if Tren.query.filter_by(imagen=imagen).first() or Tren.query.filter_by(nombre=ficha["nombre"]).first():
            continue
        tren = None
        if imagen in anteriores:
            nombre, anio, fabricante, categoria = anteriores[imagen]
            tren = Tren.query.filter_by(nombre=nombre, anio=anio, fabricante=fabricante,
                                        descripcion="Descripción de ejemplo.", imagen=None).filter(
                Tren.tipo.has(nombre=categoria)).first()
        if tren is None:
            tren = Tren()
        tipo = TipoTren.query.filter_by(nombre=ficha["tipo"]).first()
        if tipo is None:
            tipo = TipoTren(nombre=ficha["tipo"])
        tren.nombre = ficha["nombre"]
        tren.anio = ficha["anio"]
        tren.fabricante = ficha["fabricante"]
        tren.descripcion = ficha["descripcion"]
        tren.imagen = imagen
        tren.tipo = tipo
        db.session.add(tren)
    db.session.commit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--actualizar", action="store_true",
                        help="Volver a descargar la red de Buenos Aires Data")
    args = parser.parse_args()
    app = create_app()
    with app.app_context():
        cargar_catalogo()
    destino = Path(app.instance_path) / ARCHIVO_RED
    if args.actualizar or not destino.is_file():
        try:
            actualizar_red(destino)
        except (OSError, ValueError, KeyError, TypeError) as error:
            raise SystemExit(f"No se pudo actualizar la red de Buenos Aires Data: {error}") from error
    print("Catálogo y red ferroviaria disponibles.")

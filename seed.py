import argparse
from pathlib import Path

from app import create_app, db
from app.models import Tren, TipoTren
from app.red_ferroviaria import ARCHIVO_RED, actualizar_red


def cargar_catalogo():
    ejemplos = [
        ("Locomotora", "Tren de ejemplo 1", 1950, "Fabricante A"),
        ("Pasajeros", "Tren de ejemplo 2", 1980, "Fabricante B"),
    ]
    for categoria, nombre, anio, fabricante in ejemplos:
        tipo = TipoTren.query.filter_by(nombre=categoria).first()
        if tipo is None:
            tipo = TipoTren(nombre=categoria)
            db.session.add(tipo)
        if not Tren.query.filter_by(nombre=nombre).first():
            db.session.add(Tren(nombre=nombre, anio=anio, fabricante=fabricante,
                                descripcion="Descripción de ejemplo.", tipo=tipo))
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

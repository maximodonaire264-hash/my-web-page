# Importar los módulos registra las tablas en SQLAlchemy,
# así db.create_all() las encuentra.
from . import tren, linea, estacion, usuario  # noqa: F401
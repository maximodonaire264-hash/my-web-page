from pathlib import Path

from flask import Blueprint, current_app, render_template, request, send_file
from .models import Tren, TipoTren
from .red_ferroviaria import ARCHIVO_RED

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    destacados = Tren.query.limit(3).all()
    return render_template("index.html", trenes=destacados)

@bp.route("/catalogo")
def catalogo():
    return render_template("catalogo.html",
                           trenes=Tren.query.all(),
                           tipos=TipoTren.query.all())

@bp.route("/mapa")
def mapa():
    return render_template("mapa/index.html")


@bp.get("/api/red-ferroviaria")
def red_ferroviaria():
    archivo = Path(current_app.instance_path) / ARCHIVO_RED
    if not archivo.is_file():
        return {"error": "Ejecutá seed.py para cargar la red ferroviaria."}, 503
    return send_file(archivo, mimetype="application/geo+json", conditional=True)

@bp.route("/catalogo/buscar")
def buscar():
    q = request.args.get("q", "").strip()
    tipo = request.args.get("tipo", "")
    consulta = Tren.query
    if q:
        consulta = consulta.filter(Tren.nombre.ilike(f"%{q}%"))
    if tipo.isdigit():
        consulta = consulta.filter(Tren.tipo_id == int(tipo))
    return render_template("_lista_trenes.html", trenes=consulta.all())

@bp.route("/tren/<int:tren_id>")
def tren_detalle(tren_id):
    tren = Tren.query.get_or_404(tren_id)
    return render_template("tren_detalle.html", tren=tren)

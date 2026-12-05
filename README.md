# Trenes argentinos

Catálogo de trenes y mapa interactivo de estaciones y ramales. Flask sirve el sitio, la API y Leaflet desde un único proceso. El catálogo usa SQLite.

## Arranque en Windows

Desde la carpeta del proyecto, ejecutá en PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe seed.py
.\.venv\Scripts\python.exe run.py
```

Abrí [el mapa](http://127.0.0.1:5000/mapa) o [el catálogo](http://127.0.0.1:5000/catalogo). Para detener Flask en esa terminal, presioná Ctrl+C. En los arranques siguientes alcanza con ejecutar `run.py` con el mismo intérprete. Leaflet viene incluido en `app/static/vendor/leaflet` (versión fijada en `app/package-lock.json`).

## Datos del mapa

La primera ejecución de `seed.py` necesita internet. Descarga las estaciones y los trazados de [Buenos Aires Data](https://data.buenosaires.gob.ar/dataset/estaciones-ferrocarril) ([licencia CC BY 2.5 AR](https://creativecommons.org/licenses/by/2.5/ar/)). Conserva los campos que muestra el mapa, redondea coordenadas y reduce los vértices de los trazados. Los puntos representan estaciones y las líneas representan recorridos publicados.

Flask entrega esta copia local como GeoJSON en [`GET /api/red-ferroviaria`](http://127.0.0.1:5000/api/red-ferroviaria). El navegador usa internet para cargar el fondo cartográfico de OpenStreetMap. Para reemplazar los datos guardados en `instance/red-ferroviaria.geojson` por la última publicación:

```powershell
.\.venv\Scripts\python.exe seed.py --actualizar
```

Podés repetir el seed sin duplicar las fichas. En una base anterior, los dos ejemplos originales se actualizan conservando sus identificadores.

## Cómo continuar el diseño

El inicio se arma en `app/templates/index.html`. Incluye la portada fotográfica (`components/_portada.html`), la grilla del catálogo (`_lista_trenes.html`) y el recorrido Miguelete–Drago (`components/_tramo_mitre.html`). La grilla recibe una lista de trenes y le pasa cada objeto como `tren` a `components/_card_tren.html`. Si cambiás esa tarjeta, el cambio se ve también en el catálogo y en las búsquedas.

La paleta, los estilos de cada componente y las reglas para celulares están en `app/static/css/archivo.css`. Para sumar un tren, agregá su foto en `app/static/img/trenes/`, copiá una ficha en `app/catalogo_inicial.py`, completá sus fuentes y crédito, y ejecutá `seed.py`. El catálogo muestra todas las fichas y la portada destaca las tres primeras por identificador.

El tramo de la portada retoma el ejemplo Miguelete–Drago del [README de api-trenes](https://github.com/ariedro/api-trenes). El orden de las paradas corresponde al [diagrama de la línea Mitre](https://www.argentina.gob.ar/sites/default/files/alternativas_de_viaje_lm_2025_b.pdf#page=3). Cada enlace abre la estación correspondiente en el mapa local. Las fotos de Wikimedia Commons se redimensionaron para la web y se muestran con encuadre adaptable. Sus autores, originales y licencias figuran en la portada y las fichas.

## SQLAlchemy en Windows

Si Windows informa `DLL load failed while importing _util_cy`, podés instalar la edición en Python puro de la misma versión de SQLAlchemy dentro del entorno virtual. Esta fue la variante utilizada en la PC de desarrollo.

```powershell
$env:DISABLE_SQLALCHEMY_CEXT = "1"
.\.venv\Scripts\python.exe -m pip install --force-reinstall --no-deps --no-binary SQLAlchemy SQLAlchemy==2.1.5
```

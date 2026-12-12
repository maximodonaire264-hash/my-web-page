# #15 · Ficha del tren: agregar tracción, trocha y velocidad máxima

**Etiquetas:** ficha del tren, contenido  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/15

### Qué queremos
La ficha técnica muestra solo fabricante y año. Queremos sumar tres datos que a cualquier aficionado le interesan:
- **Tracción**: vapor, diésel o eléctrica
- **Trocha**: ancha, media o angosta, con la medida (por ejemplo, 75 cm en La Trochita)
- **Velocidad máxima**, en km/h

### Qué tiene que tener
- [ ] Los tres datos en la lista de la ficha, con el mismo estilo que Fabricante y Año
- [ ] Si a un tren le falta alguno, esa fila no aparece
- [ ] Completar los datos de los 3 trenes actuales, con su fuente
- [ ] Opcional: mostrar la tracción en la tarjeta del catálogo, junto al tipo y el año

### Por dónde empezar
- `app/catalogo_inicial.py`: agregar los datos a cada ficha
- `app/models/tren.py`: sumar los tres campos al tren
- `seed.py`: hoy saltea los trenes que ya están cargados, así que no les va a agregar los datos nuevos. Hay que borrar `instance/trenes.db` y volver a correr `seed.py`, o hacer que el seed actualice los trenes existentes
- `app/templates/tren_detalle.html`: mostrarlos
- El borrador `app/templates/catalogo/detalle.html` ya tenía estas filas pensadas

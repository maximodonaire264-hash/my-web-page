# #22 · Comparar dos trenes lado a lado

**Etiquetas:** catálogo, sección nueva  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/22

### Qué queremos
Una página para elegir dos trenes y ver sus datos uno al lado del otro: ¿cuál es más antiguo?, ¿quién lo fabricó? Hay un borrador en `app/templates/catalogo/comparador.html`.

### Qué tiene que tener
- [ ] Dos selectores ("Tren A" y "Tren B") y un botón "Comparar"
- [ ] Dos columnas con la foto y el nombre de cada tren arriba
- [ ] Debajo, los datos fila por fila: tipo, año y fabricante (y tracción, trocha y velocidad cuando estén, ver [#15](15-agregar-traccion-trocha-y-velocidad-maxima.md))
- [ ] Si falta un dato, mostrar un guion
- [ ] En cada ficha, un botón "Comparar con otro tren" que abra el comparador con ese tren ya elegido
- [ ] Un enlace al comparador desde el catálogo
- [ ] En celular, que se lea bien (columnas angostas o una tabla que se desliza hacia el costado)

### Por dónde empezar
- `app/templates/catalogo/comparador.html`: el borrador (usa clases del estilo viejo)
- `app/routes.py`: la ruta, por ejemplo `/comparar?a=1&b=2`
- `app/templates/tren_detalle.html`: el botón

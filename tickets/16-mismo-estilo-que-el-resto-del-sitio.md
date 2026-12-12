# #16 · Mapa: mismo estilo que el resto del sitio

**Etiquetas:** mapa  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/16

### Qué queremos
La página del mapa quedó con otro estilo que el resto del sitio: el título usa otra letra y otro tamaño que "Catálogo de trenes", el selector de estación se ve suelto y el aviso "Cargando la red ferroviaria…" es texto común debajo del mapa.

### Qué tiene que tener
- [ ] El título con el mismo estilo que el del catálogo
- [ ] "Ir a una estación" con el mismo estilo que los filtros del catálogo (etiqueta en negrita arriba de la caja)
- [ ] Mientras carga, un aviso visible sobre el mapa (no abajo) que desaparezca al terminar
- [ ] Si la carga falla, que el mensaje de error se note (por ejemplo, en un recuadro)
- [ ] El dato "301 estaciones en la red" puede quedar como texto chico arriba del mapa
- [ ] En celular: que el mapa tenga buen alto y el selector no se salga de la pantalla

### Por dónde empezar
- `app/templates/mapa/index.html`: hoy usa clases del estilo viejo (`font-display`, `text-3xl`, `mt-5`)
- `app/static/css/archivo.css`: se pueden reusar `.titulo-pagina` y los estilos de `.filtros`

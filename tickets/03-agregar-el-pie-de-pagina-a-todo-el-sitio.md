# #3 · Agregar el pie de página a todo el sitio

**Etiquetas:** good first issue, todo el sitio  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/3

### Qué queremos
Hoy las páginas terminan de golpe después del contenido. Queremos un pie de página que aparezca abajo de todo, en todas las páginas.

Ya hay un borrador en `app/templates/components/_footer.html`, pero no se muestra en ninguna página y usa clases de estilo que no existen en nuestro CSS. Conviene rehacerlo con el estilo actual del sitio.

### Qué tiene que tener
- [ ] El emblema "AF" y el nombre "Archivo Ferroviario", con una frase corta sobre el proyecto
- [ ] Enlaces a Inicio, Catálogo y Mapa (y a las secciones nuevas cuando existan)
- [ ] Créditos con enlace: mapa de OpenStreetMap, estaciones de Buenos Aires Data y fotos de Wikimedia Commons
- [ ] Fondo oscuro como la portada del inicio, con letra clara
- [ ] En celular, todo apilado en una sola columna

### Por dónde empezar
- `app/templates/components/_footer.html`: el contenido del pie
- `app/templates/base.html`: incluirlo debajo del `<main>`
- `app/static/css/archivo.css`: los estilos (los colores del sitio están definidos arriba de todo)

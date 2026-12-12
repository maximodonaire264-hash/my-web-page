# #23 · Guardar trenes favoritos

**Etiquetas:** ficha del tren, sección nueva  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/23

### Qué queremos
Que cualquiera pueda marcar sus trenes preferidos y volver a encontrarlos después, sin crear una cuenta. Los favoritos quedan guardados en el navegador de cada persona.

### Qué tiene que tener
- [ ] Un botón "Guardar en favoritos" en la ficha del tren, que pase a "Quitar de favoritos" al tocarlo
- [ ] Opcional: una estrella chica en la esquina de cada tarjeta del catálogo
- [ ] Una página "Mis favoritos" con las tarjetas de los trenes guardados
- [ ] Si no hay ninguno, un mensaje que explique cómo guardar
- [ ] Los favoritos siguen ahí al cerrar y volver a abrir el navegador
- [ ] Un enlace a "Mis favoritos" (en el menú o junto al catálogo) con la cantidad guardada

### Por dónde empezar
- `app/static/js/favoritos.js`: ya existe pero está vacío
- El borrador `app/templates/catalogo/detalle.html` tiene una idea del botón
- Los favoritos se pueden guardar en el navegador con `localStorage`

# #10 · Catálogo: mostrar cuántos trenes hay y un botón para limpiar la búsqueda

**Etiquetas:** good first issue, catálogo  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/10

### Qué queremos
Cuando se busca en el catálogo, no queda claro cuántos resultados hay ni cómo volver a ver todo.

### Qué tiene que tener
- [ ] Arriba de la grilla, un texto chico: "3 trenes" (o "1 tren" si es uno solo)
- [ ] Se actualiza mientras escribís en el buscador o cambiás el tipo
- [ ] Un enlace "Limpiar búsqueda" que aparece solo cuando hay algo escrito o un tipo elegido, y vuelve a mostrar todo
- [ ] El contador no tiene que aparecer en la grilla del inicio

### Por dónde empezar
- `app/templates/catalogo.html` y `app/templates/_lista_trenes.html` (la lista también la usa el inicio, de ahí el último punto)
- Hay un ejemplo de contador en el borrador `app/templates/catalogo/lista.html`

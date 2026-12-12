# #11 · Catálogo: mejor mensaje cuando la búsqueda no encuentra nada

**Etiquetas:** good first issue, catálogo  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/11

### Qué queremos
Si buscás algo que no está, hoy aparece solo "No se encontraron trenes." en letra común. Queremos un mensaje más amable que ayude a seguir buscando.

### Qué tiene que tener
- [ ] Repetir lo que se buscó: "No encontramos trenes que se llamen «Talgo»"
- [ ] Si además hay un tipo elegido, mencionarlo
- [ ] Una sugerencia: probar con otra palabra o ver todo el catálogo
- [ ] Un botón "Ver todo el catálogo"
- [ ] Opcional: un dibujo simple (una vía vacía, una señal en rojo)
- [ ] Que se vea centrado y con aire, no pegado a los filtros

### Por dónde empezar
- `app/templates/_lista_trenes.html`: el mensaje está en la parte del `{% else %}`
- La función `buscar` de `app/routes.py` puede pasarle a la página lo que se buscó

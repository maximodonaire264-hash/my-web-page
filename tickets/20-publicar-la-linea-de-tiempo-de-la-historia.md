# #20 · Publicar la línea de tiempo de la historia ferroviaria

**Etiquetas:** sección nueva, contenido  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/20

### Qué queremos
Una página que cuente la historia del tren en la Argentina como una línea de tiempo vertical, con fechas y hechos importantes. Hay un borrador en `app/templates/historia/linea_tiempo.html` con 4 hitos de ejemplo, pero todavía no se puede visitar ni está en el menú.

### Qué tiene que tener
- [ ] La página en `/historia`, con su enlace en el menú
- [ ] Una línea vertical con un punto por hito: año grande, título y un párrafo corto
- [ ] Revisar los 4 hitos de ejemplo (hay que confirmar fechas y nombres con fuentes) y llevar la lista a por lo menos 8
- [ ] Cada hito con su fuente, igual que las fichas de trenes
- [ ] Si un hito tiene que ver con un tren del catálogo, enlazar a su ficha (por ejemplo, la llegada de los coches Toshiba o de los CSR al Mitre)
- [ ] Opcional: una foto chica en algunos hitos
- [ ] Mismo estilo que el resto del sitio, y que se lea bien en celular

### Por dónde empezar
- `app/templates/historia/linea_tiempo.html`: el borrador
- `app/routes.py`: agregar la ruta `/historia`
- `app/templates/components/_navbar.html`: el enlace del menú (ver [#5](05-menu-desplegable-para-celular.md))

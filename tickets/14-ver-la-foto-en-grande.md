# #14 · Ficha del tren: ver la foto en grande

**Etiquetas:** ficha del tren  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/14

### Qué queremos
Las fotos de las fichas tienen mucho detalle (la Baldwin en la Patagonia, la descarga de los Toshiba en el puerto), pero se ven en un recuadro chico. Queremos poder tocarlas y verlas en grande.

### Qué tiene que tener
- [ ] Al tocar la foto, se abre ampliada encima de la página, con fondo oscuro
- [ ] Debajo de la foto ampliada, el crédito (autor y licencia), igual que en la ficha
- [ ] Se cierra con una ✕, tocando afuera de la foto o con la tecla Escape
- [ ] En celular, la foto ocupa todo el ancho
- [ ] Alguna pista de que se puede ampliar (un ícono de lupa en la esquina, o el cursor)

### Por dónde empezar
- `app/templates/tren_detalle.html`
- El elemento `<dialog>` de HTML ya resuelve el fondo oscuro y el cierre con Escape, con muy poco código

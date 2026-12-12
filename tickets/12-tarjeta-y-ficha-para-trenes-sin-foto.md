# #12 · Tarjeta y ficha para trenes sin foto

**Etiquetas:** good first issue, catálogo, ficha del tren  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/12

### Qué queremos
Si un tren se carga sin foto, su tarjeta queda más corta que las demás y desarma la grilla, y en la ficha queda un hueco. Queremos un reemplazo prolijo.

### Qué tiene que tener
- [ ] Un recuadro del mismo tamaño que las fotos, con fondo gris suave
- [ ] Adentro, un ícono de tren simple o el tipo de tren ("Locomotora a vapor") en la letra de los rótulos
- [ ] Se ve igual en el inicio, el catálogo y la ficha
- [ ] Para probarlo: cargar un tren sin foto (o quitarle la foto a uno por un rato)

### Por dónde empezar
- `app/templates/components/_card_tren.html`: la tarjeta
- `app/templates/tren_detalle.html`: la ficha
- El borrador `app/templates/catalogo/detalle.html` tiene una idea ("Sin foto")

# #13 · Ficha del tren: sección "Otros trenes" al final

**Etiquetas:** ficha del tren  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/13

### Qué queremos
Cuando alguien termina de leer una ficha, la única salida es "Volver al catálogo". Queremos sugerirle otros trenes para seguir recorriendo.

### Qué tiene que tener
- [ ] Un título como "Seguí recorriendo" debajo de la ficha
- [ ] Hasta 3 tarjetas de otros trenes: primero los del mismo tipo y después cualquier otro
- [ ] Usar la misma tarjeta que el catálogo (`components/_card_tren.html`)
- [ ] No mostrar nunca el tren que estás viendo
- [ ] Si no hay otros trenes, no mostrar la sección

### Por dónde empezar
- `app/templates/tren_detalle.html`
- La función `tren_detalle` de `app/routes.py` tiene que buscar esos trenes y pasárselos a la página

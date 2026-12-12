# #17 · Mapa: un color por línea y una leyenda

**Etiquetas:** mapa  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/17

### Qué queremos
Todas las vías se dibujan con el mismo azul y todas las estaciones son puntos blancos iguales, así que no se distingue el Mitre del Roca. Queremos pintar cada línea de su color y agregar una leyenda.

En el mapa están estas líneas: Belgrano Norte, Belgrano Sur, Mitre, Roca, San Martín, Sarmiento, Tren de la Costa y Urquiza. Ojo: Belgrano Norte, Tren de la Costa y Urquiza tienen estaciones pero no el recorrido dibujado, así que su color solo se va a ver en los puntos.

### Qué tiene que tener
- [ ] Un color distinto para cada línea, en las vías y en el borde de las estaciones (ideal: los colores de la señalética oficial de cada línea)
- [ ] Una leyenda en una esquina del mapa: muestra de color + nombre de la línea
- [ ] La leyenda también explica que los puntos son estaciones y las líneas, recorridos
- [ ] Que los colores se distingan bien entre sí y sobre el fondo del mapa
- [ ] En celular, que la leyenda se pueda esconder o no tape el mapa
- [ ] Opcional: tocar una línea en la leyenda para ver solo esa

### Por dónde empezar
- `app/static/js/mapa.js`: la parte de `style` decide el color de cada cosa
- `app/static/css/archivo.css`: el estilo de la leyenda

# #9 · Inicio: bloque "Explorá el archivo" con accesos a cada sección

**Etiquetas:** inicio  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/9

### Qué queremos
Al final del inicio, una fila de tarjetas que lleven a las otras secciones del sitio, para que no todo pase por el catálogo. Hay una idea parecida en el borrador `app/templates/main/index.html` (tres bloques con un borde de color arriba).

### Qué tiene que tener
- [ ] Una tarjeta por sección: título, una frase corta y una flecha →
- [ ] Arrancar con Catálogo y Mapa, y sumar Glosario, Historia y Trivia a medida que se publiquen
- [ ] Se puede tocar toda la tarjeta, no solo el título
- [ ] Mismo estilo que las tarjetas de trenes (borde fino, fondo claro, se marca al pasar el mouse)
- [ ] En celular, una debajo de la otra

### Por dónde empezar
- Componente nuevo en `app/templates/components/`, incluido al final de `app/templates/index.html`
- Estilos en `app/static/css/archivo.css`

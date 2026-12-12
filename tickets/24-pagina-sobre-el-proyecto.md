# #24 · Página "Sobre el proyecto"

**Etiquetas:** good first issue, sección nueva, contenido  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/24

### Qué queremos
Una página que cuente qué es el Archivo Ferroviario, quién lo hace y de dónde sale la información.

### Qué tiene que tener
- [ ] Qué es el proyecto y por qué existe (un par de párrafos)
- [ ] Quiénes lo hacen
- [ ] De dónde salen los datos, con sus licencias: estaciones y recorridos de Buenos Aires Data, mapa de OpenStreetMap, fotos de Wikimedia Commons y las fuentes de cada ficha
- [ ] Cómo sugerir una corrección o un tren nuevo (por ejemplo, un enlace para abrir un issue en GitHub)
- [ ] El enlace a esta página va en el pie de página (ver [#3](03-agregar-el-pie-de-pagina-a-todo-el-sitio.md)); no hace falta sumarlo al menú de arriba
- [ ] Texto con la misma letra que la descripción de las fichas, cómoda para leer

### Por dónde empezar
- Plantilla nueva, por ejemplo `app/templates/sobre.html`, que extienda `base.html`
- `app/routes.py`: la ruta `/sobre`
- El `README.md` ya explica de dónde salen los datos

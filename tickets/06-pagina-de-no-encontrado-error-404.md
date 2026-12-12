# #6 · Página de "no encontrado" (error 404)

**Etiquetas:** good first issue, todo el sitio  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/6

### Qué queremos
Si alguien entra a una dirección que no existe (por ejemplo `/tren/999` o `/cualquiercosa`), aparece una pantalla blanca con un mensaje en inglés. Queremos una página propia, en castellano y con onda ferroviaria.

### Qué tiene que tener
- [ ] Un título del estilo "Esta estación no figura en el recorrido" (o la frase que más guste)
- [ ] Una línea que explique que la página no existe o se movió
- [ ] Botones para ir al inicio y al catálogo
- [ ] La barra de arriba (y el pie, cuando exista) como en cualquier otra página

### Por dónde empezar
- Plantilla nueva `app/templates/404.html` que extienda `base.html`
- En `app/routes.py`, indicarle a Flask que use esa página para el error 404 (con `@bp.app_errorhandler(404)`)

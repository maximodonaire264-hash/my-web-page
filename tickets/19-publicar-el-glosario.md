# #19 · Publicar el Glosario

**Etiquetas:** sección nueva  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/19

### Qué queremos
Una página con los términos ferroviarios que aparecen en las fichas (trocha, ténder, bogie…), para que cualquiera las pueda entender. Ya hay un borrador en `app/templates/main/glosario.html` con 6 términos, pero todavía no se puede visitar, no está en el menú y su buscador no funciona.

### Qué tiene que tener
- [ ] La página en `/glosario`, con su enlace en el menú de arriba
- [ ] Mismo estilo que el resto del sitio (títulos, colores y letras de `archivo.css`)
- [ ] Un buscador que filtra los términos mientras escribís, con un mensaje si no hay coincidencias
- [ ] Al menos 15 términos en total. Ideas: andén, catenaria, coche motor, formación, locomotora, paso a nivel, ramal, señal, tercer riel, ténder
- [ ] Cada término con una definición corta y fácil de entender
- [ ] Opcional: las letras del abecedario arriba, para saltar a cada letra

### Por dónde empezar
- `app/templates/main/glosario.html`: el borrador. Usa clases del estilo viejo y una herramienta (Alpine, el `x-data`) que no está cargada en el sitio; conviene hacer el buscador con un poco de JavaScript propio
- `app/routes.py`: agregar la ruta `/glosario`
- `app/templates/components/_navbar.html`: sumar el enlace al menú (en celular va a hacer falta [#5](05-menu-desplegable-para-celular.md))

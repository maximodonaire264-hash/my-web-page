# #21 · Armar la Trivia

**Etiquetas:** sección nueva  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/21

### Qué queremos
Un juego de preguntas sobre trenes argentinos: una pregunta por pantalla, con opciones para elegir y una explicación después de cada respuesta. Ya hay dos borradores (`app/templates/quiz/index.html` y `app/templates/quiz/pregunta.html`), pero faltan las preguntas, la página y el estilo.

### Qué tiene que tener
- [ ] La página en `/trivia`, con su enlace en el menú
- [ ] Una pantalla de inicio con una frase y un botón "Empezar"
- [ ] 10 preguntas con 3 o 4 opciones cada una, basadas en lo que cuentan las fichas, el glosario y la historia
- [ ] Arriba de cada pregunta: "Pregunta 3 de 10"
- [ ] Al responder: la opción correcta se marca en verde y la elegida, si estuvo mal, en rojo. Que no dependa solo del color: sumar un ✓ o una ✗
- [ ] Después de responder, la explicación y un botón "Siguiente pregunta"
- [ ] Al final, el puntaje ("Respondiste bien 7 de 10") y un botón "Jugar de nuevo"
- [ ] Opcional: en la explicación, un enlace a la ficha del tren o al término del glosario
- [ ] Mismo estilo que el resto del sitio, con botones grandes y cómodos de tocar en celular

### Por dónde empezar
- Los borradores en `app/templates/quiz/` usan htmx para pasar de pregunta sin recargar la página (el buscador del catálogo ya lo usa)
- Las preguntas se pueden guardar en un archivo parecido a `app/catalogo_inicial.py`, por ejemplo `app/preguntas.py`
- `app/routes.py`: las rutas de la trivia

# #7 · Vista previa al compartir un enlace del sitio

**Etiquetas:** todo el sitio  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/7

### Qué queremos
Cuando se pega un enlace del sitio en WhatsApp, Telegram o redes, aparece sin foto ni descripción. Queremos que se vea una tarjetita con título, una frase y una foto.

### Qué tiene que tener
- [ ] Inicio: la foto de Retiro, el nombre del sitio y la frase de la portada
- [ ] Ficha de un tren: la foto y el nombre de ese tren, con el comienzo de su descripción
- [ ] Resto de las páginas: la foto de Retiro y una descripción general del sitio
- [ ] Que cada página pueda cambiar su título, frase y foto sin repetir código

### Por dónde empezar
- `app/templates/base.html`: las etiquetas `og:title`, `og:description` y `og:image` en el `<head>`, dentro de un bloque que cada página pueda reemplazar. La dirección de la foto tiene que ser completa (`url_for(..., _external=True)`)
- `app/templates/tren_detalle.html`: completar ese bloque con los datos del tren
- Ojo: WhatsApp solo puede leer la vista previa cuando el sitio esté publicado en internet. En local se puede revisar mirando el código fuente de la página

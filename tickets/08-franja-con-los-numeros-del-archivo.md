# #8 · Inicio: franja con los números del archivo

**Etiquetas:** inicio  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/8

### Qué queremos
Debajo de la portada del inicio, una franja angosta con algunos números que muestren de un vistazo lo que hay en el archivo. Por ejemplo:

> **3** trenes documentados · **301** estaciones en el mapa · el más antiguo es de **1922**

### Qué tiene que tener
- [ ] Tres datos, cada uno con el número grande (en la letra de los rótulos) y el texto chico debajo
- [ ] Los números se calculan solos: si se carga un tren nuevo, el número sube sin tocar la página
- [ ] Separadores finos entre los datos, como los bordes que ya usa el sitio
- [ ] En celular, que entren bien (en fila si caben, o uno debajo del otro)

### Por dónde empezar
- Componente nuevo en `app/templates/components/`, incluido en `app/templates/index.html` después de la portada
- La función `index` de `app/routes.py` tiene que pasarle los números
- La cantidad de estaciones se puede contar desde el archivo del mapa (`instance/red-ferroviaria.geojson`), o dejar ese dato para más adelante

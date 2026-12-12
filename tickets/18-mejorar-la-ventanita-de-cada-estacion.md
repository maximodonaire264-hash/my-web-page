# #18 · Mapa: mejorar la ventanita de cada estación

**Etiquetas:** good first issue, mapa  
**Issue en GitHub:** https://github.com/maximodonaire264-hash/my-web-page/issues/18

### Qué queremos
Al tocar una estación o un recorrido aparece una ventanita con texto plano. Queremos que tenga el estilo del sitio y se lea mejor.

### Qué tiene que tener
- [ ] El nombre de la estación grande, en la letra de los rótulos
- [ ] La línea como una etiqueta de color (con el color definido en [#17](17-un-color-por-linea-y-una-leyenda.md))
- [ ] Ramal y zona debajo, más chicos y en gris
- [ ] Mostrar bien escritos los nombres que vienen de los datos: "San Martin" → "San Martín", "Tren De La Costa" → "Tren de la Costa" (también en el selector "Ir a una estación")
- [ ] Opcional: un enlace "Copiar enlace a esta estación". El mapa ya abre una estación si la dirección termina en algo como `/mapa?estacion=Miguelete&linea=Mitre`

### Por dónde empezar
- `app/static/js/mapa.js`: la función `ficha` arma la ventanita
- `app/static/css/archivo.css`: los estilos (las ventanitas del mapa usan la clase `.leaflet-popup-content`)

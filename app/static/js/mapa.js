import { Canvas, CircleMarker, GeoJSON, LeafletMap, TileLayer } from '../vendor/leaflet/leaflet.js';

const contenedor = document.getElementById('mapa');
const estado = document.getElementById('mapa-estado');
const selector = document.getElementById('estacion');
const mapa = new LeafletMap(contenedor, { renderer: new Canvas() }).setView([-34.6, -58.45], 10);
new TileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
  maxZoom: 19,
  attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
}).addTo(mapa);

function ficha(datos) {
  const panel = document.createElement('div');
  const titulo = document.createElement('strong');
  titulo.textContent = datos.nombre || datos.ramal;
  panel.append(titulo);
  const detalles = [`Línea ${datos.linea}`, datos.nombre ? datos.ramal : datos.destino, datos.zona];
  for (const texto of detalles.filter(Boolean)) {
    const fila = document.createElement('div');
    fila.textContent = texto;
    panel.append(fila);
  }
  return panel;
}

async function cargarRed() {
  const respuesta = await fetch(contenedor.dataset.red);
  if (!respuesta.ok) throw new Error('Red no disponible');
  const datos = await respuesta.json();
  const estaciones = [];
  const red = new GeoJSON(datos, {
    style: (feature) => feature.geometry.type === 'Point'
      ? { color: '#183745', fillColor: '#fff', fillOpacity: 1, weight: 2 }
      : { color: '#1d6092', weight: 3, opacity: 0.8 },
    pointToLayer: (_, posicion) => new CircleMarker(posicion, { radius: 5 }),
    onEachFeature: (feature, capa) => {
      capa.bindPopup(() => ficha(feature.properties));
      if (feature.geometry.type === 'Point') {
        estaciones.push({ datos: feature.properties, capa });
      }
    },
  }).addTo(mapa);
  if (!red.getBounds().isValid()) {
    estado.textContent = 'La red todavía no tiene datos.';
    return;
  }
  const verRed = () => mapa.fitBounds(red.getBounds(), { padding: [16, 16], maxZoom: 14 });
  verRed();
  estaciones.sort((a, b) => a.datos.nombre.localeCompare(b.datos.nombre, 'es'));
  estaciones.forEach(({ datos }, i) => {
    selector.add(new Option(`${datos.nombre} · ${datos.linea}`, String(i)));
  });
  selector.disabled = estaciones.length === 0;
  selector.addEventListener('change', () => {
    if (selector.value === '') {
      mapa.closePopup();
      verRed();
    } else {
      const { capa } = estaciones[Number(selector.value)];
      mapa.setView(capa.getLatLng(), 15, { animate: false });
      capa.openPopup();
    }
  });
  const parametros = new URLSearchParams(window.location.search);
  const inicio = estaciones.findIndex(({ datos }) =>
    datos.nombre === parametros.get('estacion') && datos.linea === parametros.get('linea'));
  if (inicio >= 0) {
    selector.value = String(inicio);
    selector.dispatchEvent(new Event('change'));
  }
  estado.textContent = `${estaciones.length} estaciones en la red.`;
}

cargarRed().catch(() => {
  estado.textContent = 'No se pudo cargar la red. Verificá que se haya ejecutado seed.py y recargá el mapa.';
});

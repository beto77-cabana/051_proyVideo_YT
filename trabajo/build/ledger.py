import json,statistics,collections,math,pathlib
from collections import Counter
import numpy as np
D=pathlib.Path(__file__).resolve().parent.parent/'data'
cat=json.loads((D/'canal.json').read_text());tx=json.loads((D/'texto.json').read_text());meas=json.loads((D.parent/'med/allmed.json').read_text());peaks=json.loads((D/'picos.json').read_text());falls=json.loads((D/'falls.json').read_text());cues=json.loads((D/'cues.json').read_text());
ABCD='ABCD';idx={q['c']:q for q in cat if q['c']}; names=['Travesía','Vuelo','Locomotora','Naufragio']
def tc(t):return f'{int(t//60):02}:{int(t%60):02}'
def hms(t):return f'{int(t//60):02}:{t%60:06.3f}'
def link(v,t=0):return (v if 'http' in v else idx[v[0]]['link'])+f'&hl=es&t={int(t)}s'
legend={'R':'Escena','G':'Esquema','M':'Mapa','F':'Tarjeta','X':'Indefinido'}
expl={'R':'Escena o detalle de aspecto fotográfico a campo completo, con o sin rótulo. No implica imagen real.','G':'Ilustración técnica, comparación, diagrama, vista interior o modelo aislado como fondo principal.','M':'Cartografía o globo dominante, también rutas y redes.','F':'Fotografía o inserto con marco, fondo secundario o soporte de presentación visible. No prueba archivo real.','X':'Negro, transición u otra lectura indecidible. Un único código por muestra.'}
raw={'A':'''Bote al amanecer|Remero en cubierta|Buque cenital|Dos barcos|Puesto interior|M:Ruta del Pacífico
Brújula|En cubierta|Taller|Fibra|Bote de perfil|G:Vista frontal acotada
G:Planta abierta|Habitáculo|Acceso estrecho|Vista lateral|G:Sección del casco|Casco en seco
Remos|Escotilla|F:Salida con fecha|F:Mar y duración|M:Trayecto y días|Proa y cabo
Oleaje|Bote entre olas|G:Flotador y cabo|G:Bote y línea|Remero de espaldas|F:Mar picado
Bote pequeño|Objeto sumergido|Bote de noche|Remar con luz|Mar de costado|Cubierta con fecha
Interior rojo|Trabajo a bordo|Display|Paneles|G:Buque y visor|Pantallas
Radar|Cubierta oscura|F:Dispositivo portátil|Radio en mano|Interior y timón|Océano y meses
Bidón|Envases junto al bote|G:Desalinizador|Recipiente|Agua recogida|Equipo en cubierta
Beber|Puesto vacío|Textura del mar|Círculo y bandejas|Cocinar a bordo|Interior y comida
Preparación|Calamar|Pez con fecha|Bañera|Elevar pez|Remar
M:Trazado y paladas|M:Dos distancias|Bote lejano|Ritmo de remo|Manos|Tienda polar
Exterior junto al casco|Reparación|G:Perfil en flotación|Mano y objeto|Vista alta del bote|M:Isla
Superficie marina|Bote a oscuras|Bote en ola|Bote con sol|Ciclón cenital|Animal bajo agua
F:Fotos del ciclón|M:Ruta y distancia|Ola|F:Remero tumbado|Interior oscuro|Camastro
G:Sección de madera|Dormir|M:Costa australiana|Bote aéreo|M:Recorrido corto|Marco de ventana real
Señales a bordo|M:Zona de llegada|Varada|F:Público|Bote en costa|G:Bote y fondo inclinado
M:Ruta completa|Bote desde atrás|Embarcaciones|M:Sudamérica|M:Bahía|F:Retrato en bote
G:Dos botes|G:Comparación de duración|Interior mirando afuera|Remero y minutos|F:Foto del bote|Perfil final''',
'B':'''Avión en pista|Aproximación nocturna|Cabina de pasaje|Motor y operador|Compartimento|Avión en tierra
Pasillo y pilotos|Mano y reloj|Avión en pista|Puesto de mando|Tripulación|Litera y uniforme
Cuatro pilotos|Conversación en cabina|X:Muy oscuro|M:Globo|Tren de aterrizaje|Volumen en plataforma
Avión y toneladas|Motor|Carga|Entrada de datos|Hotel|Gorra y ciudad
Reunión|Avión desde arriba|Pista costera|Tren de aterrizaje|G:Sección de fuselaje|Avión en pista al ocaso
G:Zonas del avión|Dos pilotos|Vuelo nocturno|Puerta y litera|Pasillo|Reunión
Pasajeros|Pasajeros dormidos|G:Litera sobre cabina|Desde litera|Luz de lectura|Dormir
Mano y ventana|Litera|Relevo|Pasillo|Puesto de mando|Puesto y noche
Bandejas|Comida en cabina|Comidas|M:Pacífico norte|Piloto e islas|Motor desde ventana
Dos motores|M:Aeropuertos alternos|Umbral de pista|G:Radar en sección|Pantalla|Torre o control
G:Avión por sistemas|G:Detalle interior|Tormenta|Avión en nube|Piloto y giro|M:Esfera
Pasajero|M:Meridianos|Terminal|M:Dos ciudades|Pasajera|Reloj
M:Arco sobre globo|Pilotos y horas|Cortina|Cabina desde atrás|Cabina con tres personas|Aproximación
Vista urbana|Avión y porcentaje|Ala|Ventanilla nocturna|Pilotos conversando|Instrumentos
Llegada|Ruedas y hora|Piloto|Inspección|Calle|Cortinas
Desayuno|Medidor|Despegue oscuro|X:Transición oscura|Motor|Operación en tierra
Observación de plataforma|Despegue lateral|Camión de combustible|Interior y horas|Reloj de piloto|Terminal
Hotel|Documentación|Litera|Tripulación en plataforma|Aeropuerto|Carga
Embarque|Avión y ciudad|Avión en noche|M:Globo|Asiento de pasajeros|Litera
Reunión|Aproximación|Isla|Vuelo sobre el mar|Avión entre nubes''',
'C':'''Tanque bajo bastidor|G:Depósito y consumo|Tren en llanura|Vagones|F:Foto sobre mesa|G:Locomotora en sección
Locomotora lateral|F:Retrato de máquina|G:Depósito sobre balanza|Locomotora en vía|Perfil con número|F:Composición de vagones
G:Consumo anual|G:Locomotora a escala|F:Foto con operario|Perfil bajo|Máquina completa|F:Locomotora de frente
Piezas en fila|Estación de carga|G:Ocho probetas|G:Tres niveles|Palanca aislada en superficie|Locomotora en vía
Enganche|G:Depósito y reloj|Tren aéreo|Carga a granel|Tren en curva|Tren largo
G:Mando y probeta|Bogies|Neumático|Rueda de acero|G:Dos superficies|Vagón
Locomotora desde arriba|Tren sobre campo|F:Cabina de camión|G:Vagón y cilindro|Tolvas desde arriba|Locomotora en taller
Vagones cenitales|Fila de tolvas|Color del motor|G:Corte del motor|G:Cadena energética|Generador en taller
Locomotora interior|Máquina en rieles|Bogie|G:Motor y pistón|Frontal bajo|Vías y máquinas
Techo del tren|Garganta montañosa|G:Flujo y probetas|Tren en curva|Locomotoras combinadas|Conductor
G:Control distribuido|G:Esquemas comparados|X:Transición dividida|Curva en Australia|G:Matriz de vagones|G:Escala de comparación
M:Costa de Australia|Tren en curva|X:Transición oscura|Tren en montaña|Rueda sobre vía|G:Ruta de energía
G:Ventilación en corte|Puesto de mando|Rueda y carril|Enganche|Locomotora desde arriba|Vista aérea
Exterior y cifra|G:Tanque y probeta|Playa de vías|Máquina aislada en vías|G:Pistón en dos vistas|G:Detalle circular
Invierno|Taller|G:Dos consumos|Vía en perspectiva|Frente de tren|G:Optimización
G:Perfil de pendiente|Volante|Cabina y porcentaje|Tren en curva|Máquina verde|G:Dos líquidos
Escala con vehículo|Vehículo de servicio|Repostaje|F:Foto histórica|Vías y cisterna|Grúa y operarios
Camión y manguera|G:Perfil ilustrado|Tren a baja luz|Vista baja|F:Foto superpuesta|M:Australia
Servicio|Operario y locomotora|G:Segundo tanque|G:Bajos de máquina|Puente|Vía en curva
Locomotora en entorno árido|Cisterna|G:Corte de cisterna|Tren con vagón tanque|Cisterna y cifra|Máquina y duración
G:Flota de perfiles|G:Dos perfiles|F:Foto en nieve|Tren y cisterna|X:Transición dividida|G:Manguera y depósito
M:Punto de parada|M:Trayecto|M:Tiempo en destino|F:Foto de tren|Perfil en vías|G:Balanzas
G:Catenaria|Tren convencional|F:Vía y estación|Locomotora de costado|X:Transición oscura|Máquina y cifra
Tren y tonelada|Máquina y litros|Camión de servicio''',
'D':'''Marinero y balsa|G:Linterna explotada|F:Foto y procedencia|X:Transición oscura|Mar|Silueta en balsa
Balsa vista trasera|F:Imagen con fecha|F:Barco histórico|M:Itinerario|X:Transición oscura|Cubierta monocroma
F:Bote y sombras|Buque en blanco y negro|Buque y número|G:Recuento de personas|Hombre con chaleco|Hombre en mar
Agua|Salvamento monocromo|Subir a balsa|Apoyo de manos|G:Planta de balsa|G:Perfil de balsa
Agua y balsa|Imagen monocroma completa|Balsa desde muy arriba|G:Agua y galleta|G:Caja de comida|F:Equipo en fotos
Inventario sobre cubierta|Muelle y ciudad|X:Oscuro|Cenital de la balsa|Espalda al sol|Lona
Horizonte|Señal de humo|Barco lejano|Hombre y buque|Carguero|Hombre mirando
G:Reservas|G:Raciones de agua|Balsa cubierta|Sombra|Balsa y oleaje|Descanso
F:Dos imágenes|Noche estrellada|Caja y latas|Depósito|Detalle metálico|G:Alambre
Persona pescando|Vida submarina|Bajo la balsa|Cardumen|Fondo bajo la madera|G:Cebo y anzuelo
G:Pez a escala|Compartimento|Casco bajo agua|Pez y madera|G:Esquema biológico|Secado en cuerda
Balsa a pleno sol|Aves|Trabajar sobre tablas|Imagen monocroma completa|F:Dos fotos|Rostro y mar
Cordaje|Depósito y pescado|Hombre y balsa|G:Sal en vaso|G:Células y riñones|Balsa histórica a campo completo
Mano y tapa|M:Vientos y ecuador|Techo de balsa|Hombre y cordón|Agua por lona|G:Superficie colectora
G:Balance de lluvia|Recogida de agua|Pieza de pescado|Raciones secas|Nubes y mar|Pescado colgado
Plano general de balsa|Atardecer|Nochecita y vela de sombra|Luz de sol baja|F:Foto de luz distante|G:Fases lunares
Fecha sobre silueta|Luz de noche|Persona a contraluz|Aviones lejos|Avión y balsa|Oleaje
G:Balsa cenital aislada|Horizonte|M:Corrientes|M:Primer día|G:Casco y flecha|Paso de balsa
M:Ruta al oeste|M:Europa|Agua agitada|Balsa|Agua turbia|M:Amazonas
G:Matriz de volumen|G:Sección submarina|Balsa y arena|Pescadores|X:Transición oscura|Bote de pesca
M:Días hasta puerto|Báscula y médico|M:Dos ciudades|Oficina|Calle de época|G:Escala temporal
Prensa|Hombre y balsa|Ceremonia monocroma|M:Inglaterra|X:Transición oscura|Balsa en monocromo
Hombre en cubierta|Náufragos|Balsa desde arriba|F:Tarjetas de comparación|G:Escena en sección|Auditorio
F:Retrato con texto|Pasillo de barco|Comedor|Calle arbolada|Agua y madera|G:Agua y sal
Caja con linterna|Mar abierto'''}
logs=[];counts={}
for v in ABCD:
 items=[];lines=raw[v].splitlines()
 for line in lines:
  assert len(line.split('|'))==6 or line==lines[-1],(v,line)
  for word in line.split('|'):
   typ,txt=word.split(':') if ':' in word else ['R',word];t=len(items)*10;items.append([v,tc(t),t,typ,legend[typ],txt,link(v,t)])
 assert len(items)==math.ceil(idx[v]['s']/10),(v,len(items));counts[v]=Counter(x[3] for x in items);logs+=items
counts['total']=Counter(x[3] for x in logs)
if __name__=='__main__':
 for v,c in counts.items():print(v,sum(c.values()),c,[round(100*c[j]/sum(c.values()),1)for j in legend]);
 print('dips',Counter(k[2]+k[3] for k in falls));print('opens',[(a['v'],a['p50'],a['valles']) for a in meas[:4]]);json.dump(logs,open(D/'atlas.json','w'),ensure_ascii=False)

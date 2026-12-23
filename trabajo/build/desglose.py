from ledger import *
def ts(s):
 if ':' in s:
  a,b=s.split(':');return int(a)*60+float(b)
 return float(s)
# Editorial: tiempos de entrada aproximados, no fronteras de plano.
acts={
'A':'''0:00|Amenaza|La diferencia de tamaño entre petrolero y bote convierte dormir en un riesgo de colisión.|Pareja de escalas, noche, radar.
0:48|Contrato|Duración, vigilancia, agua, comida y estabilidad. El bote y la rutina prometen las respuestas.|Ruta completa, mar, vuelta a cubierta.
1:14|Refugio|Reducir el espacio a medidas, compartimentos y repuestos hace tangible el aislamiento.|Perfil, testero, planta, corte y escotilla.
3:09|Prueba previa|La dependencia eléctrica se dramatiza con un problema antes de la travesía definitiva.|Fechas y material enmarcado.
3:55|Primera prueba|El temporal da sentido al cabo y a la orientación del casco.|Olas, cabo, flotador, bote en planta.
4:50|Descanso|La profundidad desactiva la solución fácil del ancla. El descanso se trocea.|Fondo marino, noche, habitáculo, cuaderno.
6:12|Vigilancia|Se reparten rumbo y vigilancia entre piloto y avisos. Se anticipa un fallo que tardará en llegar.|Instrumento, esquema del buque, radio.
7:46|Agua|Se opone el peso de llevarlo todo a la producción diaria y al respaldo manual.|Garrafa, bidones, máquina, panel, vaso.
9:21|Comida|La dieta empaquetada depende también de agua y combustible; irrumpen capturas.|Cocina pequeña, escotilla, pescado.
10:50|Esfuerzo|Convertir kilómetros en paladas; la ruta y la línea recta no son equivalentes. Se vuelve a las manos.|Barca lateral, mapa por capas, manos.
12:06|Desgaste|Mantenimiento con la embarcación todavía en el agua. El lugar vuelve a tener importancia.|Trabajo al borde, perfil, islas.
13:01|Escalada|Olas, tormenta y deriva hacen trabajar la solución mostrada al principio.|Mar, ciclón, mapa y archivo aparente.
14:24|Fallo|Falla la protección ante buques; cambia la forma de dormir. El diseño pasa su examen final.|Punto de vista desde el ojo de buey, cama, sección.
15:20|Falsa llegada|Ver la costa no basta. El desplazamiento y la búsqueda prolongan la duda.|Mapa local, bucle, foto, helicóptero, bote.
16:23|Resultado|Se distingue la llegada del récord; la comparación cambia de ruta y de escala.|Playa, testigos, rutas, dos embarcaciones.
18:05|Círculo|Se asigna una medida a cada peligro y la travesía vuelve a la escala de una palada.|Resumen visual y plano abierto de salida.''',
'B':'''0:00|Dos relojes|Dieciséis horas en vuelo parecen dos en los relojes locales.|Pareja de aeropuertos, día, arco sobre el globo.
0:33|Dos contradicciones|Cuatro pilotos y dos puestos; el viaje de regreso requiere una escala.|Cabina, literas, avión en tierra.
0:57|Itinerario|El narrador promete seguir la jornada, el descanso, los alternos y la vuelta.|Pilotos caminando y reloj.
1:25|Restricción humana|La planificación está limitada por turnos y condiciones de descanso.|Puestos, litera y personal.
2:16|Restricción física|Alcance y combustible; la reserva también pesa y desplaza carga.|Globo, volumen, ruedas y carga.
3:43|Preparación|El vuelo empieza en el hotel y la reunión previa. Se asignan funciones antes de despegar.|Habitación, gorra, mesa y tren de aterrizaje.
4:48|Salida|El despegue abre un segundo lugar de trabajo que el pasajero no ve.|Avión, zonas internas resaltadas, pilotos.
5:28|Descanso|La clase de reposo y la posición de las literas materializan una norma.|Pasaje, mapa, entrada y radiografía de la cabina.
6:38|Turnos|Quién duerme al final importa al aterrizar. El relato delimita qué reconstruye.|Interior estrecho y relevo.
7:52|Seguridad cotidiana|Un detalle de la comida sirve para explicar un riesgo común a dos personas.|Bandejas dentro y fuera de cabina.
8:26|Desvíos|La geometría de la ruta y los aeródromos sustituyen la idea de un océano vacío.|Globo, motor, áreas alternativas, pista.
9:30|Trabajo invisible|Comunicaciones, parámetros, frío y monotonía explican la vigilancia.|Pantalla, corte del ala, tormenta.
10:46|Pago temporal|El cambio de fecha, la diferencia horaria y el cuerpo no miden lo mismo.|Reloj, globo con meridianos y ciudades.
12:16|Llegada|Relevo, reunión y aire menos denso cambian las condiciones de la aproximación.|Cabina, ciudad, ala, instrumentos.
14:04|Fin de servicio|Aparcar no es terminar el trabajo; revisión y descanso después del vuelo.|Rueda, inspección, hotel y desayuno.
15:01|Regreso asimétrico|Peso, altitud y viento vuelven relevante una parada de combustible en la costa.|Indicador, toneladas, despegue y cisterna.
16:31|Escala de la red|El descanso en tierra determina cuántos equipos se necesitan. Se contextualiza el récord.|Hotel, documentación, operaciones, otra ruta.
18:49|Círculo|El cansancio se gestiona de antemano. Vuelven el martes, las dos ciudades y la escala.|Cadena de imágenes resueltas y globo.''',
'C':'''0:00|Paradoja|Gran consumo por hora frente a gran eficiencia por tonelada transportada.|Bajos, depósito, tiempo, tren y carga.
0:33|Reglas|Recorrido declarado hipotético. Un depósito será el hilo de la historia.|Maniobra, foto, vía y corte.
0:56|Saldo|Diferenciar volumen nominal de reserva utilizable; el segundo valor gobierna el viaje.|Espacio entre ejes, ficha y balanza.
1:38|Precio y escala|Del coste de un tanque al de una red y a la carga del tren.|Retratos de máquinas, silueta y cifras anuales.
3:01|Acelerador|Cada posición tiene su gasto. El máximo horario no describe todo el viaje.|Mando, ocho probetas, enganches, reloj.
4:43|Rodadura|Reducir el gasto en llano y cambiar de litros por máquina a rendimiento por carga.|Ruedas al ras, comparación y plano largo.
6:48|Pago parcial|La masa transportada cambia el denominador de la eficiencia.|Vagones, vías y regreso al motor.
7:22|Cadena eléctrica|La energía cambia de forma antes de llegar a las ruedas; aparece la ventaja al arrancar.|Motor en corte, generador, eje y máquina completa.
9:05|Pendiente|Varias máquinas trabajan juntas y el reparto importa más que el tamaño aislado.|Subida, depósitos, control distribuido.
10:19|Caso límite|Un tren excepcional pone a prueba la intuición sobre masa y longitud.|Australia, matriz de vagones y ruta.
11:27|Frenado|Se invierte la función de los motores. La energía termina como calor en el sistema mostrado.|Rueda, mando, flujo inverso y ventiladores.
12:38|Espera|Incluso sin avanzar puede haber gasto y hay razones para no apagar siempre el motor.|Desvío, probeta, corte de motor e invierno.
14:44|Optimización|La anticipación del relieve modifica la actuación del maquinista o del sistema.|Perfil de vía y ordenador de a bordo.
16:02|Repostaje|La parada ya existe por otras razones; el combustible puede ir hacia el tren.|Camión, manguera, paso a nivel.
18:14|Objeción|Duplicar la capacidad desplaza el problema al espacio, al peso por eje y a la complejidad.|Dos tanques, cisterna, prueba histórica.
20:45|Contraste|Qué ocurre si falta combustible. Contrapunto: locomotora eléctrica e infraestructura.|Averías sobre mapa, dos máquinas y balanzas.
22:31|Reinicio|Se cierra el balance hipotético, llega el relevo y el indicador vuelve al comienzo.|Cifra de litros, tren, camión cisterna.''',
'D':'''0:00|Objeto|Una linterna sirve para algo distinto de iluminar. Se anuncia un rescate que aún no tiene explicación.|Manos, linterna desmontada, retrato, balsa aislada.
0:45|Contrato|Agua, alimento y deriva; tres preguntas y una promesa documental.|Superficie del mar y vuelta al náufrago.
1:00|Contexto|Se retrocede a la guerra, al buque y a la procedencia del tripulante.|Archivo aparente, mapa, tarjetas, fecha.
2:14|Hundimiento|La narración reduce una tripulación a una persona y pone el punto de vista al nivel del mar.|Barco, recuento visual, chaleco, agua.
3:27|Inventario|Dimensiones, flotación y provisiones. Se presenta el espacio donde ocurrirá casi todo.|Planta, alzado, ola, caja y retrato.
5:16|Aislamiento|Nadie lo busca donde está. Señales y un barco visible no garantizan rescate.|Sombra, humo, horizonte y buque lejano.
6:53|Ración|El agua almacenada se divide por días. El cuerpo es parte del presupuesto.|Depósito, marcas de reparto, reposo.
8:18|Agotamiento|Fuentes no idénticas sobre las provisiones. El inventario deja de bastar.|Tarjetas, caja, restos y recipiente.
8:35|Resorte|Se paga la primera promesa con un anzuelo y un sistema de pesca.|Metal, hilo, superficie y vista subacuática.
9:50|Alimento|De una galleta a un pez mayor; utensilio, conservación y aves amplían el sistema.|Diagrama, lata, pescado, secado, aves.
11:38|Calidad de prueba|Separa un episodio transmitido por relato de lo más documentado.|Tarjeta y vuelta a la persona.
12:09|Agua salada|La falta de agua abre una explicación física y fisiológica.|Depósito, mar, vaso, riñones y células.
13:07|Lluvia|Clima, superficie de recogida y volumen se transforman en un cálculo visible.|Flechas, lona, vaso y unidades acumuladas.
14:38|Reinicio|Un temporal daña el sistema que parecía resolverlo todo. Se pasa a la soledad y el tiempo.|Nubes, reserva, noche y fases lunares.
16:15|Falso rescate|Los aviones pasan sin resolver el problema. Se cambia la pregunta de quién a qué lo mueve.|Cielo, balsa y mar agitado.
17:02|Deriva|Vientos y corrientes convierten el tiempo en distancia, con estimaciones.|Planta, flechas y mapa atlántico.
18:29|Señal|El color del agua sirve de pista del río antes de ver la costa.|Turbidez, mapa, volumen y sección.
19:24|Rescate|El encuentro con los pescadores paga la supervivencia, no cierra aún la investigación.|Bote, ruta al puerto, examen y oficina.
20:58|Documento|Se vuelve al reconocimiento oficial y al alcance real de lo acreditado.|Prensa, ceremonia, retrato y comparaciones.
22:40|Epílogo|Lo que ocurrió después cambia la escala del personaje y devuelve la historia a tierra.|Auditorio, barco y calle.
23:29|Círculo|Se descartan falsas causas y reaparece la linterna, útil por una pieza que nadie ve.|Agua, sal, mapa, mano, linterna y océano.'''}
segs=[]
for v,q in acts.items():
 arr=[line.split('|') for line in q.splitlines()];
 for i,(t,block,body,image) in enumerate(arr):
  to=arr[i+1][0] if i+1<len(arr) else idx[v]['tiempo']; assert ts(to)>ts(t);segs.append([v,t,to,int(ts(to)-ts(t)),block,body,image,link(v,ts(t))])
windows={'A':'Bote, petrolero, nombre y noche','B':'Aeropuertos, relojes, ruta, motor y cabina','C':'Bastidor, tanque, consumo y comparación','D':'Balsa, linterna, foto y nombre','Amap':'Costa a costa, mapa con días y regreso a bordo','Aboat':'Del lateral del bote a la planta abierta','Awat':'De bidones en muelle a desalinizadora y vaso','Bair':'Tren de aterrizaje, briefing, rayos X, ciudad','Bmap':'Motores, globo, alternos y pista','Cmeas':'Del mando a la batería de probetas','Drain':'De la lona y el recipiente a área y milímetros','Dadrift':'Balsa cenital, horizonte y flechas atlánticas','Cchain':'Motor, generador, eje y cadena eléctrica','Dpart':'Tarjetas de ración, cielo, galletas y despensa','Bmath':'Meridianos, relojes y horas locales','Atrip':'Ruta, ola, interior y foto','Chold':'Bogie, ventiladores, techo, barrido y tren','Dbody':'Recipiente, balsa, beaker, riñones y células','Adist':'Palada y distancias sucesivas sobre un mapa','Btech':'Indicador, combustible, despegue y personal','Cflip':'Rueda, mando y frenado en corte','Dsalt':'Planta, alzado y personajes sobre balsa','Across':'De costa y bucle de deriva al helicóptero','Bcrew':'Pasajeros, globo, litera y sección frontal','Croll':'Acero y neumático, diagrama de resistencia','Dfx':'Tarjetas, aldea, fecha y fotos de barcos','Afinal':'Recapitulación: minutos, casco y embarcación','Bfinal':'Comidas, alternativa, hotel y fecha local','Cfinal':'Cabina, tren, contador y cisterna','Dfinal':'Agua, sal, mapa y regreso a la linterna'}
windows['Dbody']=windows['Dbody'].replace('beaker','vaso')
overlays=[('A',10.767,'9 d','Mixto','Número ámbar y texto blanco abajo; revelado sobre fondo azul.'),('A',24.9,'Fedor Konyukhov','Nombre','Nombre en inglés transliterado; x≈30; mayúsculas en y≈201, ≈24 px de alto.'),('A',47.4,'159 d','Mapa','Antípodas en pantalla, círculos y etiqueta roja sobre ruta.'),('A',51.9,'159','Cifra','Cambio de soporte: el dato pasa del mapa al bote.'),('A',489,'800','Cifra','El rótulo aparece sobre los bidones antes de la explicación.'),('A',672,'≈17 000 km','Mapa','Conviven cantidades: se construye una comparación, no es un corte por cada cifra.'),('A',935.5,'<20 km','Mapa','Caja roja, localizador de contexto y ruta en progreso.'),('B',2.633,'Tuesday','Fecha','Arriba a la izquierda, alrededor de x=28 y=20 en 448×252.'),('B',2.633,'Shenzhen / CHINA','Lugar','Texto claro x=30 y=180 caja ≈131×29; placa roja 28,213,43,13.'),('B',6.9,'Mexico City','Lugar','Variante del mismo sistema sobre fondo nocturno.'),('B',12.767,'2 Hours','Mixto','2 en ámbar; Hours en blanco en x≈56, y≈191. Arco de ruta.'),('B',25.4,'≈13 961','Cifra','Estado intermedio; evitar confundir un fotograma del contador con la cifra final.'),('B',29.5,'China Southern','Nombre','Texto blanco ≈180×24 en 30,195. Debajo del operador.'),('B',34.633,'2 Pilot Seats','Mixto','Primer dígito ámbar; blanco desde x≈56, y≈191.'),('B',291.4,'Shenzhen','Lugar','Reaparición de la ficha de aeropuerto.'),('B',376.5,'2 Bunks / 4 Pilots','Mixto','Dos cifras comparadas en una sola línea.'),('B',692,'14 HOURS','Mapa','Construcción sobre globo con dos círculos; confirmar cuadro estabilizado.'),('B',914,'100 TONNES','Cifra','Lectura de toneladas durante una variación, no ficha técnica.'),('C',4,'20,000 L','Cifra','Glifos en 30,168,133,42; unidad en cartucho ámbar.'),('C',9,'800 L','Esquema','Depósito de perfil; avance interno y referencia de volumen.'),('C',19,'1,500 KM','Cifra','Glifos en 30,168,98,42. No es el 100 del ASR.'),('C',21.267,'1 t','Mixto','Ámbar + blanco sobre un saco a escala humana.'),('C',211,'70 / 300 / 800','Esquema','Ocho columnas con rellenos parciales y tres órdenes.'),('C',340,'1/1000','Comparación','Fila superior de la comparativa de ruedas, sobre fondo oscuro.'),('C',1388.633,'18,170 L','Cifra','Regreso del indicador al punto de partida.'),('D',20.633,'Hainan / CHINA','Lugar','Lugar y franja roja conviven con una imagen sepia.'),('D',24.5,'Poon Lim','Nombre','Glifos ≈105×24 en 30,201 en la esquina inferior izquierda.'),('D',102.5,'08.03.1918','Fecha','La escritura se completa con un cursor; revisar el estado tras la animación.'),('D',223,'2.5 m','Esquema','Dimensión anclada fuera del objeto en planta.'),('D',751,'1 L / 35 g','Esquema','Comparación de sal y líquido antes de incorporar el organismo.'),('D',838.5,'1 m² / 1 L','Esquema','Se relacionan área, lluvia y volumen.'),('D',1438.267,'133 days','Mapa','Días sobre mapa; la linterna vuelve después.')]
if __name__=='__main__':
 print(Counter(x[0] for x in segs),len(overlays));print('web missing',set(x['v']for x in meas)-set(windows));print(len(segs),sum(x[3]for x in segs));

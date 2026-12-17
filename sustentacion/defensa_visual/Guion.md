# Segmentación glaciar con Sentinel-2

**12 minutos.** Sergio presenta las diapositivas 1 a 11. Arbués continúa de la 12 a la 24. Cada intervención dura seis minutos. Los tiempos incluyen el cambio al cuaderno en la lámina 13. Las indicaciones en cursiva son para el ensayo.

## Antes de proyectar

Abre [Glaciares.html](Glaciares.html) sin conexión. Avanza con → o espacio, retrocede con ← y usa F para pantalla completa. Inicio y Fin llevan a la primera y última lámina. N muestra u oculta el guion sobre la misma pantalla, así que úsala solo al ensayar. En la 4 pulsa M para alternar entre imagen y etiqueta. En las láminas 18, 19 y 20 haz clic en cualquier imagen para ampliarla y otro clic para volver. [El PDF](Glaciares.pdf) conserva las vistas comparadas sin controles.

Para la demostración de la lámina 17, usa el [cuaderno 00](../../notebooks/00_demostracion.ipynb). Puedes dejar ejecutadas las secciones 1 y 2 y mostrar la sección 3 en directo. La gráfica incrustada permite seguir si el cuaderno tarda en abrir. El tiempo incluye un cambio de pantalla en la lámina 13 o en la 17. Si hacen los dos, dejen ambos cuadernos abiertos y usen las frases breves de cada indicación.

## 01 · 00:00–00:15 · Sergio · Segmentación glaciar con Sentinel-2

*Señala el hielo claro y luego la roca. Deja una pausa después de la pregunta.*

Buenos días. Somos Sergio Pezo y Arbués Pérez. Estudiamos la segmentación de glaciares en los Andes peruanos. ¿La ventaja de una red que mira los píxeles vecinos se mantiene al cambiar de región?

## 02 · 00:15–00:41 · Sergio · Un mismo tamaño de imagen, distintas coberturas

*Recorre los tres recortes. Señala con el cursor el contorno cian del centro.*

El conjunto de Condori-Quispe y colaboradores contiene imágenes Sentinel-2 de la Cordillera Blanca y Vilcabamba. Cada recorte mide quinientos doce píxeles por lado y viene con una máscara alineada. Los porcentajes muestran que la proporción de hielo cambia mucho de una imagen a otra. Tenemos siete fechas de 2016 con cobertura desigual.

## 03 · 00:41–01:16 · Sergio · Los 18 canales del GeoTIFF, en orden

*Empieza por las tres filas resaltadas. Baja hacia la derecha a NDSI y a relieve.*

Vemos tres valores en la imagen de color natural, pero cada píxel tiene dieciocho entradas. Doce son bandas del sensor, entre ellas el infrarrojo cercano y el de onda corta. El NDSI aprovecha que la nieve suele reflejar más en verde que en infrarrojo de onda corta. También hay índices de vegetación y agua, y tres canales de relieve. Todos llegan en la misma cuadrícula de diez metros.

## 04 · 01:16–01:50 · Sergio · La tarea es delimitar el glaciar píxel a píxel

*Señala la lengua naranja. Pulsa M para mostrar la misma imagen y vuelve a la referencia. Pulsa M dos veces para alternar la etiqueta con la imagen.*

Esta lengua glaciar parece roca en la imagen. En la referencia, el naranja indica hielo cubierto por detritos y el cian, hielo limpio. La tarea T es delimitar el glaciar completo. Por eso las dos clases de hielo se convierten en una sola durante el entrenamiento. Conservamos las etiquetas originales para saber después cuál de los dos tipos detectó el modelo. El 255 marca píxeles excluidos.

## 05 · 01:50–02:29 · Sergio · El reparto original repetía lugares en la prueba

*Compara la misma franja diagonal de los dos mapas. Marca con el dedo la cifra 20 de 24.*

La experiencia E son estas parejas de imagen y máscara. Antes de entrenar, comparamos las huellas geográficas de los recortes. En el mapa de la izquierda, el morado muestra terrenos repetidos entre particiones. Veinte de los veinticuatro recortes originales de prueba compartían huella con entrenamiento y doce repetían la máscara en otra fecha. Si evaluábamos así, el modelo podía aprovechar un contorno ya visto. En el mapa de la derecha, reagrupamos los lugares por bloques.

## 06 · 02:29–03:00 · Sergio · De 491 originales a teselas de 256 × 256 píxeles

*Apunta al amarillo y después marca dos cuadrantes con el cursor.*

Tras retirar los aumentos heredados quedaron cuatrocientos noventa y un originales. El amarillo marca una estimación de nube basada en el azul y el NDSI. Con esa regla excluimos veinte recortes. Dividimos cada recorte de quinientos doce en hasta cuatro ventanas de doscientos cincuenta y seis. Cada píxel sigue representando diez por diez metros. Normalizamos usando estadísticas de entrenamiento.

## 07 · 03:00–03:38 · Sergio · Dos protocolos para medir la generalización

*Lee solo las dos últimas filas y la fila de entrenamiento. Pronuncia kilómetros una sola vez.*

El protocolo A separa bloques de veinte kilómetros con una franja de resguardo. El terreno de prueba es nuevo para el modelo, aunque las siete fechas aparecen en entrenamiento. En B entrenamos en una región con julio, validamos en otro sector con noviembre y probamos en otra región con cinco fechas reservadas. La distancia mínima entre entrenamiento y prueba pasa de cinco a seiscientos dos kilómetros. También cambia la cantidad de entrenamiento, de doscientos ochenta y cuatro recortes a noventa y cinco.

## 08 · 03:38–03:58 · Sergio · Dos teselas de prueba a la misma escala

*Marca la laguna de A y el borde inferior de la franja blanca de B. Son los puntos que recupera Arbués.*

Miren la laguna verde de A y la franja de hielo en B. Son dos escenas reales de prueba, ambas de dos kilómetros y medio por lado. Guarden esos dos bordes en mente. Después volveremos a ellos para ver dónde falla la misma arquitectura.

## 09 · 03:58–04:46 · Sergio · Del píxel aislado a la tesela completa

*Señala un píxel en la imagen. A continuación recorre los canales de la U-Net.*

Para medir cuánto aporta mirar alrededor, comparamos modelos por píxel con una red que recibe la tesela. El bosque combina cien árboles. El MLP transforma los dieciocho valores de cada píxel con dos capas ocultas. Sus convoluciones de uno por uno mezclan canales del mismo lugar. La U-Net E3 reduce la resolución tres veces y extrae características de zonas más amplias. El decodificador recupera el tamaño de la imagen. Las conexiones con atención le entregan detalles de los bordes desde el codificador. La salida tiene una puntuación de glaciar para cada posición.

## 10 · 04:46–05:29 · Sergio · Qué cambia en cada variante de U-Net

*Muestra la ventana dibujada y recorre las filas E6 a E8. Aclara que se congela el codificador.*

A partir de E3 cambiamos una parte del diseño por vez. E4 conserva la red y usa solo color visible. E5 usa los dieciocho canales y agrega ventanas aleatorias, variación de intensidad y ruido. Conservamos la orientación de la ladera. E6, E7 y E8 usan un codificador ResNet-18 preentrenado con Sentinel-2. En los tres se ajusta la entrada y el decodificador. E7 libera también los dos últimos bloques del codificador y E8 ajusta todos.

## 11 · 05:29–06:00 · Sergio · Qué canales recibe cada modelo

*Subraya visualmente la fila de E4. Mira a Arbués al terminar.*

La tabla permite comprobar qué recibe cada experimento. Únicamente E4 usa rojo, verde y azul. Los otros diez usan el vector completo. En las ResNet reutilizamos filtros de doce bandas y aprendemos los filtros de los seis canales auxiliares desde cero. Arbués explicará cómo esas entradas se convierten en una máscara y cómo medimos su calidad.

## 12 · 06:00–06:38 · Arbués · Cuatro formas de penalizar los errores

*Señala BCE, luego Dice y focal. Menciona la suma de E11 en una sola frase.*

Para entrenar necesitamos decirle a la red cuánto se equivocó. En las ecuaciones, te es la etiqueta y pe la probabilidad de glaciar. La BCE penaliza una probabilidad baja para la clase correcta. Dice penaliza el solapamiento insuficiente entre las probabilidades y la máscara. La focal reduce el peso de los aciertos fáciles para que los ejemplos difíciles pesen más. E11 suma BCE y Dice. Las tres variantes conservan la arquitectura de E3.

## 13 · 06:38–07:13 · Arbués · De 18 canales a una decisión por píxel

*Deja abierta la celda de solo_validos. Señala y mayor que cero y menciona self.cabeza. Si abres el cuaderno, vuelve enseguida.*

En el cuaderno 08, observen dos líneas. En la cabeza de la U-Net, el uno indica que sale una puntuación por píxel. En solo válidos, excluimos el 255 y convertimos las etiquetas mayores que cero en glaciar. Aplicamos la sigmoide a la puntuación y comparamos con un umbral. El mapa final responde si hay glaciar en cada píxel. La máscara original sigue disponible para medir por tipo de hielo.

## 14 · 07:13–07:35 · Arbués · La validación fija la época y el umbral

*Recorre entrenamiento, validación y prueba de izquierda a derecha.*

Partimos de once configuraciones y repetimos cada una tres veces por protocolo. En validación elegimos la época de la red y el umbral de decisión. Después congelamos ambos. Las tres semillas de un protocolo comparten el reparto. Así, los resultados de prueba quedan fuera de la selección.

## 15 · 07:35–08:04 · Arbués · Cómo medimos solapamiento y superficie

*Marca verde, rojo y azul. Señala la resta en la fórmula de área.*

Pasamos a las pruebas de desempeño. La IoU divide el hielo bien detectado entre toda la zona marcada como glaciar en alguna de las dos máscaras. Dice da doble peso al acierto. En superficie, un exceso rojo puede compensar una omisión azul. Así es posible acertar el área total y equivocarse en la ubicación del borde. Por eso evaluamos ambas cosas.

## 16 · 08:04–08:37 · Arbués · La mayor IoU media cambia de modelo según la prueba

*Recorre E2 y E10 en A y en B. Haz una pausa corta al pasar a B.*

En A, el bosque y el MLP superaron el ochenta y cuatro por ciento de IoU. La U-Net focal llegó a ochenta y ocho coma ochenta y uno. Veamos ahora B. El MLP obtuvo setenta y tres coma setenta y tres y la U-Net focal, setenta y tres coma cincuenta y cuatro. Esa pequeña diferencia cambia la lectura. Revisemos qué ocurrió en cada semilla.

## 17 · 08:37–09:07 · Arbués · La ventaja de la U-Net focal depende del protocolo

*Marca el cero del gráfico. Puedes mostrar el 00 durante el bloque de demostración si ya abriste su sección 3.*

Cada punto resta la IoU del MLP de la IoU focal para una semilla. En A, las tres corridas favorecen a la U-Net por alrededor de cuatro puntos. En B, dos le dan una ventaja muy pequeña y una queda uno coma cincuenta y nueve puntos por debajo. Con tres semillas describimos esa variación. La diferencia media en B es de solo diecinueve centésimas de punto.

## 18 · 09:07–09:40 · Arbués · Dónde se equivoca la U-Net de referencia (E3)

*Vuelve visualmente a los dos bordes que indicó Sergio. Señala la referencia antes que Grad-CAM. Un clic amplía un panel y otro lo devuelve a su sitio.*

Volvamos a la laguna de A y a la franja de B. En ambas filas vemos E3. En A, parte del hielo cubierto en naranja coincide con una omisión azul. En B, el centro queda en verde, con excesos en rojo arriba y pequeñas omisiones en azul abajo. Grad-CAM resalta zonas asociadas con la salida de la red. Para saber dónde acertó, miramos la referencia y el mapa de errores.

## 19 · 09:40–10:03 · Arbués · Cuatro casos de prueba del protocolo A

*Muestra la columna de la derecha y luego una del 28 de julio. Si amplías, amplía solo una. Un clic amplía un panel y otro lo devuelve a su sitio.*

Estas cuatro teselas de A muestran distintos bordes y coberturas. En la fila del centro, el naranja es parte de la referencia. Si debajo aparece verde, la red detectó glaciar en ese píxel. Si aparece azul, lo omitió. Así comprobamos los errores sobre hielo cubierto.

## 20 · 10:03–10:26 · Arbués · El bosque y la U-Net aciertan en zonas distintas

*En la última columna, señala arriba el naranja y abajo el turquesa. Un clic amplía un panel y otro lo devuelve a su sitio.*

Aquí comparamos el bosque y E3 sobre dos casos de A. En la última columna, el naranja indica dónde solo acertó el bosque y el turquesa dónde solo acertó la U-Net. Los dos casos extremos muestran que el resultado local cambia según la escena.

## 21 · 10:26–10:50 · Arbués · Los 18 canales mejoran la IoU en ambas pruebas

*Señala las dos barras de B y luego la diferencia rotulada.*

Al comparar la misma U-Net con RGB o con dieciocho canales, gana la entrada completa en los dos protocolos. En B, la diferencia supera catorce puntos de IoU. Cambiaron juntas las bandas adicionales, los índices y el relieve. Esta prueba mide cuánto aporta el conjunto de entradas.

## 22 · 10:50–11:10 · Arbués · El MLP estima mejor el área en 4 de 5 fechas de B

*Lee la fila del 29 de julio. Cambia el gesto de más alto para IoU a más bajo para error.*

En B, el MLP se acercó más al área de referencia en cuatro de las cinco fechas. El veintinueve de julio lo ilustra bien. La focal obtuvo algo más de IoU, pero el MLP estimó mejor la superficie total.

## 23 · 11:10–11:30 · Arbués · El hielo bajo roca sigue siendo difícil de detectar

*Señala la lengua naranja y luego el 23,86 %. La imagen ilustra la clase, la cifra corresponde a B.*

El hielo bajo roca sigue siendo nuestro punto débil. En B, la mejor variante para detectarlo fue E8 y recuperó cerca del veinticuatro por ciento de los píxeles cubiertos. El mapa glaciar puede verse razonable y aun así perder gran parte de esas lenguas.

## 24 · 11:30–12:00 · Arbués · ¿Se mantiene la ventaja al cambiar de región?

*Haz una pausa después de dar el resultado de B. Cierra mirando al público.*

En A, la U-Net focal mejoró la IoU frente al MLP. En B, las medias quedaron muy cerca. Cambiaron la región, las fechas y el tamaño del entrenamiento. En ambas pruebas, los dieciocho canales mejoraron el resultado frente al RGB. El siguiente experimento igualaría el volumen de entrenamiento y cambiaría una condición por vez. Gracias.

## Evidencia para las preguntas

- **A y B.** Las dos escenas de las láminas 8 y 18 miden 256 × 256 píxeles. Corresponden a lugares diferentes. Los 5,12 km y 602,31 km son distancias mínimas entre entrenamiento y prueba dentro de cada protocolo. No son la distancia entre las dos imágenes.
- **Selección de ejemplos.** A procede de la primera fila de la galería de casos difíciles del [05 por fecha](../../notebooks/05_analisis_por_fecha.ipynb), 18LTQ del 28 de julio, ventana (1, 0). B procede del [08](../../notebooks/08_transferencia_ampliada.ipynb), semilla 1, índice 0 del catálogo, ventana (0, 0), 18LYL del 14 de enero, recorte 11_16. El 08 eligió la ejecución con IoU mediana de validación de E3 y la primera tesela con al menos el 1 % de glaciar y alguna predicción positiva. Las imágenes son ilustrativas. Las métricas usan el conjunto de prueba completo.
- **Riesgo de fuga.** Del [02](../../notebooks/02_auditoria_dataset.ipynb) y [03](../../notebooks/03_preprocesamiento_particion.ipynb) salen los mapas y los 491 originales en 205 ubicaciones. El solapamiento de huellas está comprobado. No medimos cuánto habría inflado la IoU. En B se comprobaron fechas, huellas, productos y firmas de imágenes y máscaras entre particiones.
- **Reproducción.** El [04](../../notebooks/04_modelado.ipynb) entrena A. En el 08 se repite la comparación en B. Hay 1 064, 196 y 216 teselas de entrenamiento, validación y prueba en A frente a 368, 124 y 839 en B. [Instrucciones de reproducción](../../REPRODUCIBILIDAD.md).
- **Alcance.** El NDSI es una entrada disponible. Su capacidad de separar nieve y otras superficies no revela el origen de las etiquetas. Comparar E10 con E2 cambia arquitectura y pérdida. No permite atribuir toda la diferencia al contexto espacial.
- **Fuentes.** [Conjunto de Condori-Quispe y colaboradores](https://doi.org/10.1007/978-3-031-91428-7_24), [repositorio de los autores](https://gitlab.com/williamccondori/glacier-dataset), [bandas de Sentinel-2](https://sentiwiki.copernicus.eu/web/s2-mission) y [crédito de la vista L1C de portada](../../assets/FUENTES.md). Los recortes de trabajo son L2A. Las figuras proceden de los cuadernos del proyecto y de sus paneles en el informe.

## Qué cuaderno presentar

La guía exige un cuaderno reproducible, una demostración y que **cada integrante pueda explicar cualquier línea del cuaderno**. Para explicar el código, utiliza el [08 · Transferencia ampliada](../../notebooks/08_transferencia_ampliada.ipynb). Reconstruye el catálogo y el reparto B desde los GeoTIFF, entrena los once modelos con tres semillas y deja las métricas y la visualización. Abre la copia ejecutada antes de empezar. Los números de celda que siguen cuentan también las de texto desde 1. Busca los identificadores si la interfaz numera de otro modo.

| Qué enseñar | Busca en el 08 | Qué decir |
|---|---|---|
| Canales y separación | Celdas 3, 7 y 11 · `CANALES`, `separar`, `Teselas` | «El orden es el del archivo. Cada tesela tiene hasta 18 canales de entrada. La media y la desviación salen de entrenamiento». |
| Modelos por píxel | Celdas 13, 20 y 21 · `MLPPorPixel`, `ajustar_bosque`, `ajustar_mlp` | «El bosque y el MLP reciben 18 valores del píxel. Las capas 1 × 1 del MLP mezclan canales sin incorporar a los vecinos». |
| U-Net propia, RGB y transferencia | Celdas 13, 15 y 16 · `UNetAtencion`, `adaptar_primera_capa`, `crear_red`, `SoloRGB` | «E3 usa tres niveles de bajada y subida. Cada salto se pondera con una puerta de atención. E4 selecciona índices Python 3, 2 y 1. E6 a E8 usan otro codificador, ResNet-18, y aprenden cuánto aprovechar los seis canales nuevos». |
| Objetivo y pérdida | Celdas 23 y 24 · `solo_validos`, `perdida_focal`, `ajustar_unet` | «El valor 255 se ignora. Las etiquetas 1 y 2 pasan a 1 dentro de la pérdida. La cabeza devuelve un logit por píxel. BCE, Dice o focal penalizan el error de distinta forma». |
| Umbral, métricas y error por cobertura | Celdas 20, 28 y 29 · `probabilidad`, `elegir`, `conteos`, `prueba_unica` | «Se fija el umbral con validación. `conteos` calcula VP, FP y FN. `pred & (y == 1)` cuenta el hielo cubierto detectado y `pred & (y == 2)` hace lo mismo en hielo limpio». |
| Interpretación visual | Celda 34 · `visualizacion_e3` | «La máscara de referencia de esta figura está binarizada. Grad-CAM resalta regiones asociadas a la salida de E3. Los mapas rojo, verde y azul representan tipos de error». |

**Recorrido en pantalla.** Durante la lámina de código, empieza en `class UNetAtencion` y señala `self.cabeza`. Baja a `solo_validos` y muestra `y[valido] > 0`. En las preguntas, abre `conteos` para explicar la evaluación por tipo de hielo. Para respaldar el protocolo A lleva abierto el [04 · Modelado](../../notebooks/04_modelado.ipynb). Para una demostración rápida independiente de la GPU usa el [00 · Demostración](../../notebooks/00_demostracion.ipynb).

### Si preguntan si segmentamos tres clases

> La referencia distingue fondo, hielo cubierto y hielo limpio. Entrenamos para delimitar el glaciar completo, así que unimos ambos tipos de hielo. El modelo produce una probabilidad de glaciar por píxel. La evaluación recupera las etiquetas originales para decir qué proporción del hielo limpio y del cubierto detectó.

Para convertirlo en un experimento de tres clases habría que conservar 0, 1 y 2 como objetivos durante el entrenamiento, cambiar la cabeza a tres canales, usar entropía cruzada multiclase con `ignore_index=255` y evaluar IoU y exhaustividad por clase. Eso requeriría un nuevo entrenamiento y otra tabla de resultados.

### Galería adicional para el protocolo B

La copia ejecutada del 08 contiene una escena de B y cuatro paneles de esa escena. La [celda opcional de galería](galeria_b.py) usa los pesos guardados y los mismos datos en el runtime del 08, después de que se haya ejecutado. Copia su contenido a una celda al final para visualizar hasta cuatro fechas, con RGB, referencia original, predicción binaria y errores. Solo ejecuta inferencia y selecciona las escenas dando prioridad a la presencia de detritos. Si el runtime se reinició, necesita la caché de recortes, el catálogo y el modelo guardado que utiliza el 08. La presentación usa los paneles verificados que ya estaban archivados.


## Respuestas breves para el jurado

**¿Por qué un MLP pudo rendir parecido a una CNN?** Cada píxel ya reúne bandas, índices y relieve. Con esas entradas, el MLP puede distinguir muchos píxeles sin consultar a los vecinos. La mejora de la U-Net focal sobre el MLP fue de 4,17 puntos de IoU en A y la diferencia media en B fue de −0,19 puntos. La comparación describe el resultado para esos repartos y esas tres semillas.

**¿Qué sospecha de fuga sí verificaron?** En el reparto original, 20 de los 24 recortes de prueba compartían huella con entrenamiento y 12 repetían la máscara en otra fecha. B usa otra región y otras fechas. Las verificaciones del 08 encuentran cero contactos espaciales y cero coincidencias de imagen y máscara entre particiones. Para estimar cuánto habría inflado la puntuación el reparto original haría falta entrenar y comparar bajo condiciones controladas.

**¿Separaron el efecto de región y fecha?** En B cambiaron a la vez el destino, las fechas y la cantidad de entrenamiento. Un siguiente diseño mantendría constante la cantidad de recortes y probaría por separado fecha nueva en la misma región y región nueva con fechas comparables.

**¿Cómo se mide el hielo bajo detritos si la salida es binaria?** El 08 toma todos los píxeles cuya etiqueta original es 1 y cuenta cuántos se predicen como glaciar. Esa fracción es la exhaustividad de hielo con detritos. Para hielo limpio se repite el cálculo con la etiqueta 2.

**¿Qué hace el umbral y de dónde sale?** Convierte una probabilidad en una decisión. El 08 busca entre 0,05 y 0,95 usando IoU de validación para cada corrida. Ese umbral queda fijado antes de evaluar la prueba.

**¿Por qué usan Dice como pérdida y también como métrica?** Durante el entrenamiento, Dice usa probabilidades y suavizado para que pueda calcularse el gradiente. En la evaluación usamos la máscara binaria y contamos aciertos, falsas alarmas y omisiones.

**¿El área por fecha prueba retroceso glaciar?** El área mide qué tan bien reproducimos la referencia dentro de lo que se observó en esa fecha. Un estudio de retroceso requeriría seguir los mismos glaciares con cobertura comparable a lo largo del tiempo.

## Ensayo de 12 minutos

- **06:00.** Sergio entrega la palabra después de la tabla de entradas.
- **07:13.** Arbués termina el recorrido por el código y vuelve a la presentación. Si la ventana tarda, continúa con el fragmento ya visible en la lámina 13.
- **09:07.** Empieza la inspección visual. En las tablas, explica solo las filas que indica el guion.
- **11:30.** Entra a conclusiones. Después de decir que en B las medias quedaron cerca, deja una pausa y remata con lo que sí se sostuvo, el aporte de los 18 canales.

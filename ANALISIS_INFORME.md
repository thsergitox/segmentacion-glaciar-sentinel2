# Segmentación glaciar con información multiespectral y contexto espacial

## Síntesis del 08

En el [08](notebooks/08_transferencia_ampliada.ipynb) se evaluaron los once modelos en otra región, con 33 ajustes y cinco fechas de prueba. El MLP obtuvo 73,73 % de IoU media y la U-Net focal 73,54 %. E10 aventajó a E2 en dos de tres semillas y perdió 1,59 puntos en la otra. La dispersión de E2 fue 0,07 puntos y la de E10, 1,28. E8 presentó la mejor exhaustividad con detritos (23,86 %). La cantidad de datos, las fechas y el destino cambiaron en conjunto. La comparación es descriptiva. Las secciones previas se refieren al protocolo por bloques (04).

## Análisis del protocolo A


## Resultados y discusión

En la prueba espacial, la U-Net propia alcanzó una intersección sobre unión (IoU) media de **87,65 %**, frente al **84,56 %** del Random Forest (RF). La mejora fue mayor en los bordes y en el hielo cubierto de detritos. Además, la U-Net redujo el error absoluto medio de superficie en las siete fechas evaluadas.

### Diseño de la evaluación

La auditoría detectó que 131 de los 171 recortes de validación y 20 de los 24 de prueba de la distribución original tenían la misma huella geográfica que algún recorte de entrenamiento. Por ello, partimos de los 491 originales, descartamos los aumentos heredados y agrupamos las observaciones por bloques de 20 km. Al elegir el reparto consideramos la proporción de teselas, la presencia de glaciar, la cobertura regional y las pérdidas por separación espacial. Excluimos 20 recortes por nubosidad estimada y 84 por la franja de separación. Conservamos 1 064 teselas de entrenamiento, 196 de validación y 216 de prueba, de 256 × 256 píxeles. La menor distancia observada entre un recorte de prueba y uno de entrenamiento fue de 5,12 km.

Ajustamos el umbral de cada corrida en validación y mantuvimos fijas las particiones para las semillas 0, 1 y 2. Seleccionamos la U-Net residual con atención (E3) por su mayor IoU media de validación entre las CNN con entropía cruzada binaria (BCE). Sobre esa arquitectura estudiamos tres pérdidas adicionales.

**Tabla 1. Resultados de los 33 entrenamientos.** Las cifras son porcentajes. La IoU de prueba incluye la desviación estándar entre semillas. El error de área es el error relativo absoluto sobre los píxeles válidos agregados de cada corrida, promediado después entre semillas.

| Configuración | IoU validación | IoU prueba | Dice prueba | Error de área |
|---|---:|---:|---:|---:|
| E1 · RF por píxel | 79,82 | 84,56 ± 0,09 | 91,63 | 6,24 |
| E2 · MLP por píxel | 80,06 | 84,64 ± 0,12 | 91,68 | 6,42 |
| **E3 · U-Net propia, 18 bandas** | **84,46** | **87,65 ± 1,18** | **93,42** | **2,67** |
| E4 · U-Net propia, RGB | 81,67 | 83,03 ± 0,28 | 90,73 | 10,39 |
| E5 · U-Net propia con aumento | 83,93 | 88,20 ± 0,19 | 93,73 | 3,38 |
| E6 · U-Net ResNet-18, congelación parcial del codificador salvo entrada | 83,64 | 87,52 ± 1,01 | 93,34 | 2,03 |
| E7 · U-Net ResNet-18, ajuste de entrada y dos últimos bloques | 83,22 | 87,34 ± 0,54 | 93,24 | 3,87 |
| E8 · U-Net ResNet-18, ajuste completo | 83,62 | 88,15 ± 0,41 | 93,70 | 3,36 |
| E9 · U-Net propia, Dice | 84,17 | 88,44 ± 0,22 | 93,86 | 3,32 |
| E10 · U-Net propia, focal | 84,36 | 88,81 ± 0,22 | 94,07 | 1,51 |
| E11 · U-Net propia, BCE + Dice | 84,38 | 88,43 ± 0,97 | 93,86 | 3,46 |

La ventaja media de E3 sobre E1 fue de **3,10 puntos porcentuales (pp)** al calcular la diferencia con los valores sin redondear. Fue positiva en las tres semillas (+1,65, +3,67 y +3,98 pp). La exhaustividad aumentó del 88,77 % al 92,56 % y la precisión pasó del 94,68 % al 94,31 %. En promedio, E3 recuperó unos 38 píxeles adicionales por cada 1 000 píxeles glaciares de referencia.

Para estimar la sensibilidad al conjunto de terrenos, agrupamos los conteos de las tres semillas y remuestreamos 2 000 veces las 26 huellas de prueba, manteniendo juntas sus fechas y usando la misma muestra para ambos modelos. La diferencia de IoU agrupada fue de **3,08 pp** con un intervalo percentil del 95 % de **2,10 a 4,03 pp**. La pequeña diferencia respecto a 3,10 pp se debe al orden de agregación. Los terrenos pertenecen a solo cuatro bloques y pueden estar correlacionados. Interpretamos el intervalo como exploratorio.

### Por qué el RF resulta competitivo

Una regla de un solo índice, NDSI > 0,58, elegida en validación, alcanzó 80,52 % de IoU de prueba. El umbral fijo de 0,40, incluido como referencia, llegó al 82,01 %. Conservamos el primero para las comparaciones porque se eligió en validación. Los resultados indican que un único índice permite reproducir buena parte de la máscara. El procedimiento original de delineación sigue sin confirmarse.

El RF combina las bandas espectrales con índices y variables del terreno. Al permutar una variable a la vez sobre una muestra de validación, la mayor caída de IoU se observó con la elevación (DEM), seguida por el NDSI. La sensibilidad a la elevación sugiere que el RF aprovecha la distribución altitudinal del glaciar. Su utilidad en otras cordilleras podría variar. La importancia por permutación depende también de las correlaciones entre entradas. [Figura de importancia del RF](assets/resultados/permutacion_rf.png)

El MLP por píxel superó al RF en solo 0,09 pp. Añadir al bosque medias locales de 5 × 5 píxeles de cuatro bandas o índices elevó su IoU al 84,76 % (+0,20 pp). La U-Net con RGB quedó en el 83,03 %, por debajo del RF multiespectral. Al comparar las dos U-Net propias con el mismo protocolo, la versión de 18 bandas aventajó a la RGB en 4,61 pp de IoU agrupada. Las tres corridas RGB alcanzaron el límite de 60 épocas, lo que restringe la comparación a ese presupuesto de entrenamiento.

### Dónde cambia la segmentación

![Aciertos de RF y U-Net por tipo de hielo y zona](assets/resultados/ventaja_por_grupo.png)

**Figura 1.** Comparación sobre los mismos píxeles de prueba. En los dos grupos de hielo, todos los píxeles son positivos de referencia y se mide exhaustividad. En el borde y fuera de él se mide la proporción de aciertos entre ambas clases. Los grupos de hielo pueden incluir píxeles de borde.

En promedio por semilla, E3 acertó 131 884 píxeles que el RF clasificó mal y el RF acertó 74 497 que E3 clasificó mal. El saldo fue de 57 387 aciertos a favor de E3. De ellos, aproximadamente 31 796 correspondieron a la franja de dos píxeles a cada lado del contorno. Esta zona reunió el **55,4 % del saldo de aciertos** pese a representar solo el **2,71 %** de los 14 155 776 píxeles válidos. Fuera del borde, la diferencia de acierto fue de 0,19 pp.

El hielo cubierto de detritos representó 114 132 de los 1 816 512 píxeles glaciares de prueba (6,28 %). E3 detectó el 41,95 % y el RF el 21,29 %. En el hielo descubierto, las cifras fueron 95,96 % y 93,29 %. El predominio de hielo descubierto ayuda a explicar por qué la IoU global es alta incluso cuando E3 omite el 58,05 % de los píxeles cubiertos de detritos.

Las nueve configuraciones convolucionales mejoraron el acierto de borde y la exhaustividad en detritos frente al RF. Ocho superaron su IoU global. La excepción fue RGB. Para evaluar la sensibilidad al contexto, permutamos las posiciones válidas de cada tesela conservando el vector de bandas de cada píxel y restituimos el orden de las predicciones. El MLP mantuvo su IoU. La de E3 pasó del 87,65 % al 28,93 %, y las caídas de las CNN oscilaron entre 49,83 y 75,92 pp. La prueba indica que las redes convolucionales utilizan la organización espacial. Al producir imágenes artificialmente desordenadas, esta intervención impide atribuirle una fracción exacta de la ventaja sobre el RF.

### Interpretación visual

En la primera fila de la galería (18LTQ, 28/07/2016), la regla NDSI clasifica parte de una laguna situada a la izquierda como glaciar. E3 evita esa falsa alarma, aunque omite buena parte del hielo cubierto de detritos a la derecha. La IoU de la tesela pasa de 0,45 con NDSI a 0,56 con E3. En la última fila, E3 recupera gran parte de la lengua cubierta que la regla omite, pero extiende la predicción hacia el margen izquierdo de la lengua. Estos dos ejemplos muestran por qué conviene examinar tanto omisiones como falsas alarmas.

En la última fila de Grad-CAM, la activación de E3 se concentra sobre parte de la lengua y la franja superior de hielo. E8 muestra una respuesta más extendida. La normalización independiente de cada mapa permite comparar localizaciones dentro de una imagen. Al sustituir por su media de entrenamiento las bandas de borde rojo y B8A, la IoU de E3 disminuyó 38,13 pp. Para E8, la mayor caída se produjo al ocultar los índices (18,55 pp). Estas pruebas describen sensibilidad a grupos de entradas en la semilla mediana por validación de cada modelo, E3 con semilla 2 y E8 con semilla 0.

[Galería de errores](assets/resultados/errores_05.png) · [Mapas Grad-CAM en el mismo orden](assets/resultados/grad_cam_05.png). En las etiquetas, cian representa hielo descubierto y naranja, hielo cubierto. En los mapas de error, verde indica aciertos de glaciar, azul omisiones y rojo falsas alarmas.

### Superficie por fecha

**Tabla 2.** Resultados de prueba por fecha. Las columnas dobles siguen el orden RF / U-Net propia. Cada píxel válido equivale a 0,0001 km². El error absoluto se calcula por fecha y semilla, antes de promediar las tres semillas.

| Fecha de 2016 | Recortes | Referencia (km²) | IoU (%) | Dice (%) | Error absoluto (km²) | Error relativo (%) |
|---|---:|---:|---:|---:|---:|---:|
| 14 ene | 1 | 1,2120 | 81,98 / 83,66 | 90,10 / 91,10 | 0,1413 / 0,1134 | 11,66 / 9,36 |
| 12 jun | 1 | 1,2119 | 87,04 / 86,62 | 93,07 / 92,83 | 0,0584 / 0,0535 | 4,82 / 4,41 |
| 2 jul | 2 | 1,5676 | 68,05 / 70,96 | 80,98 / 82,99 | 0,2409 / 0,1240 | 15,37 / 7,91 |
| 28 jul | 24 | 87,5216 | 85,50 / 89,09 | 92,19 / 94,23 | 6,0960 / 2,2479 | 6,97 / 2,57 |
| 29 jul | 2 | 1,5678 | 67,50 / 70,82 | 80,60 / 82,91 | 0,2216 / 0,0361 | 14,13 / 2,30 |
| 31 ago | 1 | 1,2120 | 74,63 / 81,52 | 85,47 / 89,82 | 0,2129 / 0,0509 | 17,56 / 4,20 |
| 15 nov | 23 | 87,3583 | 84,52 / 87,10 | 91,61 / 93,10 | 6,0052 / 3,7900 | 6,87 / 4,34 |

E3 redujo el error absoluto medio en las siete fechas y obtuvo mayor IoU en seis. El 12 de junio, el RF produjo mayor IoU y E3 estimó mejor el área total. Los falsos positivos y negativos pueden compensarse al calcular superficie aunque estén en lugares distintos. Por eso se evalúan tanto el área como el solapamiento.

El 28 de julio y el 15 de noviembre concentran 47 de los 54 recortes. Las superficies corresponden a los píxeles evaluados en cada fecha, con distinta cobertura geográfica y posibles observaciones solapadas. Compararlas como una serie temporal de pérdida de hielo requeriría delimitar la misma superficie y controlar las condiciones de adquisición.

### Aumento, transferencia y elección del modelo

El aumento elevó la IoU media de prueba de E3 a E5 del 87,65 % al 88,20 % y redujo la dispersión entre semillas. La IoU de validación pasó del 84,46 % al 83,93 %. El ajuste completo de ResNet-18 (E8) obtuvo 88,15 % en prueba, cerca de E5, que también usa aumento. La comparación exploratoria E8 frente a E3 dio un intervalo de −0,41 a +1,62 pp y cambia a la vez el codificador y el aumento. Estos resultados dejan abierta la ventaja específica del preentrenamiento.

La pérdida focal (E10) produjo la mayor IoU de prueba (88,81 %) y el menor error relativo de superficie agregado (1,51 %). Su IoU en validación fue del 84,36 %, frente al 84,46 % de E3. Conservamos E3 como modelo principal y comunicamos el resultado de E10 como comparación exploratoria.

### Conclusión

Para las zonas evaluadas, la información espectral y topográfica permitió a un clasificador por píxel delimitar gran parte del glaciar. La U-Net multiespectral recuperó más hielo en los contornos y en superficies cubiertas de detritos, y estimó mejor el área por fecha. La principal limitación práctica sigue siendo la omisión de hielo cubierto. La evaluación respalda la delimitación sobre estas observaciones de 2016. La generalización a nuevas cordilleras y la medición del retroceso temporal requieren evidencia adicional.

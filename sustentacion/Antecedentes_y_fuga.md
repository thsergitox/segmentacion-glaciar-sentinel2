# ¿Por qué el bosque se acerca a la red?

## Respuesta para la sustentación

> En la partición de origen, veinte de los veinticuatro recortes de prueba repetían terreno de entrenamiento. Al rehacer la separación por bloques, la distancia mínima entre entrenamiento y prueba fue de 5,12 kilómetros. En ese nuevo reparto, el bosque detectó el 93 % del hielo descubierto, pero apenas el 21 % del cubierto por rocas. La U-Net que elegimos en validación detectó el 96 % y el 42 %, respectivamente. Baraka y colaboradores observaron un patrón parecido en el Himalaya. Con otra métrica, encontraron una ventaja pequeña en hielo limpio y mucho mayor bajo detritos. Nuestra conclusión se limita a los terrenos evaluados en 2016.

## Qué mide cada comparación

| Estudio y medida | RF en hielo descubierto | U-Net en hielo descubierto | RF con detritos | U-Net con detritos |
| --- | ---: | ---: | ---: | ---: |
| Baraka et al. (2020), IoU por clase | 58,07 % | 58,29 % | 20,24 % | 37,07 % |
| Andes peruanos, exhaustividad por tipo de hielo, E1 y E3 | 93,29 % | 95,96 % | 21,29 % | 41,95 % |

Compara los métodos dentro de cada fila. En el [trabajo de Baraka et al. presentado en el taller Climate Change AI de NeurIPS 2020](https://www.climatechange.ai/papers/neurips2020/57), la [tabla 1, página 7](https://s3.us-east-1.amazonaws.com/climate-change-ai/papers/neurips2020/57/paper.pdf#page=7) informa IoU por clase con Landsat. La IoU penaliza omisiones y falsas alarmas. En el [06 original, sección 6](../notebooks/06_rf_vs_cnn.ipynb), el acierto dentro de cada subconjunto de hielo de referencia mide la fracción detectada. La predicción es binaria y los tipos de hielo se separan al evaluar. La similitud es cualitativa.

El hielo cubierto representa 114 132 de 1 816 512 píxeles de hielo, el 6,28 %. Su escasa frecuencia ayuda a entender por qué una gran mejora de detección local puede coexistir con una diferencia moderada en IoU global. El [06 ampliado, sección 6](../notebooks/06_rf_vs_cnn_ampliado.ipynb) registra una ventaja de 32,26 puntos para E10 en hielo cubierto. Sumada al 21,29 % del bosque da aproximadamente 53,55 %. E3 encabezó la validación. El máximo de E10 en prueba es descriptivo.

## Auditoría de la separación

1. **Reparto heredado.** El [código de distribución de los autores](https://gitlab.com/williamccondori/glacier-dataset/-/blob/main/notebooks/distribute.ipynb) sortea archivos de máscara sin agrupar por terreno. El [02, sección 9](../notebooks/02_auditoria_dataset.ipynb) registra 20 de 24 recortes de prueba con huella idéntica a una de entrenamiento, 21 con algún solapamiento y 24 con contacto o solapamiento. Estas cantidades se incluyen unas en otras.
2. **Comprobación del inventario.** Se filtraron los 491 originales por tipo de archivo mediante el sufijo de dos índices numéricos del [inventario](../assets/inventario_dataset.json), excluyendo aumentos. La clave de tesela Sentinel y ambos índices reproduce las 20 coincidencias. En 12 de 24 máscaras de prueba coincide además el MD5 registrado con el de una máscara de entrenamiento de la misma posición en otra fecha. Ninguna de las 24 imágenes de entrada repite MD5 de entrenamiento. Esto se refiere al reparto heredado y a los hashes registrados.
3. **Reparto utilizado para entrenar.** El [03, secciones 6 a 8](../notebooks/03_preprocesamiento_particion.ipynb) compara 5 000 distribuciones de bloques de 20 km usando tamaños, fracción glaciar, regiones y exclusiones. Es un reparto equilibrado con información de las etiquetas. El criterio no usa predicciones. La normalización emplea solo entrenamiento. El [04, secciones 7 a 9](../notebooks/04_modelado.ipynb) usa validación para escoger época, umbral y arquitectura de referencia.
4. **Comprobación final.** La salida del [05 por fecha, sección 6.2](../notebooks/05_analisis_por_fecha.ipynb) registra cero contactos o solapamientos con entrenamiento en los 49 recortes de validación y los 54 de prueba. La distancia mínima de ambos conjuntos a entrenamiento es 5 120 m. Se revisaron código y salidas guardadas. Al no disponer del CSV de coordenadas en la copia local ni en el Drive conectado, queda pendiente un segundo cálculo geométrico independiente.
5. **Qué queda abierto.** Hay cuatro bloques de prueba y las siete fechas de prueba también aparecen en entrenamiento. En el 05, sección 8, la IoU regional del bosque fue 74,4 % en la región de 7 recortes y 85,0 % en la de 47. E3 alcanzó 77,6 % y 88,1 %. El valor global depende de la mezcla de terrenos. La siguiente prueba informativa sería reservar una cordillera completa y después invertir el sentido, con validación interna y umbrales fijados antes de abrir cada prueba.

## Si preguntan por el NDSI

El [código de índices](https://gitlab.com/williamccondori/glacier-dataset/-/blob/main/notebooks/5_generate_indices.ipynb) calcula NDSI con B03 y B11. La [generación de la referencia](https://gitlab.com/williamccondori/glacier-dataset/-/blob/main/notebooks/1_generation_of_the_ground_truth_mosaic.ipynb) rasteriza polígonos por el campo Tipo. Queda sin confirmar cómo se delinearon los polígonos originales. Si se usó una regla espectral parecida, la evaluación podría favorecer la reproducción de esa convención. En el 05, secciones 6.3 y 9, NDSI con umbral 0,58 elegido en validación alcanza 80,52 % de IoU global y detecta solo el 5,8 % del hielo cubierto.

## Otras investigaciones útiles

- [Diaconu et al. (2025), DL4GAM, tabla 7](https://doi.org/10.1029/2025EA004197). En los Alpes, incorporar el cambio de elevación subió la exhaustividad total de 92,6 % a 93,5 %. En la evaluación de detritos, limitada a 288 glaciares suizos, pasó de 74,3 % a 83,1 %. Es otro ejemplo de una mejora que el promedio global atenúa.
- [Paul et al. (2013), Annals of Glaciology](https://www.cambridge.org/core/journals/annals-of-glaciology/article/on-the-accuracy-of-glacier-outlines-derived-from-remotesensing-data/D9EF9B9A26CEF34970C4F4924C19CE93). Los propios analistas discreparon al delimitar hielo con detritos, con diferencias de área de hasta 30 % en su estudio. Esa cifra no estima el error de nuestras etiquetas.
- [Karasiak et al. (2022), Machine Learning](https://doi.org/10.1007/s10994-021-05972-1). La dependencia espacial entre entrenamiento y prueba puede sobreestimar la capacidad de predecir en sitios nuevos. Una distancia positiva descarta el solapamiento geométrico, pero la independencia estadística requiere evidencia adicional.

Revisión dirigida de antecedentes y comprobación de las salidas existentes, 17 de diciembre de 2026. Se buscaron comparaciones de Random Forest y U-Net en hielo limpio y cubierto, cartografía glaciar con índices de bandas y validación espacial en teledetección. Se consultaron el artículo del taller, publicaciones científicas, el repositorio de los autores y los cuadernos ejecutados. No se realizaron nuevos entrenamientos.

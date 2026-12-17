# Bitácora del proyecto integrador: segmentación de glaciares

## Resultados definitivos de la comparación · 17/12/2026

El [08 ejecutado](notebooks/08_transferencia_ampliada.ipynb) completó las 33 corridas y los controles de 165 filas por fecha. Se verificó que las fuentes coinciden con el cuaderno distribuido. En prueba, E2 logró 73,73 ± 0,07 % de IoU frente a 73,54 ± 1,28 % de E10. E11 encabezó la validación. E2 consiguió el menor error agregado de superficie (5,24 %) y E8 la mayor exhaustividad sobre detritos (23,86 ± 10,38 %). El [00 actualizado](notebooks/00_demostracion.ipynb) incorpora 66 corridas de 04 y 08. Se ejecutó en un kernel nuevo. La copia anterior del 00 en Colab muestra la comparación antigua de E1 y E3. Usar el archivo local del paquete de revisión 08.

## Control de transferencia y ampliación · 17/12/2026

Esta revisión actualiza las conclusiones del 14 de diciembre. El [00](notebooks/00_demostracion.ipynb) recalcula la auditoría y las diferencias a partir de registros incorporados. Se ejecutó en un kernel limpio. El [07](notebooks/07_control_geografico_temporal.ipynb) reentrenó E1 y E3 con 95, 33 y 213 recortes. En la región reservada, RF obtuvo 73,18 % de IoU y E3, 72,63 %. El cambio respecto a los bloques de A no identifica el efecto aislado de una fuga, pues variaron región, fechas y cantidad de datos. El 08 extiende el control a E1–E11. Solo se validó su recorrido con datos simulados y menor presupuesto. Las cifras del informe pertenecen a las corridas reales de 04 y 07.

La [ruta de reproducción](REPRODUCIBILIDAD.md) identifica los insumos y la demostración. La [presentación actual](sustentacion/Presentacion.html) contiene 14 láminas con notas. No usar los PDF previos para exponer esta revisión.

## Cierre experimental · 14/12/2026

Las salidas descargadas después de las corridas de Colab sustituyen los estados pendientes y las hipótesis iniciales de las secciones siguientes. El [análisis para el informe](ANALISIS_INFORME.md) contiene las tablas verificadas contra el 04 y el 05, la interpretación de los mapas y los límites de la evaluación.

- Para reproducir el análisis, usar 01–04, [05 por fecha](notebooks/05_analisis_por_fecha.ipynb), [06 original](notebooks/06_rf_vs_cnn.ipynb) y [06 ampliado](notebooks/06_rf_vs_cnn_ampliado.ipynb). El archivo `05_analisis.ipynb` es la copia previa sin salidas. El 06 original genera los mapas del bosque con vecindad y su importancia por permutación.
- En el Drive personal, las versiones de Colab son [05 por fecha](https://colab.research.google.com/drive/1rVN5QrQsJtX7d2Znb3P-uvRCFCeOBiO-), [06 original](https://colab.research.google.com/drive/1bzzks82keoWC_n8o-aQRrnUI2SpF3sYB) y [06 ampliado](https://colab.research.google.com/drive/1G0lwwTEMuBsGWEqFyvGPgf7BcR31c424). Los enlaces de la sección 11 pertenecen a la cuenta universitaria.
- Usar el 06 para comparar directamente el RF con E3. Su ventaja media es de 3,10 pp de IoU. El bootstrap del 05 agrupa conteos antes de calcular la IoU y da +3,08 pp. En detritos, 41,95 % es la exhaustividad media de E3 en tres semillas y 44,7 % corresponde a una sola semilla del 05.
- La elevación encabeza la importancia por permutación del RF. El NDSI por sí solo supera el criterio fijado de 0,80. Sigue abierta la procedencia precisa de las etiquetas. Mantener como hipótesis la explicación regional de la diferencia entre validación y prueba.
- Queda preparar la entrega de hasta diez páginas con T, E y P, metodología, fuentes APA 7 y declaración de IA. Verificar que el evaluador tenga acceso a las rutas de datos y pesos o instrucciones para regenerarlos. Preparar la demostración y exposición de doce minutos.

Estado al 14/12/2026. Léela entera antes de tocar cualquier notebook. Aquí están las decisiones tomadas y **por qué**: no las revoques sin una razón nueva.

## 1. Objetivo y marco

- **Tarea:** segmentación binaria de glaciares con el dataset de Condori-Quispe et al. (2025). Son imágenes Sentinel-2 L2A con 18 bandas, de la Cordillera Blanca y Vilcabamba (Perú).
- **El dataset es del profesor del curso, coautor del paper.** La crítica al benchmark se presenta como una propuesta de evaluación más exigente, no como "el dataset es trivial".
- **La guía** (`Guia_Proyecto_Integrador.docx`) fija etapas, no modelos:
  1. datos sin fuga;
  2. línea base (RF o regresión logística, y MLP);
  3. CNN propia;
  4. aumento de datos y transfer learning;
  5. tres semillas, análisis de errores y Grad-CAM.

  La rúbrica valora el método y la honestidad más que la exactitud.

## 2. Reglas de trabajo

- **Todo el código va dentro de los notebooks**, sin módulos `.py` externos. Cada integrante debe poder explicar cualquier línea.
- Los notebooks corren en **Google Colab**. Los datos viven en Google Drive, en `MyDrive/topicos2_glaciares/`.
- Los generadores y pruebas sintéticas que crearon los notebooks **se perdieron**: estaban en un directorio temporal. **La fuente de verdad son los `.ipynb` de `notebooks/`.** Edita esos archivos directamente.
- **Test nunca se usa para elegir** nada: umbrales, modelo ni pérdida se eligen en val.
- Redacción en español.

## 3. Notebooks

| Notebook | Qué hace | Estado |
|---|---|---|
| `01_descarga_terabox_a_drive` | Copia el dataset de TeraBox a Drive y verifica md5 (`estado_descarga.json`) | Ejecutado |
| `02_auditoria_dataset` | Formato, bandas, clases, aumentos, fuga | Ejecutado, con salidas |
| `03_preprocesamiento_particion` | Limpieza, partición espacial y nubes; genera `datos/preparado/` | Ejecutado, con salidas |
| `04_modelado` | 11 experimentos × 3 semillas | Ejecutado en L4, con salidas |
| `05_analisis` | Diagnóstico, bootstrap, detritos, Grad-CAM y oclusión | **Escrito y subido. Pendiente de ejecutar en T4.** La copia local no tiene salidas |

IDs de los notebooks en Drive (`MyDrive/topicos2_glaciares/notebooks/`):

- 01 `1s5JFlAVU_EwhMfarf0RtOSd8igHwTfE5`
- 02 `1JGLstbt4wKFkhipE_9CgSLTmxwve_eKJ`
- 03 `1HDk_Hrx0BfDPuCSr-z_cYHvC_JXs2Rwi`
- 04 `1Ee34SqmpzBZCBTjZcYhKlG-5jhoOx5hM`
- 05 `1R08LKrzq0u65KBjL0ghJlnhE8GJSOS-X`

## 4. Hallazgos de la auditoría (02)

- **Tamaño:** 1971 pares, EPSG:32718, 10 m, 512×512.
- **Bandas:** 18 bandas float32, sin descripciones. Orden inferido, en base 0:
  - 0–11 = B01, B02, B03, B04, B05, B06, B07, B08, B09, B11, B12, B8A
  - 12 NDSI · 13 NDVI · 14 NDWI · 15 DEM
  - 16 probablemente hillshade (0–255)
  - 17 probablemente pendiente (0–84°)

  La pendiente usa −3.4e38 como nodata no declarado. RGB = (3, 2, 1).
- **Máscara:** 0 = fondo (88,1 %), 1 = glaciar cubierto de detritos (0,64 %), 2 = glaciar descubierto (11,2 %).
- **Inventario estático:** 285 máscaras tienen el mismo md5 en el mismo lugar con distintas fechas.
- **Fuga en la partición de los autores:** 131 de 171 recortes de EVAL comparten terreno con TRAIN, y 20 de 24 en TEST.
- **Aumentos de los autores:** R90 es inconsistente. Se descartaron todos sus aumentos.

## 5. Decisiones de datos (03)

- **Entrada y etiqueta:** entrada con las 18 bandas; máscara binaria (clases 1 y 2 → glaciar; 255 = ignorar).
- **Píxeles sin datos:** se excluyen de la pérdida y de la IoU. Se descartan las teselas de 256 con menos del 50 % de píxeles válidos.
- **Partición espacial:**
  - Bloques de 20 km, 70/15/15 dentro de cada región.
  - Todas las fechas de un terreno van juntas.
  - Franja de exclusión entre particiones.
  - Los solapes entre 17LRL y 18LTQ se tratan como el mismo terreno.
- **Nubes:** se excluyen los recortes con más del 20 % de nube, según la heurística B02 > 0,25 y NDSI < 0,4.
- **Aumento:** se guardan recortes de 512 para aumentar por traslación (ventanas de 256). **Sin volteos ni rotaciones**, porque la guía lo advierte por la orientación de la ladera.
- **Resultado:**
  - Teselas útiles: train 1064, val 196, test 216.
  - Val es sobre todo Vilcabamba y test sobre todo la Blanca, con solo 4 bloques cada uno. **Es una limitación que hay que declarar.**

## 6. Experimentos y resultados (04)

IoU de test, media de 3 semillas, con el umbral elegido en val.

| Experimento | IoU test |
|---|---|
| E1 RF por píxel | 0,8456 |
| E2 MLP por píxel | 0,8464 |
| **E3 U-Net residual con atención, propia (modelo principal, mejor en val)** | **0,8765 ± 0,0118** |
| E4 la misma, solo RGB | 0,8303 (las 3 semillas llegaron al tope de 60 épocas) |
| E5 E3 con aumento | 0,882 ± 0,0019 |
| E6 / E7 / E8 smp.Unet ResNet-18 SSL4EO: codificador congelado / parcial / completo | 0,8752 / 0,8734 / 0,8815 |
| E9 Dice / E10 focal / E11 BCE+Dice (sobre E3) | 0,8844 / 0,8881 / 0,8843 |

- **Los resultados están en Drive**, en `topicos2_glaciares/experimentos/`:
  - `{nombre}_s{semilla}.json`, con val, test, umbral, historia y `test_por_tesela`;
  - `modelos/*.pt`;
  - `tabla_experimentos.csv`.
- **El RF no se guardó.**
- **Test supera a val en 3–5 puntos en todos los modelos**, por el cambio de región, no por un error.
- **E3 frente a E1:** un 20 % menos de error, y el error de área baja de 6,2 % a 2,7 %.
- **Las diferencias entre E3 y E11 caben en 1–2 desviaciones.** Elegir la pérdida focal mirando test sería fuga.

## 7. Pregunta abierta central: ¿por qué el RF casi empata con las CNN?

**Hipótesis (sin confirmar):** la etiqueta es mayormente espectral. Las evidencias:

- El notebook de los autores `1_generation_of_the_ground_truth_mosaic.ipynb` (https://gitlab.com/williamccondori/glacier-dataset) rasteriza un shapefile con el campo `Tipo`. Excluye "glaciar en roca" y usa `all_touched=True`.
- Las 7 fechas son de 2016, lo que coincide con el inventario del INAIGEM, hecho con NDSI y Sentinel-2.

Lo probable es un método **semiautomático**: el NDSI hace el borrador y un experto corrige y añade los detritos. "Solo NDSI" es casi seguro falso, porque la clase de detritos y la exclusión de nieve estacional requieren trabajo humano.

**Cómo se mide:** sección 6.3 del 05, una regla de un solo umbral de NDSI elegido en val. **Criterio fijado de antemano:** si la regla saca ≥ 0,80, la etiqueta es reproducible espectralmente.

**Decisiones ya tomadas:**

- **No borrar bandas ni reentrenar "sin NDSI".** No es fuga, porque el NDSI está disponible en inferencia. Además, el NDSI = (B03−B11)/(B03+B11) se puede recalcular de las bandas crudas, y quitar B03 y B11 sabotea la física de la nieve y el hielo. La dependencia de las bandas se mide **por oclusión** (sección 11 del 05). E4 (RGB, sin B11) ya funciona como ablación.
- **Grad-CAM es apoyo cualitativo, no la prueba central.** Tiene críticas de fidelidad conocidas.
- **La pérdida no responde "qué aporta la CNN".** Responde cómo tratar el desbalance y los bordes.

**Marco del informe:**

1. Fuga en la partición original, corregida.
2. Etiqueta mayormente espectral, medida con la regla NDSI.
3. Evaluación separada de píxeles difíciles, bordes y detritos, que es donde se ve el aporte del contexto espacial.

## 8. Contenido del 05 (`05_analisis.ipynb`)

- **Configuración:**
  - Modelo principal: `E3_unet_propia`.
  - Modelos con predicción por píxel: E2, E4, E3, E8 y E10. El MLP sustituye al RF porque el RF no se guardó.
- **Bootstrap:** pareado **por terreno** (la misma huella en cualquier fecha), con 2000 remuestreos e IC del 95 %.
- **Secciones:**
  - Tabla del 04, curvas de entrenamiento e importancia de bandas del RF.
  - 6: diagnóstico. 6.1 predictores triviales · 6.2 distancias entre particiones · 6.3 regla NDSI · 6.4 píxeles fáciles y difíciles · 6.5 errores en el borde (±2 px).
  - 7: bootstrap y diagrama de intervalos.
  - 8: IoU agregada frente a la media por tesela, por región y por fecha.
  - 9: detritos. Relee las máscaras de 3 clases de `ruta_img` y mide la exhaustividad en glaciar cubierto y descubierto.
  - 10: galería de errores.
  - 11: Seg-Grad-CAM (cuello de E3 y `encoder.layer4` de E8), más oclusión de 7 grupos de bandas.
  - 12: mapas de atención de E3.
  - 13: `analisis/resumen_analisis.json`.
  - 14: apagar la VM.

## 9. Pendientes

1. **Ejecutar el 05 en T4** e interpretar sobre todo la 6.3, la 6.4, la 9, la 11 y el bootstrap.
2. **Preguntar al profesor:**
   - cómo se generaron las máscaras (¿NDSI con corrección manual, o digitalización?);
   - qué son las bandas 17 y 18 (contando desde 1; índices 16 y 17).
3. **Búsqueda bibliográfica** (prompt de Perplexity ya redactado). Hay que verificar cada cifra en el PDF original.
4. **Propuesta de `06_rf_vs_cnn`, aprobada e implementada (sección 11).** Incluye:
   - el RF reentrenado con la misma configuración;
   - el mapa de desacuerdo píxel a píxel entre RF y E3, descrito por borde, detritos, sombra, pendiente y NDSI;
   - una ablación de contexto (barajar píxeles dentro de la tesela);
   - un RF con rasgos de vecindad;
   - la importancia por permutación.
5. **Informe y exposición. Hay que declarar:**
   - el cambio de RGB a 18 bandas;
   - el cambio de MobileNetV2 (propuesta) a ResNet-18 SSL4EO;
   - la GPU usada (L4);
   - que E4 llegó al tope de épocas;
   - que el MLP sustituye al RF en el análisis por píxel;
   - la limitación de región entre val y test;
   - la limitación de la etiqueta.

## 10. Cierre de la sustentación · revisión del 14/12/2026

### Resultado que ya se puede defender

En la tabla del 04, RF y MLP por píxel difieren en 0,08 puntos porcentuales de IoU. La U-Net propia E3 tiene la mayor IoU media de validación (0,8446). Frente a RF, pasa de 84,56 % a 87,65 % de IoU en prueba. La exhaustividad sube de 88,77 % a 92,56 % y la precisión baja de 94,68 % a 94,31 %. Por cada 1000 píxeles de glaciar de referencia, la red recupera unos 38 más en promedio. El error relativo de área agregado baja de 6,24 % a 2,67 %. Este último indicador puede ocultar compensaciones entre zonas y fechas.

El RF recibe 18 valores por píxel, incluidos índices y variables del terreno. Puede combinar umbrales sobre ellos. La U-Net también utiliza el entorno. El resultado es compatible con un aporte del contexto, pero comparar dos familias de modelos no aísla su causa. E3 frente a E4 compara conjuntos de bandas completos. No identifica por separado el efecto del NDSI. E4 agotó las 60 épocas.

### Guion de 12 minutos

| Tiempo | Qué mostrar | Idea para explicar |
|---|---|---|
| 0–1 min | Imagen, máscara y objetivo | Delimitar superficie glaciar en las observaciones disponibles. No estimamos retroceso temporal. |
| 1–3 min | Mapa del 03 | Explicar por qué las fechas de un terreno van juntas. Reconocer los cuatro bloques de prueba y la distinta composición regional. |
| 3–5 min | Tabla del 04 | RF, MLP, E3, RGB, aumento y transferencia. Justificar los cambios respecto de la propuesta y la selección por validación. |
| 5–7 min | RF frente a E3 | Mostrar los 38 píxeles recuperados por cada 1000 y el costo en precisión. Añadir error por fecha e intervalo por terreno del 05. |
| 7–10 min | Demostración con una tesela típica y una difícil | Mostrar imagen, referencia, predicción, omisiones y falsas alarmas. Contrastar con la regla NDSI y explicar una activación y una oclusión observadas. |
| 10–12 min | Límites y conclusión | Distinguir evidencia de hipótesis. Discutir detritos, cobertura, etiquetas repetidas y qué falta validar en otros terrenos. |

### Antes de entregar

- Ejecutar el 05 local actualizado en Colab con acceso a los archivos del 04. La sección 8.1 guarda `metricas_por_fecha_y_semilla.csv` y las medias en `resumen_analisis.json`. Verificar las siete fechas de prueba. La nueva celda solo se ha comprobado con datos sintéticos.
- Revisar el intervalo E3 menos RF. Si incluye cero, describir la mejora como observada en esta muestra e incierta entre terrenos. Aunque lo excluya, evitar generalizar a otras cordilleras. La composición regional es una posible explicación de la brecha entre validación y prueba.
- Reportar la IoU de la regla NDSI, incluso si queda bajo 0,80. El umbral de referencia es un criterio del equipo. La coincidencia con una máscara no prueba su origen.
- Los mapas por píxel del 05 usan la semilla mediana por validación. Comparar E2 con E3 en bordes y detritos e identificar al MLP por su nombre. El RF solo participa donde existen conteos guardados. Para cerrar la guía no hace falta el 06.
- Verificar ejecución en orden, rutas y acceso sin compartir credenciales. Preparar la demostración con salidas guardadas como respaldo. Informe de hasta 10 páginas con fuentes en APA 7, cambios frente a la propuesta y declaración final de uso de Claude y Codex con las verificaciones realmente realizadas.

## 11. Cuadernos vigentes en Colab (14/12/2026)

Usar estas copias nuevas de Mi unidad. La referencia anterior al 05 corresponde a una versión previa. Ambos archivos se verificaron por MD5 contra los locales.

1. [05 · Análisis por fecha](https://colab.research.google.com/drive/1VFhUNQUiL4JJoJpa8KHGKbQ1xckCtorS). Se mantiene la probabilidad en float32 hasta aplicar el umbral, como en 04. La última celda desconecta la máquina.
2. [06 · RF frente a CNN](https://colab.research.google.com/drive/1m887EXhnYPgTNdiuyU0ZShUoarjpvfpW). Aprobado como análisis exploratorio. Compara E1 reconstruido, E3 guardado y RF con medias 5 × 5. Incluye permutación de bandas en validación, alteración espacial y mapas de desacuerdo. La banda de sombreado no es una máscara de sombra real.

Ambos requieren los datos del proyecto y el 04 en la cuenta montada. No dependen entre sí. En el 06 revisar primero las diferencias de reproducción frente al 04 en `experimentos/rf_vs_cnn/iou.csv`. Las pruebas sintéticas reducidas del núcleo del 06 en CPU de Colab no sustituyen la ejecución con datos reales, pendiente para ambos cuadernos.

# Segmentación de glaciares con Sentinel-2

Sergio Sebastián Pezo Jiménez y Arbués Enrique Pérez Villegas · UNI · Tópicos II

## Presentación de la revisión 08

Para la demostración abre el archivo **00_demostracion.ipynb de este paquete** en Jupyter o súbelo a Colab desde Archivo → Subir cuaderno. Ejecuta todas las celdas en CPU. La sección 3 debe mostrar E10 frente a E2, con diferencias de medias de +4,17 y −0,19 puntos. La sección 4 contiene las 55 combinaciones de fecha y modelo. La celda del gráfico usa las cifras impresas por corrida para los puntos y las medias publicadas para las etiquetas. Los resultados por semilla ya están redondeados, lo que explica diferencias de una centésima.

El cuaderno 08 ejecutado contiene los 33 ajustes, el control de separación y las tablas del destino. El 04 contiene los 33 ajustes por bloques. El 07 sirve de control previo de E1 y E3. Las cifras de prueba de esas seis combinaciones concuerdan con el 08 al redondear a dos decimales. En el informe se cuentan una sola vez.

## Qué ejecutar según el objetivo

| Objetivo | Cuaderno y requisitos | Qué comprueba |
|---|---|---|
| Demostración en clase | [00_demostracion](notebooks/00_demostracion.ipynb) · CPU, sin Drive | Vuelve a contar coincidencias en el inventario y a calcular diferencias entre modelos y errores por fecha con las salidas de 04 y 08. |
| Reproducir los resultados del informe | Ruta A y ruta B, abajo | Reentrenamiento con las particiones y las decisiones originales. |
| Reproducir las once configuraciones del protocolo B | [08_transferencia_ampliada](notebooks/08_transferencia_ampliada.ipynb) · Colab con GPU y los TIFF originales | Reconstruye el catálogo y la división de B en un solo cuaderno. Entrena y evalúa E1–E11. No requiere datos preparados ni pesos del equipo. |

**Para evaluar la reproducibilidad del entrenamiento completo**, usar el 08 con los datos. El 00 permite demostrar la auditoría y el análisis durante la exposición. Sus resultados provienen de los registros impresos, que pueden diferir en una centésima de los promedios calculados antes del redondeo. Por ejemplo, E1 en A da 84,55 % al recalcular desde el registro y 84,56 % en el resumen del 04.

## Acceso a los datos

1. Usar [el repositorio de los autores](https://gitlab.com/williamccondori/glacier-dataset) y el [enlace de datos](https://1024terabox.com/s/18L6x2ToxHjNwncUiqv7CuQ). El directorio es `GLACIER_DATASET/DATASET (IMAGES)`. El [01](notebooks/01_descarga_terabox_a_drive.ipynb) automatiza la descarga a una cuenta propia y requiere autorización de TeraBox y Drive. Si ya se cuenta con los TIFF, omitir el 01. La disponibilidad del enlace y las cuotas dependen del proveedor.
2. Conservar las carpetas en `MyDrive/topicos2_glaciares/datos/terabox_original/GLACIER_DATASET/DATASET (IMAGES)/`. Debajo deben estar `TRAIN`, `EVAL` y `TEST`, cada una con `IMG` y `MASK`. Son 1 776, 171 y 24 pares, respectivamente. De los 1 971 pares se usan 491 originales. Los XML no cuentan como imágenes.
3. Comprobar espacio disponible en Drive. Solo los TIFF del paquete completo ocupan aproximadamente 38 GB. Reservar margen para pesos y resultados. El 08 lee las imágenes originales y guarda localmente los 341 recortes seleccionados con sus máscaras. Para la caché y los puntos de control se recomiendan 10 GB locales libres. Colab debe poder descargar [los pesos de TorchGeo](https://huggingface.co/torchgeo/resnet18_sentinel2_all_moco).
4. Iniciar una sesión limpia en Colab con GPU, preferiblemente L4. Seleccionar **Ejecutar todas** y autorizar el montaje de la cuenta que tiene los datos. Mantener las credenciales fuera del cuaderno y evitar proyectar la autorización. Los entrenamientos pueden tardar horas y usar unidades de cómputo. Al acabar, comprobar las salidas antes de desconectar. Para reproducir en otra cuenta se necesita acceso a los datos originales. Los enlaces personales a cuadernos no conceden ese acceso.

## Ruta A · Bloques espaciales

- [02](notebooks/02_auditoria_dataset.ipynb) revisa tipos, etiquetas, aumentos y ubicaciones. [03](notebooks/03_preprocesamiento_particion.ipynb) crea `datos/preparado/`. Deben quedar 284, 49 y 54 recortes en entrenamiento, validación y prueba. El 03 genera el catálogo que también usa el 07.
- [04](notebooks/04_modelado.ipynb) ajusta E1 a E11 con las semillas 0, 1 y 2. Para repetir desde cero usar un espacio de proyecto sin resultados previos. El 04 puede reutilizar resultados ya existentes. Las celdas de cierre de los cuadernos anteriores pueden desmontar Drive y apagar la sesión. Abrir el siguiente cuaderno en su propio entorno.
- [05 por fecha](notebooks/05_analisis_por_fecha.ipynb) calcula errores, compara predicciones y genera mapas. La última celda solo apaga la sesión. [06 original](notebooks/06_rf_vs_cnn.ipynb) y [06 ampliado](notebooks/06_rf_vs_cnn_ampliado.ipynb) contienen la comparación por grupos y las intervenciones sobre las entradas. Se conserva el 05 sin sufijo como versión histórica fuera de la entrega.

## Ruta B · Región y fechas reservadas

Ejecutar [08](notebooks/08_transferencia_ampliada.ipynb) en GPU desde los TIFF. Para contrastar el control previo de E1 y E3, usar [07](notebooks/07_control_geografico_temporal.ipynb) con los originales y el catálogo del 03. Los 95/33/213 recortes equivalen a 368/124/839 teselas. Hay 20 recortes excluidos por nube y 130 en reserva. Las distancias mínimas observadas fueron 5,12 km entre entrenamiento y validación y 602,31 km entre entrenamiento y prueba. Verificar ceros en todos los controles de intersección. El informe incluye los once modelos de B.

## Controles del 08

- El 08 parte de los mismos TIFF y reutiliza las definiciones de 03, 04 y 07. La primera lectura calcula extensión y fracción de nube. La segunda verifica los rásteres elegidos. La normalización solo usa entrenamiento. La ampliación fija las pérdidas E9 a E11 sobre E3 y el plan completo antes de medir la prueba. Es un análisis exploratorio sobre un destino ya estudiado.
- Cada ejecución escribe en una carpeta nueva bajo `MyDrive/topicos2_glaciares/experimentos/control08/`. Se conservan entorno y paquetes, catálogo, reparto, auditoría, normalización, pesos, progreso y selección. `progreso.json` identifica ajustes terminados. El cuaderno no reanuda automáticamente una ejecución interrumpida.
- Verificar **33 filas** en `resultados.csv`, **165 filas** en `por_fecha.csv`, cinco fechas por modelo y semilla, y la salida final de evaluación. Conservar también `seleccion.json`, `resumen.csv`, `resumen_fechas.csv`, `auditoria.csv`, las curvas y el cuaderno descargado con salidas. Un entorno o GPU diferente puede cambiar el último decimal y la época elegida.
- Las corridas originales registran PyTorch 2.14.1, GPU NVIDIA L4 y, en el 04, Segmentation Models PyTorch 0.6.0. El 08 instala esta versión de la biblioteca de segmentación y registra el entorno efectivo. La ejecución real archivada terminó en una L4 y generó la carpeta control08_h1psjewu. El 08 verifica que haya 33 filas de resultados globales y 165 por fecha antes de mostrar los resúmenes. Los CSV se guardan en el Drive de cada ejecución. El paquete incorpora las tablas visibles del cuaderno.

## Sustentación y fuentes

La [presentación interactiva](sustentacion/defensa_visual/Glaciares.html) se abre sin conexión. Usa las flechas para navegar, F para pantalla completa y N para alternar las notas. Sergio cubre las láminas 1–11 y Arbués las 12–24. Las láminas 12 y 15 muestran las pérdidas y las métricas en notación matemática. La lámina 13 explica el código del 08. Para una demostración breve se puede usar la sección 3 del 00 durante la lámina 17.

La sustentación incluye un [PDF de respaldo](sustentacion/defensa_visual/Glaciares.pdf), un [guion con tiempos y preguntas](sustentacion/defensa_visual/Guion.md) y una [celda opcional de galería para B](sustentacion/defensa_visual/galeria_b.py). El manuscrito fuente es [main.tex](informe/main.tex), en una columna. Las referencias y la declaración de uso de IA figuran al final del informe.

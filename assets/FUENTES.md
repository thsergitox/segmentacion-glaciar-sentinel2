# Procedencia y alcance de las figuras

Consulta: 21 de noviembre de 2026. Este registro acompaña la propuesta; no acredita entrenamiento ni validación de los datos.

## Imagen satelital

- Archivo: `escena_sentinel2.jpg`, previsualización descargada sin modificar.
- Origen: https://sentinel-s2-l1c.s3.amazonaws.com/tiles/18/L/TQ/2016/7/28/0/preview.jpg
- Metadatos originales: https://sentinel-s2-l1c.s3.amazonaws.com/tiles/18/L/TQ/2016/7/28/0/tileInfo.json
- Copia de metadatos: `escena_sentinel2_metadata.json`.
- Contiene datos Copernicus Sentinel (2016). La tesela T18LTQ y la fecha 28/07/2016 aparecen en el listado de originales del conjunto de Condori y colaboradores. La vista se obtuvo del archivo público Sentinel-2/AWS, no de un TIFF de entrenamiento. No es una máscara ni una predicción. La fecha/tesela coinciden; no se afirma identidad binaria ni equivalencia entre niveles de procesamiento.

## Inventario del dataset

- Repositorio de los autores: https://gitlab.com/williamccondori/glacier-dataset
- Enlace que publica el repositorio: https://1024terabox.com/s/18L6x2ToxHjNwncUiqv7CuQ
- Listado consultado: `/GLACIER_DATASET/DATASET (IMAGES)/{TRAIN,EVAL,TEST}/{IMG,MASK}` mediante la interfaz pública del enlace.
- Evidencia de nombres, tamaños y huellas publicadas: `inventario_dataset.json`. Este inventario conserva también los auxiliares XML del listado, que NO son imágenes ni máscaras.
- Solo archivos terminados en `.tif`: TRAIN 1776 imágenes/1776 máscaras; EVAL 171/171; TEST 24/24. Los nombres coinciden tras retirar los prefijos `IMG__` y `MASK__`.
- El listado contiene además 1 auxiliar XML en TRAIN/IMG, 1 en TRAIN/MASK, 4 en EVAL/MASK y 1 en TEST/IMG. Su inclusión inicial explicaba diferencias aparentes, corregidas antes de cerrar la propuesta.
- TRAIN contiene aumentos identificables en los nombres. No interpretar el conteo como cantidad de observaciones independientes ni adoptar la partición heredada sin evaluar fuga espacial y parentesco entre aumentos.
- Los cuadernos públicos incluyen preparación de máscaras y generación de recortes. La carpeta `DATASET` contiene archivos `.npy`; `ORIGINALS` contiene productos Sentinel-2 y elevación; `SHAPEFILE` contiene datos vectoriales. No se descargó íntegramente el paquete ni se verificaron las matrices, bandas, clases, georreferenciación o condiciones de reutilización de todos los datos.
- El intento de obtener una descarga directa del paquete mediante el enlace devolvió un error del servicio. No se incorporaron vistas TIFF oscuras o no interpretables.

## Arquitectura

Esquema vectorial propio en TikZ, incluido en el `.tex`, inspirado en U-Net (Ronneberger, Fischer y Brox, 2015; https://arxiv.org/abs/1505.04597). Representa una configuración propuesta, no resultados ni una reproducción del gráfico del artículo. La variante de transferencia usa MobileNetV2 como codificador (Sandler et al., 2018; https://arxiv.org/abs/1801.04381).

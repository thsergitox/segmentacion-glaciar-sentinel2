# Segmentación glaciar con Sentinel-2

Proyecto Integrador de Tópicos II, Facultad de Ciencias, Universidad Nacional de Ingeniería.

**Autores:** Sergio Sebastián Pezo Jiménez y Arbués Enrique Pérez Villegas.

Comparamos un bosque aleatorio, un MLP por píxel y variantes de U-Net para delimitar glaciares en los Andes peruanos. El protocolo A separa los recortes por bloques espaciales. El protocolo B reserva otra región y otras fechas. Ambos se evalúan con tres semillas por configuración. Las etiquetas distinguen fondo, hielo cubierto de detritos e hielo limpio. La salida agrupa ambos tipos de hielo como glaciar.

## Historial de desarrollo

El proyecto empezó en el repositorio del curso y se reunió en este repositorio independiente el 17 de diciembre de 2026. El historial original conserva los siguientes hitos.

| Fecha (Lima) | Trabajo registrado |
| --- | --- |
| 21 de noviembre de 2026 | [Propuesta y fuentes del dataset](https://github.com/Arbues/topicos2-pc01-pc03/commit/8a12ac19a7a63fa1aa3db9cfc5562031530e0e23) |
| 14 de diciembre de 2026 | [Cuadernos 01 a 05](https://github.com/Arbues/topicos2-pc01-pc03/commit/d511c8ab3ab958d37233fbcf97fdabca3a114fdd) y [bitácora de decisiones y resultados](https://github.com/Arbues/topicos2-pc01-pc03/commit/1a733cfcb659a8d32a97c7af0e705e03a4c34864) |

Los enlaces al repositorio del curso requieren acceso a ese repositorio.

## Sustentación

| Material | Uso |
| --- | --- |
| [Presentación en PDF](sustentacion/defensa_visual/Glaciares.pdf) | 24 láminas para 12 minutos |
| [Presentación interactiva](sustentacion/defensa_visual/Glaciares.html) | Descargar y abrir en el navegador. Funciona sin conexión |
| [Guion](sustentacion/defensa_visual/Guion.md) | Seis minutos por expositor, indicaciones de pantalla y preparación para preguntas |
| [Informe final en PDF](informe/main.pdf) y [fuentes LaTeX](informe/main.tex) | Manuscrito de 10 páginas, resultados, discusión y referencias |

## Cuadernos

| Cuaderno | Uso |
| --- | --- |
| [08 · Transferencia ampliada](notebooks/08_transferencia_ampliada.ipynb) | Código principal para la exposición. Protocolo B desde los GeoTIFF hasta los once modelos, la evaluación y Grad-CAM |
| [03 · Preprocesamiento](notebooks/03_preprocesamiento_particion.ipynb) y [04 · Modelado](notebooks/04_modelado.ipynb) | Preparación y entrenamiento del protocolo A |
| [05 · Análisis por fecha](notebooks/05_analisis_por_fecha.ipynb) y [06 · Comparación ampliada](notebooks/06_rf_vs_cnn_ampliado.ipynb) | Evaluación e inspección visual del protocolo A |
| [00 · Demostración](notebooks/00_demostracion.ipynb) | Demostración breve con resultados archivados |

El [procedimiento de reproducción](REPRODUCIBILIDAD.md) indica cómo obtener los GeoTIFF, preparar Google Drive y ejecutar cada protocolo en Colab. El repositorio contiene código, salidas de los cuadernos y figuras. Los GeoTIFF originales y los pesos de las corridas se obtienen mediante el procedimiento descrito allí.

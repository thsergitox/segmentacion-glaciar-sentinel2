# Segmentación glaciar con Sentinel-2

Proyecto Integrador de Tópicos II, Facultad de Ciencias, Universidad Nacional de Ingeniería.

**Autores:** Sergio Sebastián Pezo Jiménez y Arbués Enrique Pérez Villegas.

Comparamos un bosque aleatorio, un MLP por píxel y variantes de U-Net para delimitar glaciares en los Andes peruanos. El protocolo A separa los recortes por bloques espaciales. El protocolo B reserva otra región y otras fechas. Ambos se evalúan con tres semillas por configuración. Las etiquetas distinguen fondo, hielo cubierto de detritos e hielo limpio. La salida agrupa ambos tipos de hielo como glaciar.

## Sustentación

| Material | Uso |
| --- | --- |
| [Presentación en PDF](sustentacion/defensa_visual/Glaciares.pdf) | 24 láminas para 12 minutos |
| [Presentación interactiva](sustentacion/defensa_visual/Glaciares.html) | Descargar y abrir en el navegador. Funciona sin conexión |
| [Guion](sustentacion/defensa_visual/Guion.md) | Seis minutos por expositor, indicaciones de pantalla y preparación para preguntas |
| [Informe LaTeX](informe/main.tex) | Manuscrito, resultados, discusión y referencias |

## Cuadernos

| Cuaderno | Uso |
| --- | --- |
| [08 · Transferencia ampliada](notebooks/08_transferencia_ampliada.ipynb) | Código principal para la exposición. Protocolo B desde los GeoTIFF hasta los once modelos, la evaluación y Grad-CAM |
| [03 · Preprocesamiento](notebooks/03_preprocesamiento_particion.ipynb) y [04 · Modelado](notebooks/04_modelado.ipynb) | Preparación y entrenamiento del protocolo A |
| [05 · Análisis por fecha](notebooks/05_analisis_por_fecha.ipynb) y [06 · Comparación ampliada](notebooks/06_rf_vs_cnn_ampliado.ipynb) | Evaluación e inspección visual del protocolo A |
| [00 · Demostración](notebooks/00_demostracion.ipynb) | Demostración breve con resultados archivados |

El [procedimiento de reproducción](REPRODUCIBILIDAD.md) indica cómo obtener los GeoTIFF, preparar Google Drive y ejecutar cada protocolo en Colab. El repositorio contiene código, salidas de los cuadernos y figuras. Los GeoTIFF originales y los pesos de las corridas se obtienen mediante el procedimiento descrito allí.

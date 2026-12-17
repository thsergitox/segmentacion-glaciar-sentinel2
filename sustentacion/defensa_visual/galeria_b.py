"""Celda opcional para pegar al final del 08, con su runtime todavía activo."""
from matplotlib.colors import ListedColormap

COLORES_REFERENCIA = ListedColormap(["#141a20", "#e99532", "#36d9e0", "#777777"])
COLORES_PREDICCION = ListedColormap(["#141a20", "#f4f4f4", "#777777"])
COLORES_ERROR = ListedColormap(
    ["#141a20", "#32bb57", "#e63832", "#2860ea", "#777777"]
)


def elegir_escenas_b(teselas):
    """Toma hasta cuatro fechas y prioriza teselas con detritos en cada una."""
    por_fecha = {}
    for indice, (recorte, fila, columna) in enumerate(teselas.claves):
        fecha = str(registro.at[recorte, "fecha"])
        y = matriz(recorte, "Y")[fila:fila + LADO, columna:columna + LADO]
        cubierto = int((y == 1).sum())
        glaciar = cubierto + int((y == 2).sum())
        if glaciar < LADO * LADO * 0.01:
            continue
        opcion = (cubierto, glaciar, indice)
        if fecha not in por_fecha or opcion > por_fecha[fecha]:
            por_fecha[fecha] = opcion
    return [opcion[2] for _, opcion in sorted(por_fecha.items())[:4]]


def mapas_visuales(y, pred):
    """Codifica la referencia, la salida y los tipos de error por separado."""
    valido = y != IGNORAR
    hielo = valido & (y > 0)
    pred = pred & valido
    errores = np.zeros_like(y)
    errores[pred & hielo] = 1
    errores[pred & ~hielo] = 2
    errores[~pred & hielo] = 3
    errores[~valido] = 4
    return (
        np.where(valido, y, 3),
        np.where(valido, pred.astype(np.uint8), 2),
        errores,
    )


def mostrar_galeria_b():
    """Muestra la predicción binaria de E3 sobre escenas de la región reservada."""
    corridas = json.loads((SALIDA / "seleccion.json").read_text())["corridas"]
    corrida = next(r for r in corridas if r["modelo"] == "E3" and r["semilla"] == 1)
    red = recuperar(corrida)
    teselas = Teselas("test")
    ejemplos = elegir_escenas_b(teselas)
    if not ejemplos:
        raise RuntimeError("No se encontraron teselas de prueba con suficiente hielo.")
    figura, ejes = plt.subplots(len(ejemplos), 4, figsize=(13, 3.2 * len(ejemplos)), squeeze=False)
    for eje, indice in zip(ejes, ejemplos):
        recorte, fila, columna = teselas.claves[indice]
        x, objetivo = teselas[indice]
        y = objetivo.numpy()
        pred = probabilidad(red, x[None])[0] > np.float32(corrida["umbral"])
        ref, mascara, errores = mapas_visuales(y, pred)
        imagen = matriz(recorte, "X")[[3, 2, 1], fila:fila + LADO, columna:columna + LADO]
        rgb = np.clip(imagen.transpose(1, 2, 0) / 3500, 0, 1)
        fecha = registro.at[recorte, "fecha"]
        tesela = registro.at[recorte, "tesela"]
        eje[0].imshow(rgb)
        eje[0].set_title(f"RGB · {tesela} · {fecha}\nRecorte {recorte} · ventana ({fila}, {columna})")
        eje[1].imshow(ref, cmap=COLORES_REFERENCIA, vmin=0, vmax=3, interpolation="nearest")
        eje[1].set_title("Referencia · naranja detritos, cian limpio")
        eje[2].imshow(mascara, cmap=COLORES_PREDICCION, vmin=0, vmax=2, interpolation="nearest")
        eje[2].set_title("Salida binaria · blanco glaciar")
        eje[3].imshow(errores, cmap=COLORES_ERROR, vmin=0, vmax=4, interpolation="nearest")
        eje[3].set_title("Errores · verde VP, rojo FP, azul FN")
        for panel in eje:
            panel.set_axis_off()
    figura.suptitle("Protocolo B · E3, semilla 1 · El gris indica píxeles sin datos")
    figura.tight_layout()
    plt.show()


mostrar_galeria_b()


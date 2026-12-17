# Pegar en una celda nueva del mismo runtime del 08, tras interrumpir el ajuste.
# Conserva los umbrales elegidos en validación y los pesos ya guardados.
def conteos(pred,y):
    valido = y!=255
    hielo = valido & (y>0)
    return dict(vp=int((pred & hielo).sum()),fp=int((pred & (y==0)).sum()),
                fn=int((~pred & hielo).sum()),cubierto=int((y==1).sum()),
                hallado=int((pred & (y==1)).sum()),limpio=int((y==2).sum()),
                hallado_limpio=int((pred & (y==2)).sum()))

def porcentaje(a,b):
    return 100*a/b if b else np.nan

def medir(c):
    vp,fp,fn = c.vp,c.fp,c.fn
    return dict(iou=porcentaje(vp,vp+fp+fn),dice=porcentaje(2*vp,2*vp+fp+fn),
                precision=porcentaje(vp,vp+fp),recall=porcentaje(vp,vp+fn),
                recall_detritos=porcentaje(c.hallado,c.cubierto),
                recall_limpio=porcentaje(c.hallado_limpio,c.limpio),
                area_ref_km2=(vp+fn)*.0001,area_pred_km2=(vp+fp)*.0001,
                error_km2=abs(fp-fn)*.0001,error_area_pct=porcentaje(abs(fp-fn),vp+fn))


def recuperar(fila):
    ruta = SALIDA/fila['archivo']
    assert hashlib.sha256(ruta.read_bytes()).hexdigest() == fila['sha256']
    if fila['modelo']=='E1':
        return joblib.load(ruta)
    red = crear_red(fila['modelo'])
    red.load_state_dict(torch.load(ruta,map_location='cpu',weights_only=True))
    return red.to(DEVICE).eval()

def prueba_unica(fila,datos,y):
    modelo = recuperar(fila)
    filas = []
    for inicio in range(0,len(datos),4):
        idx = range(inicio,min(inicio+4,len(datos)))
        x = torch.stack([datos[q][0] for q in idx])
        pred = probabilidad(modelo,x)>np.float32(fila['umbral'])
        for q,p in zip(idx,pred):
            k,i,j = datos.claves[q]
            filas.append(dict(recorte=k,fila=i,columna=j,fecha=registro.at[k,'fecha'],**conteos(p,y[q])))
    return pd.DataFrame(filas)

def corridas_disponibles():
    registro_progreso = SALIDA / 'progreso.json'
    if not registro_progreso.is_file():
        raise FileNotFoundError(f'No encontré el progreso del entrenamiento en {SALIDA}')
    ajustes = json.loads(registro_progreso.read_text())
    cohorte = [ajuste for ajuste in ajustes if ajuste['semilla'] == 0]
    assert cohorte and all((SALIDA / f['archivo']).is_file() for f in cohorte)
    assert len({f['modelo'] for f in cohorte}) == len(cohorte)
    return cohorte

def evaluar_semilla_cero():
    cohorte = corridas_disponibles()
    datos = Teselas('test')
    assert len(datos) == 839, 'La prueba debe conservar las 839 teselas del protocolo.'
    etiquetas = referencias(datos)
    carpeta = SALIDA / 'prueba_parcial_semilla_0'
    carpeta.mkdir(exist_ok=True)
    totales, fechas = [], []
    for ajuste in cohorte:
        nombre = ajuste['modelo']
        tabla = prueba_unica(ajuste, datos, etiquetas)
        columnas = ['recorte', 'fila', 'columna']
        grupos = tabla.drop(columns=columnas).groupby('fecha').sum()
        assert set(grupos.index) == FECHAS_TEST
        identificador = dict(modelo=nombre, semilla=0, umbral=ajuste['umbral'])
        total = dict(**identificador, iou_val_pct=100 * ajuste['iou_val'], **medir(grupos.sum()))
        totales.append(total)
        fechas.extend(dict(**identificador, fecha=d, **medir(c)) for d, c in grupos.iterrows())
        pd.DataFrame(totales).to_csv(carpeta / 'resultados.csv', index=False)
        pd.DataFrame(fechas).to_csv(carpeta / 'por_fecha.csv', index=False)
        print(f"{nombre} | IoU prueba {total['iou']:.2f}% | Dice {total['dice']:.2f}%"
              f" | Error de área {total['error_area_pct']:.2f}%", flush=True)
    print(f'Prueba preliminar de {len(totales)} modelos, semilla 0, en {carpeta}')
    display(pd.DataFrame(totales).round(2))

evaluar_semilla_cero()

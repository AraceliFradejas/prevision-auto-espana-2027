# Cómo estudio y demuestro mi análisis

Soy Araceli Fradejas Muñoz. Abro `01_analisis_y_prevision_guiada.ipynb` para reconstruir el análisis con mis módulos reales y practicar mi explicación. Incluyo fuentes, auditoría, exploración, entrenamiento y comparación, reserva, cálculo de métricas, previsión y contribuciones de Ridge.

En Jupyter local utilizo Python 3.12 y preparo mi entorno desde la raíz del repositorio:

```bash
python -m pip install -r requirements-modelos.txt -r requirements-notebooks.txt
```

Abro el cuaderno en Jupyter o en un editor con soporte para notebooks y selecciono ese entorno como kernel. `ipykernel` prepara el kernel, no instala por sí solo la aplicación JupyterLab. Si necesito esa aplicación la instalo por separado.

He ejecutado las 11 celdas del cuaderno completo en un kernel local nuevo con instalación limpia y en Google Colab. He repetido allí el recorrido después de reiniciar para cargar las versiones instaladas. La última celda regenera las cinco fases del análisis, ejecuta las 14 pruebas y compara resultados con tolerancias explícitas. Conservo [mi registro de cierre y capturas](../docs/memoria_defensa.md#comprobación-técnica-y-evidencias-de-colab). Si el control detecta bibliotecas cargadas distintas de las instaladas, reinicio la sesión y ejecuto todo.

No necesito claves API. Regenero salidas en `results/notebook/`, ignoradas por Git, sin reemplazar mi selección congelada en `docs/`. No presento el ajuste de los modelos como prueba de que superen la referencia; comparo sus errores.

He tomado como referencia el enfoque pedagógico de mi capstone anterior, con explicación, celdas y resultados. Utilizo asistencia de IA y revisaré personalmente la argumentación antes de defenderla.

## Cómo ejecuto mi ampliación económica posterior al 29N

He añadido una duodécima celda de código que calcula la sensibilidad con `escenarios_politicas.py`, muestra los resultados y dibuja su gráfico. He ejecutado las doce celdas actuales localmente sin errores y las dieciocho pruebas de la versión ampliada. Mantengo la versión compartida sin salidas para ejecutarla de nuevo. La ejecución de once celdas en Colab y catorce pruebas que describo arriba corresponde al cierre original; no afirmo ejecución remota de la nueva celda.

No atribuyo una elasticidad ni una probabilidad a un partido. Distingo una variación hipotética de demanda de un cambio de renta familiar. Explico fuentes y supuestos en [mi escenario económico](../docs/memoria_defensa.md#ampliación-sensibilidad-económica-posterior-al-29n).

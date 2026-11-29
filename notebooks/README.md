# Cómo estudio y demuestro mi análisis

Soy Araceli Fradejas Muñoz. Abro `01_analisis_y_prevision_guiada.ipynb` para reconstruir el análisis con mis módulos reales y practicar mi explicación. Incluyo fuentes, auditoría, exploración, entrenamiento y comparación, reserva, cálculo de métricas, previsión y contribuciones de Ridge.

En Jupyter local utilizo Python 3.12 y preparo mi entorno desde la raíz del repositorio:

```bash
python -m pip install -r requirements-modelos.txt -r requirements-notebooks.txt
```

Abro el cuaderno en Jupyter o en un editor con soporte para notebooks y selecciono ese entorno como kernel. `ipykernel` prepara el kernel, no instala por sí solo la aplicación JupyterLab. Si necesito esa aplicación la instalo por separado.

He ejecutado el cuaderno completo en un kernel local nuevo y guardado las salidas. Utilizo dependencias locales ya disponibles; no afirmo haber comprobado una instalación desde cero ni la rama de Google Colab. En Colab la primera celda clona `main` y muestra el commit; la siguiente instala dependencias. Necesito revisar que sus versiones estén disponibles para el Python del servicio.

No necesito claves API. Regenero salidas en `results/notebook/`, ignoradas por Git, sin reemplazar mi selección congelada en `docs/`. No presento el ajuste de los modelos como prueba de que superen la referencia; comparo sus errores.

He tomado como referencia el enfoque pedagógico de mi capstone anterior, con explicación, celdas y resultados. Utilizo asistencia de IA y revisaré personalmente la argumentación antes de defenderla.

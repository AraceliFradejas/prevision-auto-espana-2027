# Mis primeros resultados: auditoría y referencia estacional

**Araceli Fradejas Muñoz · 29 de noviembre de 2026**

Conservo aquí el estado de mi primera fase, anterior a seleccionar y evaluar modelos. Documento la fase posterior en [mi comparación de modelos](comparacion_modelos.md).

## Qué he comprobado

He construido un histórico mensual de enero de 2021 a octubre de 2026: 70 meses y siete categorías armonizadas, equivalentes a 490 registros mes–propulsión. No interpreto esos 490 registros como 490 observaciones temporales independientes.

He contrastado programáticamente el hash y la columna mensual de las 70 tablas nacionales con los PDF conservados. He comprobado que no faltan meses, no hay duplicados mes–categoría, los recuentos son enteros no negativos y las categorías suman el total publicado de cada mes.

En esta fase he revisado visualmente las tablas de febrero de 2021, octubre de 2024 y octubre de 2026. Dispongo además de una revisión visual previa de una muestra de ocho meses. No presento estas muestras como una revisión visual de las 70 tablas.

He detectado pequeñas diferencias entre la suma de documentos mensuales y el acumulado publicado en diciembre. Las conservo porque pueden reflejar revisiones entre publicaciones; no he confirmado su causa y no reparto un residuo para hacerlas desaparecer.

| Año | Suma mensual | Acumulado de diciembre | Diferencia |
|---|---:|---:|---:|
| 2021 | 859.496 | 859.477 | +19 |
| 2022 | 813.379 | 813.396 | −17 |
| 2023 | 949.474 | 949.359 | +115 |
| 2024 | 1.016.990 | 1.016.885 | +105 |
| 2025 | 1.148.581 | 1.148.650 | −69 |

## Cómo he evitado utilizar datos futuros

He evaluado enero–diciembre de 2024 desde octubre de 2023 y enero–diciembre de 2025 desde octubre de 2024. Así reproduzco los horizontes 3–14 que necesito para predecir 2027 desde octubre de 2026.

En la referencia estacional repito el último valor conocido del mismo mes del año. Para noviembre y diciembre de 2027 recurro a noviembre y diciembre de 2025, porque todavía no conozco los de 2026 en mi origen. No uso esos valores futuros aunque estén presentes en una tabla de backtesting.

He reservado enero–octubre de 2026 para una evaluación final parcial. Todavía no he calculado sus errores ni he utilizado esa reserva para seleccionar un modelo. Tampoco afirmo una simulación histórica con primeras publicaciones: trabajo con documentos descargados en noviembre de 2026.

## Qué he obtenido en desarrollo

He evaluado 24 meses por serie, procedentes de dos orígenes anuales. Presento MAE y RMSE en turismos por mes; calculo WAPE como suma de errores absolutos dividida por suma de valores observados.

| Referencia del mercado total | MAE | RMSE | WAPE |
|---|---:|---:|---:|
| Repito el último valor | 15.619,46 | 18.349,41 | 17,31 % |
| Repito la última estación de 12 meses | 10.720,08 | 12.998,92 | 11,88 % |

Al incorporar la estacionalidad reduzco el MAE del mercado total un 31,37 %. No interpreto el WAPE como un porcentaje de aciertos ni extrapolo estos errores a una garantía para 2027.

| Propulsión | MAE del último valor | MAE estacional |
|---|---:|---:|
| Gasolina | 6.351,46 | 3.861,79 |
| Diésel | 2.081,46 | 2.717,38 |
| BEV | 2.509,42 | 2.517,92 |
| PHEV y EREV | 2.890,96 | 3.049,33 |
| HEV | 6.761,42 | 8.875,79 |
| Gas | 1.161,42 | 1.543,38 |
| Hidrógeno | 1,08 | 0,92 |

Aunque mejoro el total, empeoro en cinco categorías. También observo que el escaso volumen de hidrógeno vuelve inestables los errores relativos: por eso analizo cada métrica en su contexto y no elijo un modelo únicamente por el total.

## Qué significa mi referencia para 2027

He generado un archivo con 12 meses de 2027 por categoría y total, y otro con los 14 pasos completos. Obtengo 1.207.681 turismos en la referencia anual del mercado total. Esta cifra resulta de repetir la última estación disponible, no de un modelo final de crecimiento o transición tecnológica.

No la presento como mi previsión definitiva ni como una estimación de pólizas vendidas. Todavía debo comparar modelos, explicar sus predicciones, evaluar la reserva, estudiar incertidumbre y desarrollar escenarios aseguradores con supuestos explícitos.

## Cómo continuaré

Compararé modelos que puedan recoger tendencia y cambios por propulsión. Fijaré mis candidatos y sus parámetros en desarrollo antes de evaluar la reserva. Añadiré análisis de errores, explicabilidad, incertidumbre y un diseño conceptual de ejecución, seguimiento y reentrenamiento.

Mantendré como limitaciones la longitud reducida del histórico, los cambios de categorías y versiones, la presencia de perturbaciones en los primeros años y la ausencia de ventas públicas mensuales observadas por aseguradora.

## Mis fuentes y mi código

Conservo las URL oficiales, páginas, fechas y hashes en [mi snapshot](snapshot_anfac.json), con las once categorías originales y su armonización a siete. Mantengo EREV separado en el origen y lo agrupo siempre con PHEV para evitar que los cambios de subtotales entre documentos alteren mi serie.

Implemento la auditoría y las referencias en [mi script](../src/prevision_auto.py), y compruebo los riesgos temporales mediante [mis pruebas](../tests/test_prevision_auto.py). Documento el uso de asistencia de IA para preparar código y documentación; revisaré las decisiones y los resultados para poder explicar y defender mi trabajo.

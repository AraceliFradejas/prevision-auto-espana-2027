# Cómo he comparado mis modelos y qué he aprendido

**Araceli Fradejas Muñoz · 29 de noviembre de 2026**

## Cómo he fijado la comparación

He comparado cuatro métodos por propulsión: último valor, referencia estacional de doce meses, regresión Ridge con calendario y suavizado exponencial con tendencia amortiguada y estacionalidad aditiva.

He registrado los candidatos y parámetros en Git antes de ejecutar la comparación (`02b5d52`). Después he seleccionado por categoría el menor MAE de los 24 meses de desarrollo de 2024 y 2025, y he guardado la selección antes de evaluar la reserva de 2026 (`ed8eed0`). No he cambiado mis modelos después de observar esa reserva.

En Ridge he utilizado tendencia lineal y dos armónicos anuales, con penalización fija de 10. He estandarizado las entradas utilizando exclusivamente el entrenamiento y he conservado un intercepto sin penalizar. En suavizado exponencial he utilizado un periodo de doce meses, inicialización estimada y tendencia aditiva amortiguada. He limitado a cero las predicciones negativas y he comprobado convergencia y valores finitos.

No he incorporado variables económicas futuras desconocidas. Conservo el detalle en [mis candidatos](candidatos_modelos_v1.json) y [mi selección congelada](seleccion_modelos_v1.json).

| Propulsión | Método seleccionado en desarrollo |
|---|---|
| Gasolina | Suavizado exponencial amortiguado |
| Diésel | Ridge con calendario |
| BEV | Ridge con calendario |
| PHEV y EREV | Ridge con calendario |
| HEV | Suavizado exponencial amortiguado |
| Gas | Suavizado exponencial amortiguado |
| Hidrógeno | Suavizado exponencial amortiguado |

## Qué he obtenido en la reserva

He evaluado enero–octubre de 2026 desde octubre de 2025. Son diez meses y horizontes 3–12: no dispongo todavía de los meses necesarios para evaluar los horizontes 13–14 en esta reserva.

| Sistema del mercado total | MAE mensual | RMSE mensual | WAPE |
|---|---:|---:|---:|
| Repito el último valor | 15.239,50 | 19.630,41 | 15,08 % |
| Repito la última estación | 6.095,20 | 7.295,65 | 6,03 % |
| Sumo mi selección por propulsión | 7.754,80 | 10.005,42 | 7,67 % |

No he superado la referencia estacional en el total de mercado de la reserva. No oculto ese resultado ni interpreto mis errores de desarrollo como una garantía de mejora.

| Propulsión | MAE de mi selección | MAE estacional |
|---|---:|---:|
| Gasolina | 4.136,46 | 5.274,30 |
| Diésel | 1.182,20 | 1.931,90 |
| BEV | 3.931,56 | 3.576,60 |
| PHEV y EREV | 4.426,58 | 3.223,40 |
| HEV | 5.382,32 | 7.441,50 |
| Gas | 1.855,60 | 1.158,80 |
| Hidrógeno | 0,36 | 0,30 |

He mejorado frente a la referencia estacional en gasolina, diésel y HEV, y he empeorado en las otras cuatro categorías. Si sumo los errores absolutos por categoría antes de agregarlos, reduzco esa pérdida un 7,48 %: la suma de MAE por categoría pasa de 22.606,80 a 20.915,08 turismos mensuales. Esta medida describe el desglose por propulsión y no es el MAE del total, porque en el total pueden compensarse errores de distinto signo.

Por tanto, distingo dos conclusiones: no he mejorado la precisión del total, pero sí he reducido el error absoluto agregado del desglose por propulsión. No presento ninguna de ellas como una garantía para 2027.

He observado sobreestimación de gasolina y gas en los diez meses de la reserva, y subestimación de PHEV–EREV en los diez meses. Estos patrones describen mis errores; no demuestran sus causas. En hidrógeno he observado volúmenes tan pequeños que doy prioridad a errores absolutos frente a porcentajes inestables.

## Cómo interpreto mis estimaciones de 2027

Después de la evaluación he reajustado los mismos modelos con datos hasta octubre de 2026, sin cambiar familias ni parámetros. He generado los catorce pasos hasta diciembre de 2027 y he separado los doce meses de 2027.

| Estimación anual de 2027 | Turismos, redondeados para presentar |
|---|---:|
| Mi referencia estacional | 1.207.681 |
| Mi selección por propulsión | 1.190.194 |

Mantengo las dos estimaciones como resultados comparables de esta versión. No identifico el segundo valor como una mejora demostrada ni como una estimación de pólizas. No he calculado intervalos evaluados y no interpreto la diferencia entre ambos como un intervalo de confianza.

![Comparo la reserva y las dos estimaciones de 2027](figures/comparacion_modelos.png)

## Cómo explico las predicciones

He descompuesto cada predicción de Ridge en intercepto, tendencia y cuatro contribuciones de calendario. En suavizado exponencial he separado nivel, tendencia amortiguada, estacionalidad y la corrección necesaria para evitar valores negativos. He comprobado que esas contribuciones reconstruyen las predicciones dentro de la tolerancia numérica.

Por ejemplo, para gasolina en enero de 2027 obtengo aproximadamente 12.007 turismos: parto de un nivel de 21.397, incorporo una contribución de tendencia de −270 y una contribución estacional de −9.120. Explico así el funcionamiento del modelo, sin atribuir causalidad a esos componentes.

Conservo el detalle numérico reproducible en `results/seleccion_v1/explicaciones_2027.json`. Utilizo las implementaciones documentadas de [Statsmodels](https://www.statsmodels.org/stable/generated/statsmodels.tsa.holtwinters.ExponentialSmoothing.html) y [NumPy](https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html), y registro mi entorno en `requirements-modelos.txt`.

## Qué me queda por resolver

He continuado esta fase con [bandas empíricas, escenarios de sensibilidad y sus limitaciones](incertidumbre_y_escenarios.md), y he documentado [mi diseño conceptual de seguimiento y reentrenamiento](operacion_conceptual.md). No he demostrado una cobertura probabilística futura ni validado ventas por aseguradora. No retocaré los candidatos para volver a presentar la misma reserva como una prueba independiente. Si desarrollo una versión posterior utilizando lo aprendido en 2026, declararé ese uso y necesitaré nuevos datos para una evaluación independiente.

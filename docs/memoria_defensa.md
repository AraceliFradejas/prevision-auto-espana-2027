# Previsión de matriculaciones de turismos en España para 2027

Araceli Fradejas Muñoz

Máster de Data Science con IA de BIG school

## Resumen

He desarrollado este proyecto para estudiar cómo podría evolucionar la matriculación de turismos nuevos en España durante 2027 y qué utilidad tendría esa información para el seguro de Autos. He trabajado con 70 meses de datos públicos de ANFAC, de enero de 2021 a octubre de 2026, agrupados en siete tecnologías de propulsión.

He comparado dos referencias sencillas con una regresión Ridge y un modelo de suavizado exponencial. Para elegir el método de cada propulsión he utilizado los periodos de desarrollo de 2024 y 2025. Después he evaluado esa elección en enero–octubre de 2026, un periodo separado que no he utilizado para cambiar los modelos.

El resultado tiene dos lecturas que son relevantes para la planificación:

- **Volumen total:** mi selección obtiene un WAPE del 7,67 %, frente al 6,03 % de la referencia estacional. Para esta tarea, la referencia sencilla funciona mejor.
- **Distribución por propulsión:** mi selección reduce un 7,48 % la suma de errores absolutos. El desglose mejora aunque el total no lo haga.

A partir de estos resultados he preparado la previsión de 2027, ejemplos de cálculo, bandas orientativas y escenarios de oportunidad aseguradora. La previsión suma aproximadamente 1.190.194 turismos. Los escenarios permiten explorar cómo se repartiría un volumen bajo determinados supuestos; no son una predicción de pólizas vendidas por compañía.

El repositorio incluye el código, el notebook y los registros numéricos necesarios para seguir el análisis desde la fuente hasta el resultado.

## Motivación y trayectoria profesional

Después de más de 27 años en Línea Directa, quería dedicar este TFM a un problema cercano a mi trayectoria. Empecé vendiendo pólizas y he llegado a liderar proyectos estratégicos relacionados con negocio, transformación digital y experiencia de cliente. Esa evolución me ha permitido conocer tanto la actividad comercial como el trabajo necesario para convertir una idea en un proyecto.

Mi punto de partida ha sido una pregunta sencilla: si cambia el número de coches nuevos y también cambia el tipo de vehículo que se compra, ¿cómo podría utilizar esa información para preparar la actividad del seguro de Autos? Conocer el total ayuda a dimensionar un mercado, pero saber cuánto corresponde a eléctricos, híbridos o combustión aporta otra perspectiva.

He querido trabajar esa pregunta con las herramientas del máster y con información que cualquiera pueda consultar. Mi experiencia aporta el contexto del problema; los datos proceden exclusivamente de fuentes públicas. El proyecto es académico y personal, sin promoción ni validación de Línea Directa.

## Objetivo y alcance del estudio

Mi objetivo ha sido estimar las matriculaciones mensuales de 2027 por propulsión y valorar el resultado desde una perspectiva comercial. Para ello he organizado el trabajo en tres partes:

- Preparar un histórico mensual comparable.
- Comparar modelos y obtener una previsión por propulsión.
- Aplicar supuestos de negocio para explorar oportunidades aseguradoras.

La variable que predigo es el número de turismos matriculados cada mes. Una matriculación puede representar una oportunidad para el sector, pero no equivale automáticamente a una póliza de una compañía concreta. Para estimar esas ventas necesitaría contratos observados, conversiones y un histórico comparable que no he encontrado en las fuentes públicas utilizadas.

Esta diferencia determina el alcance del proyecto. Puedo medir el error en vehículos y estudiar cómo cambia una simulación; no puedo calcular ingresos, rentabilidad o ahorro real de una campaña sin información adicional. Por eso he separado la previsión estadística de los escenarios comerciales.

Desde mi trayectoria, utilizaría el análisis como punto de partida para revisar el calendario de actividad y la evolución del mercado por propulsión. Su aplicación a una campaña concreta requeriría comprobar después la relación con la demanda que esa campaña atiende.

## Fuentes de información

He utilizado las tablas nacionales de turismos por fuente de energía publicadas por ANFAC. Los informes indican que IEA elabora los datos a partir de información de DGT. He elegido la tabla de turismos porque el total de vehículos también puede incluir comerciales, industriales, autobuses y otros segmentos que no forman parte de este estudio.

Para poder volver a cada cifra he guardado el enlace al PDF, la fecha de consulta, la página de la tabla y un hash SHA-256. Este último funciona como una huella del archivo: permite detectar que una descarga ha cambiado, aunque no certifica por sí solo la calidad o la vigencia de su contenido.

He contrastado mediante código las cifras de los 70 PDF conservados: mes, año, presencia de las categorías y suma del total mensual. La revisión visual se ha realizado sobre una muestra de tablas. Esta combinación me permite documentar los controles ejecutados sin confundirlos con una lectura manual completa de los 70 informes.

Para los escenarios aseguradores he utilizado dos referencias de 2024: una tabla de grupos de Autos incluida en un folleto público de GCO que cita ICEA y una publicación corporativa de Línea Directa sobre el segmento electrificado. Son referencias históricas. La tabla primaria completa de grupos de 2025 sigue pendiente y, por tanto, la de 2024 no se presenta como un ranking vigente.

Las decisiones de implementación se apoyan en la documentación oficial de las bibliotecas y en bibliografía de previsión. Los materiales del campus han servido como apoyo de estudio y permanecen fuera del repositorio público.

## Unidad de análisis y preparación de los datos

He preparado una fila por mes y propulsión, con el periodo, la categoría y el número de matriculaciones. Junto a esos datos he conservado la URL, la página y el hash del documento de origen. Estos campos sirven para revisar la procedencia; no entran como variables en los modelos.

Una de las primeras decisiones ha sido conseguir que las categorías signifiquen lo mismo a lo largo de toda la serie. Los informes contienen once categorías originales y el tratamiento de EREV cambia entre publicaciones. Para evitar saltos debidos únicamente a la presentación del informe, he sumado las categorías originales en siete grupos estables:

| Categoría armonizada | Categorías que sumo desde el origen |
|---|---|
| Gasolina | Gasolina |
| Diésel | Diésel |
| BEV | Eléctrico puro |
| PHEV y EREV | Enchufable gasolina, enchufable diésel y EREV |
| HEV | Híbrido no enchufable gasolina y diésel |
| Gas | GLP y GNC o GNL |
| Hidrógeno | Hidrógeno |

He mantenido EREV junto a PHEV y he conservado los recuentos de origen. Así puedo revisar una agrupación sin perder el dato publicado.

Por ejemplo, en octubre de 2026 la preparación queda de esta forma:

- **PHEV–EREV:** 13.902 + 420 + 297 = 14.619 turismos.
- **HEV:** 39.931 + 3.383 = 43.314 turismos.
- **Total:** gasolina 17.131, diésel 2.602, BEV 16.425, PHEV–EREV 14.619, HEV 43.314, gas 4.396 e hidrógeno 0. La suma es 98.487 y coincide con el informe mensual.

No he encontrado meses ausentes ni he necesitado imputar valores. También he conservado los picos de las series: una subida o una caída puede describir el mercado y no es, por sí sola, un error que deba eliminarse. Si una categoría faltase o una suma no cuadrase, el proceso se detendría para revisar la fuente.

Sí aparecen pequeñas diferencias entre la suma de los informes mensuales y algunos acumulados de diciembre. En 2025, por ejemplo, los meses suman 1.148.581 vehículos y el acumulado publicado indica 1.148.650: hay una diferencia de −69. He conservado ambos valores, en lugar de repartir esa diferencia entre los meses sin una causa verificada.

## Análisis exploratorio de las series

He comenzado por representar las siete series para conocer su evolución antes de ajustar modelos. El mes tiene un orden temporal y la propulsión es una categoría nominal; no he convertido las tecnologías en una escala numérica que sugiera distancias entre ellas.

![Evolución mensual de las matriculaciones por propulsión](figures/historico_memoria.png)

El gráfico muestra que la composición del mercado cambia. Los híbridos no enchufables ganan volumen, el diésel pierde peso y BEV y PHEV–EREV crecen respecto al inicio del periodo. Esta observación me llevó a comparar modelos por propulsión: trabajar solo con el total ocultaría parte de esa evolución.

También he tenido en cuenta que estacionalidad y estacionariedad son conceptos distintos. La primera describe patrones que se repiten, por ejemplo cada doce meses; la segunda se refiere a propiedades que se mantienen en el tiempo bajo determinados supuestos. En este trabajo no he realizado una prueba ADF ni he demostrado estacionariedad.

El histórico contiene 490 registros, pero corresponde a 70 meses compartidos por las siete series. Esa es la cantidad de periodos disponible para aprender y evaluar. El corte está en octubre de 2026; los meses posteriores todavía no observados no se han completado con estimaciones dentro del histórico.

La exploración describe cambios y asociaciones temporales. Para explicar sus causas harían falta variables y evidencia adicional; para valorar la capacidad predictiva he utilizado los cortes temporales del apartado siguiente.

## Diseño del proceso

He dividido el análisis en fases para poder revisar de dónde sale cada resultado. Si cambia una previsión, necesito saber si el motivo está en la fuente, en la preparación, en el modelo o en un supuesto de negocio.

- **Auditoría:** preparación y contraste de las cifras públicas.
- **Comparación:** ajuste de los candidatos y evaluación en desarrollo.
- **Reserva:** evaluación posterior de la selección ya fijada.
- **Interpretación:** reconstrucción de los cálculos y bandas orientativas.
- **Escenarios:** aplicación de hipótesis comerciales sobre la previsión.

![Fases del análisis: preparación, validación, previsión y escenarios](diagramas/01_flujo_completo.png)

Cada fase tiene su módulo. `src/prevision_auto.py` prepara los datos y las referencias; `src/comparar_modelos.py` compara candidatos y `src/evaluar_seleccion.py` evalúa la elección guardada. Las bandas, los escenarios y los ejemplos numéricos se generan con `src/incertidumbre.py`, `src/escenarios_aseguradores.py` y `src/preparar_defensa.py`.

Esta organización permite ampliar el estudio sin sustituir sus resultados anteriores. Los seis diagramas principales están en `docs/diagramas/` y `docs/flujos_mermaid.md`; el seguimiento mensual es una propuesta de evolución, no un servicio desplegado.

## Entrenamiento, desarrollo y reserva temporal

He utilizado validación temporal porque quiero reproducir una situación de previsión: aprender con el pasado y estimar meses que todavía no se conocen. Una partición aleatoria mezclaría ambos momentos y podría dar una impresión demasiado favorable del modelo.

Para comparar candidatos he preparado dos cortes de desarrollo:

- Con datos hasta octubre de 2023, evaluación de enero a diciembre de 2024.
- Con datos hasta octubre de 2024, evaluación de enero a diciembre de 2025.

De esta forma dispongo de 24 meses de evaluación por serie, procedentes de dos orígenes. Para cada ajuste calculo medias, desviaciones, coeficientes y estados utilizando únicamente los datos anteriores al corte.

![Separación cronológica del entrenamiento, desarrollo y reserva](diagramas/02_validacion_temporal.png)

El horizonte también importa. Desde octubre de 2026, noviembre es el paso uno y diciembre el dos; enero de 2027 es el tres y diciembre de 2027 el catorce. He reproducido esa distancia en desarrollo para comparar una tarea equivalente a la previsión final.

Una vez elegido el método de cada propulsión, he guardado la selección y las huellas del protocolo, los datos y los candidatos. Después he evaluado enero–octubre de 2026 desde octubre de 2025. Esta reserva permite revisar diez meses y horizontes tres a doce; los horizontes trece y catorce todavía no tienen observaciones recientes con las que contrastarse.

Las pruebas comprueban que alterar los datos posteriores al origen no modifica el escalado ni las predicciones. También impiden evaluar una selección con un conjunto de datos incompatible.

Hay una limitación en esta simulación histórica: los documentos se descargaron en noviembre de 2026. Aunque el código corta las observaciones por fecha, no dispongo de un archivo completo de las primeras publicaciones que permita reconstruir todas las revisiones conocidas en cada momento.

## Modelos de referencia

Antes de utilizar modelos ajustados he preparado dos referencias. Me interesaba saber cuánto aporta la complejidad frente a una regla que pueda explicarse de forma inmediata.

La primera repite el último valor conocido para todos los meses futuros. La segunda, o referencia estacional, repite el último valor disponible del mismo mes del año. Por ejemplo, para enero de 2027 utiliza enero de 2026.

El segundo caso exige cuidado cuando la previsión supera doce meses. Desde octubre de 2026 todavía no conozco noviembre de ese año, de modo que noviembre de 2027 debe tomar noviembre de 2025. He programado el retroceso de doce en doce meses hasta encontrar una observación disponible; diciembre sigue la misma regla.

En desarrollo, la referencia estacional reduce el MAE del mercado total de 15.619,46 a 10.720,08 vehículos mensuales, un 31,37 %. Sin embargo, funciona peor que repetir el último valor en cinco categorías. Este resultado me llevó a estudiar modelos con tendencia y a conservar las referencias durante toda la comparación.

## Regresión Ridge con variables de calendario

He elegido Ridge para combinar una evolución gradual con un patrón anual y poder explicar después el peso de cada entrada. Con un histórico corto, una estructura de pocas variables resulta más fácil de revisar que un modelo con muchos parámetros.

Las cinco entradas se calculan a partir del calendario:

- **Tendencia:** años transcurridos desde enero de 2021.
- **Primer armónico anual:** seno y coseno de un ciclo de doce meses.
- **Segundo armónico anual:** otro seno y coseno que permiten una forma estacional más flexible.

El seno y el coseno representan un calendario circular: diciembre y enero quedan próximos, en lugar de aparecer como extremos de una escala del uno al doce. Para enero de 2027 han pasado 72 meses, por lo que la tendencia vale seis; ambos senos valen cero y los cosenos uno.

He utilizado estas entradas porque sus valores futuros son conocidos. Incorporar renta, precios o ayudas exigiría disponer también de sus valores futuros o plantear escenarios.

Antes del ajuste estandarizo las variables:

- Resto la media calculada en entrenamiento.
- Divido por la desviación típica de ese mismo entrenamiento, con divisor n.
- Guardo ambos parámetros y los reutilizo para transformar los meses futuros.

El objetivo es trabajar con escalas comparables. La estandarización no convierte los datos en normales ni elimina los valores extremos. En BEV, por ejemplo, la entrada de tendencia tiene media 2,875 y desviación 1,683766 al entrenar hasta octubre de 2026. Para enero de 2027, su valor estandarizado es aproximadamente 1,855958.

Ridge minimiza la suma de errores cuadrados y añade una penalización L2 sobre los coeficientes. He fijado su intensidad en diez antes de comparar los modelos. Este valor limita el tamaño de los coeficientes, pero no lo he presentado como un óptimo obtenido mediante una búsqueda de hiperparámetros.

En la implementación centro las entradas y la salida, dejo el intercepto sin penalizar y resuelvo el sistema con `numpy.linalg.solve`. El intercepto corresponde a la media del objetivo en entrenamiento. Así puedo reconstruir la predicción sumando sus contribuciones.

Para BEV en enero de 2027, el cálculo es:

- Intercepto: 5.455,442857.
- Tendencia: 5.249,630421.
- Primer seno y coseno: 3,719975 y −160,082693.
- Segundo seno y coseno: 10,265526 y −452,399225.
- Resultado: **10.106,576862 turismos**.

El anexo numérico conserva las cinco entradas originales, sus medias, desviaciones y contribuciones. He mantenido los decimales durante las operaciones y he redondeado al comunicar el resultado, después de sumar las categorías. Las predicciones negativas se limitarían a cero, dejando registrada la corrección.

Estas contribuciones explican el funcionamiento del modelo. El signo de un coeficiente depende de la escala, las demás entradas y el periodo de ajuste; no demuestra una causa de compra.

## Suavizado exponencial con tendencia amortiguada

He comparado Ridge con un modelo que actualiza el estado de la serie a partir del histórico. El suavizado exponencial permite separar tres componentes:

- **Nivel:** posición actual de la serie.
- **Tendencia:** evolución de ese nivel.
- **Estacionalidad:** variación periódica asociada a cada mes.

He utilizado la implementación de Statsmodels, con componentes aditivos, periodo estacional de doce meses, inicialización estimada y tendencia amortiguada. La amortiguación reduce la contribución de la tendencia a medida que se aleja la previsión. Me interesaba esta característica porque el proyecto necesita llegar hasta catorce pasos.

Para estabilizar la escala numérica divido la serie por su media de entrenamiento, o por uno si la media es menor. Después de predecir recupero las unidades de vehículos. Statsmodels estima los parámetros de suavizado y los estados iniciales con los datos del ajuste; el proceso rechaza resultados no finitos o sin convergencia.

La predicción suma el nivel final, la tendencia amortiguada acumulada hasta el horizonte elegido y la estacionalidad del mes. Por ejemplo, para gasolina en enero de 2027, horizonte tres:

- Nivel: 21.396,932373.
- Contribución de tendencia amortiguada: −270,452727.
- Contribución estacional: −9.119,660514.
- Resultado: **12.006,819132 turismos**.

La suma reproduce la salida de la biblioteca dentro de la tolerancia numérica. He utilizado la documentación de Statsmodels y bibliografía de previsión para justificar esta configuración, a partir de los conceptos de nivel, tendencia y estacionalidad trabajados en el máster.

![Cálculo de las predicciones con Ridge y suavizado exponencial](diagramas/03_calculo_prediccion.png)

## Comparación y selección de modelos

He comparado los cuatro métodos para cada una de las siete series: 28 combinaciones evaluadas desde los dos cortes de desarrollo. Las referencias aplican sus reglas y los modelos ajustados aprenden solo con observaciones anteriores a cada corte.

Para seleccionar he utilizado el menor MAE en los 24 meses de desarrollo de cada propulsión. Elegí esta métrica porque expresa la desviación en vehículos, una unidad fácil de relacionar con la planificación. También he guardado RMSE, WAPE y sesgo para revisar el resultado desde otras perspectivas.

La selección ha sido suavizado amortiguado para gasolina, HEV, gas e hidrógeno, y Ridge para diésel, BEV y PHEV–EREV. Los candidatos quedaron fijados en el commit 02b5d52 y la elección se guardó antes de evaluar la reserva, en ed8eed0. El registro `docs/seleccion_modelos_v1.json` conserva las huellas correspondientes.

He permitido que cada tecnología tenga su propio método porque sus series evolucionan de forma diferente. Después he sumado sus previsiones para obtener el total. Como se verá en los resultados, elegir bien por categoría no garantiza el menor error agregado: unos errores pueden compensar otros.

El número de cortes es reducido y una diferencia pequeña de MAE puede ser inestable. Esta primera comparación se limita a las cuatro alternativas descritas; SARIMA, Prophet, bosques, boosting o redes neuronales quedarían para una ampliación con su propio protocolo.

## Métricas de evaluación

He evaluado el error con cuatro medidas complementarias:

- **MAE:** desviación absoluta media, en vehículos. Sumo los errores en valor absoluto y divido por el número de meses.
- **RMSE:** raíz de la media de errores cuadrados. Da más peso a las desviaciones grandes y vuelve a expresarse en vehículos.
- **WAPE:** suma de errores absolutos dividida entre el volumen observado, multiplicada por cien.
- **Sesgo:** media de los errores con signo. Permite ver si la previsión tiende a quedar por encima o por debajo de lo observado.

He definido el error como predicción menos observado. Por tanto, un valor positivo indica sobreestimación y uno negativo, subestimación. En MAE y WAPE utilizo valores absolutos para que un exceso no compense una falta.

<!-- equation:mae -->
<!-- equation:rmse -->
<!-- equation:wape -->

Para reconstruir el resultado del total en los diez meses de reserva parto de 77.548,041763 unidades de error absoluto y de 1.010.545 matriculaciones observadas:

- **MAE:** 77.548,041763 / 10 = 7.754,804176 vehículos por mes.
- **WAPE:** 77.548,041763 / 1.010.545 × 100 = 7,673883 %.
- **RMSE:** la suma de errores cuadrados es 1.001.084.294,294691. Al dividir entre diez y tomar la raíz obtengo 10.005,420003.

El sesgo medio es −5.172,915673 vehículos mensuales. En conjunto, la selección subestima el total durante la reserva, aunque no todos los meses tengan que mostrar el mismo signo. Los diez errores individuales figuran en el anexo.

Un WAPE del 7,67 % relaciona error y volumen; no equivale a una exactitud del 92,33 % de clasificación. Si el volumen observado fuese cero, el cociente quedaría sin definir.

## Resultados del total y del desglose por propulsión

La comparación de la reserva muestra que la referencia estacional resulta más precisa para el total. Mi selección obtiene un MAE de 7.754,80 vehículos mensuales, frente a 6.095,20 de esa referencia.

![Matriculaciones observadas y predicciones en la reserva temporal](figures/reserva_memoria.png)

La lectura cambia al revisar cada propulsión antes de agregar sus errores. La referencia acumula 226.068 unidades de error absoluto y mi selección, 209.150,76. La reducción es de aproximadamente 16.917,24 unidades, un 7,48 %.

Para entender por qué ambos resultados pueden darse a la vez, basta un ejemplo: si sobreestimo gasolina en diez vehículos y subestimo BEV en diez, el error del total es cero. Sin embargo, el reparto acumula veinte unidades de error. Al sumar categorías se compensan desviaciones que siguen siendo relevantes para quien planifica por tecnología.

Esta ha sido una conclusión central del trabajo. Para dimensionar el mercado total, la referencia sencilla es preferible en la reserva; para preparar un desglose por propulsión, mi selección aporta una mejora. He conservado ambas lecturas porque responden a necesidades diferentes. Esa mejora en unidades de error todavía no representa ventas adicionales ni ahorro económico de una campaña.

## Interpretación de las predicciones

He elegido modelos cuyos cálculos pueda seguir hasta el resultado. En Ridge puedo descomponer una predicción en intercepto y contribuciones de las entradas; en el suavizado, en nivel, tendencia y estacionalidad. Es una forma de explicabilidad intrínseca: la explicación sale de la propia estructura del modelo.

Para resumir 2027 he calculado la media del valor absoluto de cada contribución en sus doce meses, excluyendo intercepto o nivel y la corrección de no negatividad. Dos ejemplos ayudan a interpretar la diferencia entre series:

- **BEV:** domina la tendencia, con una contribución absoluta media aproximada de 6.019,58 turismos.
- **Gasolina:** domina la estacionalidad, con 5.625,79 turismos.

El anexo recoge las siete series. Estas cifras indican qué componentes tienen más presencia en el cálculo; no miden cuánto empeoraría el modelo al retirar una variable ni permiten comparar coeficientes de distintas escalas como si fueran equivalentes.

No he utilizado SHAP, LIME ni PDP. La descomposición permite explicar por qué el modelo da una cifra mayor en un mes, pero no atribuir ese cambio a una causa comercial o al comportamiento de un cliente.

## Bandas empíricas e incertidumbre

Una cifra puntual puede resultar demasiado cerrada para planificar. Por eso he añadido bandas orientativas construidas con los errores de desarrollo de la selección fijada.

El procedimiento es:

- Ordenar los 24 errores absolutos de menor a mayor.
- Calcular (n + 1) × 0,90: con n = 24, el resultado es 22,5.
- Redondear hacia arriba y tomar el error de la posición 23 como radio.
- Restar y sumar ese radio a la previsión, limitando el extremo inferior a cero.

![Evaluación del error y construcción de las bandas empíricas](diagramas/04_metricas_y_bandas.png)

He calculado una banda propia para el total a partir de sus errores agregados. Sumar las bandas de cada propulsión no produciría automáticamente una banda conjunta válida, y sumar extremos mensuales tampoco daría un intervalo anual.

La construcción se relaciona con cuantiles y estadísticos de orden. Su alcance en este proyecto es orientativo: he utilizado el mismo desarrollo para seleccionar modelos y obtener radios, existe dependencia temporal y las distribuciones pueden cambiar. Además, solo hay dos errores por horizonte, por lo que los he agrupado en lugar de intentar una calibración fiable con dos valores.

En el diagnóstico de 2026, el total queda dentro de la banda en nueve de diez meses y BEV en siete de diez. Ya conocía los errores puntuales de esa reserva cuando diseñé este diagnóstico, aunque no los utilicé para ajustar el radio. Por ese motivo, la cobertura observada es descriptiva y no una nueva validación independiente ni una garantía futura del 90 %.

## Escenarios de oportunidad aseguradora

Después de obtener las matriculaciones me interesaba acercar el resultado al problema de negocio. He preparado una simulación que combina volumen previsto, alcance y pesos históricos de grupos aseguradores.

La simulación utiliza dos bases: 1.207.681 turismos de la referencia estacional y aproximadamente 1.190.194 de mi selección por propulsión. Son dos estimaciones, no los extremos de un intervalo de confianza.

Los pesos proceden de una referencia pública de primas de Autos de 2024: MAPFRE 18,7 %, Grupo Mutua Madrileña 17,8 %, Allianz 12,4 %, Generali 8,9 % y Grupo AXA 7,7 %. Los he utilizado como hipótesis de reparto uniforme, porque no dispongo de contratos mensuales, conversiones y distribución por propulsión suficientes para predecir ventas de cada compañía.

Los porcentajes redondeados suman 65,5 %, aunque la tabla publicada indica 65,4 %. He mantenido la diferencia y un resto del 34,5 % con los pesos empleados. Normalizar solo los cinco grupos al cien por cien eliminaría al resto del mercado.

He planteado alcances ilustrativos del 50 %, 75 % y 100 %. Por ejemplo, para MAPFRE, con un alcance del 75 %:

- Previsión total: 1.190.194,474861 turismos.
- Alcance supuesto: 0,75.
- Peso histórico: 0,187.
- Oportunidad ponderada: 1.190.194,474861 × 0,75 × 0,187 = 166.924,775099; redondeada, **166.925 unidades**.

![Conversión de matriculaciones previstas en escenarios de oportunidad aseguradora](diagramas/05_escenarios_seguros.png)

He incluido Línea Directa como referencia adicional por mi trayectoria y la he tratado por separado. Su publicación de 2024 menciona aproximadamente un 8 % de nuevas matriculaciones del segmento eléctrico e híbrido enchufable. Al aplicarlo como hipótesis sobre BEV más PHEV–EREV, sumo aproximadamente 288.804,10 turismos; con alcance 0,75 y peso 0,08, el resultado es 17.328,25 oportunidades hipotéticas.

Esta referencia corporativa también menciona coches y motos, por lo que su denominador no coincide exactamente con mis categorías de turismos. Además, Línea Directa ya forma parte del mercado distribuido entre grupos y resto: sumar otra vez su escenario produciría doble cómputo.

El resultado de este apartado sirve para estudiar supuestos. No son conversiones observadas ni ventas futuras validadas; la utilidad está en ver cuánto cambia una oportunidad al modificar el volumen o el alcance.

## Propuesta de actualización y seguimiento

Como evolución del proyecto, plantearía una actualización mensual después de cada publicación de ANFAC. El primer paso sería validar la nueva tabla y guardar su versión; después actualizaría los datos, el origen de la previsión y sus horizontes.

Reajustaría las familias ya seleccionadas y seguiría errores, sesgo y resultados por propulsión frente a la referencia estacional. También revisaría meses ausentes, nuevas categorías, cambios de definición y problemas de convergencia. Una variación en los datos puede detectarse antes de conocer si ha empeorado la predicción; por eso separaría ambos controles.

![Propuesta de actualización y seguimiento del modelo](diagramas/06_seguimiento_conceptual.png)

Conservaría datos, parámetros, código y entorno de cada ejecución para recuperar una versión anterior. Los umbrales de alerta se definirían según el uso comercial y antes de ponerlos en marcha. Si cambiase las familias o las variables utilizando los errores de 2026, necesitaría nuevos periodos para evaluar esa elección.

Este seguimiento es una propuesta conceptual. La entrega actual reproduce el análisis mediante scripts y notebook; no incluye una API ni un servicio productivo.

## Relación con los conceptos del máster

| Concepto | Aplicación en el estudio |
|---|---|
| EDA y preparación de datos | Defino el grano mensual, reviso ausencias y duplicados y conservo picos reales |
| Agregaciones y trazabilidad | Sumo categorías sin duplicar subtotales y guardo el origen de cada cifra |
| Estadística descriptiva | Distingo media, dispersión, cuantiles, sesgo y error absoluto |
| Estandarización | Ajusto medias y desviaciones solo en entrenamiento sin afirmar normalidad |
| Regresión múltiple y Ridge | Explico entradas, coeficientes, intercepto y penalización L2 |
| Series temporales | Distingo tendencia, estación, origen, horizonte y dependencia temporal |
| Validación y sobreajuste | Separo desarrollo de reserva y no elijo modelos con resultados del test |
| Explicabilidad | Reconstruyo contribuciones locales sin atribuir causalidad ni llamarlas SHAP |
| Métricas y negocio | Traduzco errores a unidades de planificación sin inventar rentabilidad |
| Visualización y narrativa | Identifico fuentes, unidades, periodos, observaciones e hipótesis |

Los conceptos del máster me han servido para ordenar el problema y revisar los resultados. La configuración concreta de los armónicos, el suavizado y las bandas corresponde a las decisiones de este trabajo, apoyadas en el código y en las referencias citadas.

## Conclusiones y limitaciones

El proyecto me ha permitido recorrer un análisis de previsión completo: preparar datos públicos, comparar alternativas, evaluar una selección en meses posteriores y explicar sus resultados con cálculos reproducibles.

La conclusión que considero más útil es que mejorar el reparto por propulsión y mejorar el total son tareas diferentes. En la reserva, mi selección reduce el error del desglose, mientras que la referencia estacional conserva ventaja en el total. Para un uso comercial, empezaría por decidir cuál de esas dos necesidades quiero atender.

El trabajo también tiene límites que condicionan su aplicación:

- **Histórico y evaluación:** dispongo de 70 meses y dos cortes de desarrollo. Los documentos históricos se descargaron en 2026 y no permiten reconstruir todas las revisiones de primeras publicaciones.
- **Incertidumbre:** las bandas son orientativas y la cobertura de 2026 es descriptiva. No garantizan la precisión de 2027.
- **Escenarios aseguradores:** empleo referencias de 2024 y supuestos de alcance, sin contratos observados ni una tabla primaria completa de 2025 confirmada.
- **Aplicación:** no he medido ventas, ingresos o rentabilidad reales ni desplegado un servicio productivo. La revisión visual de los informes se ha realizado sobre una muestra.

Como siguiente paso ampliaría los cortes de evaluación y estudiaría la estabilidad de la selección con nuevas observaciones. También podría probar calendario laboral y una búsqueda acotada de parámetros, siempre antes de utilizar una nueva reserva.

He preparado el código y la documentación con asistencia de IA, identificada en la entrega. Mi revisión personal de autora y la preparación audiovisual siguen pendientes. Los cálculos de esta memoria proceden de los modelos numéricos descritos, no de una previsión redactada por un LLM.

## Reproducción del análisis

He utilizado Python para reunir preparación, ajuste y evaluación en un mismo recorrido. Ridge está implementado con NumPy y el suavizado utiliza Statsmodels. Las entradas, los parámetros y las salidas quedan disponibles para reconstruir los ejemplos de la memoria.

He organizado el notebook para seguir el mismo orden: tabla pública, preparación, modelos, evaluación y previsión. Así puedo revisar cada paso y utilizarlo también como apoyo para explicar el trabajo.

Colab permite recorrerlo desde un navegador y comprobar su portabilidad; la ejecución local conserva el entorno utilizado como referencia. Las diferencias entre plataformas se contrastan con tolerancias documentadas.

Desde el repositorio ejecuto la auditoría, la comparación de desarrollo y la evaluación congelada en ese orden. Después genero bandas, escenarios y ejemplos de defensa. He fijado el entorno de modelos en `requirements-modelos.txt`; el núcleo de auditoría y referencias utiliza la biblioteca estándar de Python.

```bash
python src/prevision_auto.py
python src/comparar_modelos.py
python src/evaluar_seleccion.py
python src/incertidumbre.py
python src/escenarios_aseguradores.py
python src/preparar_defensa.py
python -m unittest discover -s tests -v
```

Consulto `docs/snapshot_anfac.json` para las cifras originales y su procedencia, `docs/ejemplos_defensa.json` para los ejemplos numéricos de esta memoria y los archivos `docs/resultados_modelos_v1.json` y `docs/resultados_bandas_escenarios_v1.json` para resultados versionados. Los CSV detallados se regeneran en `results/`.

Me apoyo en ANFAC para las observaciones; en los documentos públicos de GCO y Línea Directa para los supuestos históricos; en la documentación de NumPy y Statsmodels para la implementación; y en Forecasting Principles and Practice para la interpretación del suavizado.

Los conceptos de EDA, regresión, series temporales, métricas y explicabilidad se relacionan con los bloques estudiados del máster. No incorporo material docente restringido al repositorio.


<!-- pagebreak -->

## Comprobación técnica y evidencias de Colab

El 5 de diciembre de 2026 he completado el notebook de 11 celdas en una instalación limpia local y en Google Colab, con 14 pruebas sin fallos. Regenero comparación, reserva, previsión, bandas y escenarios. Conservo el código comprobado en el commit d51b4f8 y el registro en docs/validacion_tecnica_final.json.

No presento esta comprobación como una nueva evaluación estadística.

Mi entorno local utiliza Python 3.12.16; el remoto utiliza Python 3.13.18. En ambos cargo NumPy 2.5.5 y pandas 3.1.1. He resuelto una discrepancia inicial entre bibliotecas cargadas e instaladas reiniciando la sesión de Colab; el cuaderno detecta esa situación y detiene la ejecución para evitar una mezcla silenciosa.

![Entorno de Colab: revisión de código y versiones tras el reinicio, 5 de diciembre de 2026.](evidencias/cierre_tecnico_2026_12_05/02_entorno_versiones_colab.png)

La ejecución parte del snapshot público versionado y auditado previamente; en este cierre no he repetido la descarga ni la revisión visual de todos los PDF. Las capturas conservan la salida original de esa ejecución.

<!-- pagebreak -->
### Métricas de la reserva temporal

En Colab reconstruyo las métricas desde observaciones y predicciones. La selección obtiene MAE aproximado de 7.754,80 turismos por mes y WAPE de 7,67 %. Mantengo la referencia estacional de 6,03 % y no presento la reproducción como una mejora del total.

![Cálculo de MAE y WAPE en Colab a partir de las observaciones y predicciones de la reserva.](evidencias/cierre_tecnico_2026_12_05/03_metricas_reserva_colab.png)

He obtenido pequeñas diferencias de coma flotante entre plataformas. En el bloque de métricas de reserva, la diferencia absoluta máxima es 0,007703. Registro el valor completo en el informe y uso tolerancias declaradas; no modifico los resultados de referencia para hacerlos coincidir.

<!-- pagebreak -->
### Previsión de los doce meses de 2027

Regenero las doce filas mensuales por propulsión y el total anual. En local obtengo 1.190.194,474861 turismos y en Colab 1.190.194,474166. Ambas ejecuciones producen 1.190.194 al redondear a unidades. Las cifras son estimaciones, no observaciones de 2027 ni pólizas vendidas.

![Previsión mensual de 2027 por propulsión y total anual redondeado, obtenidos en Colab.](evidencias/cierre_tecnico_2026_12_05/04_prevision_2027_colab.png)

La mayor diferencia mensual observada es 0,000352 turismos y la mayor diferencia entre agregados anuales por serie es 0,001109. Conservo la misma selección por propulsión en ambos entornos.

<!-- pagebreak -->
### Compatibilidad de resultados y alcance de la comprobación

Mi verificador regenera las cinco fases, ejecuta las 14 pruebas y compara valores con los archivos documentados. Declaro tolerancias absolutas de 0,1 en recuentos y métricas en turismos y 0,000001 en WAPE y cobertura. En Colab la mayor diferencia del diagnóstico de bandas es 0,047532, dentro de la tolerancia de recuentos.

No sumo diferencias de unidades distintas para construir un indicador de calidad.

![Informe de reproducción en Colab: celda 11 completada, selección idéntica, 14 pruebas y diferencias por bloque.](evidencias/cierre_tecnico_2026_12_05/06_celda_final_reproduccion_colab.png)

Con estas comprobaciones he cerrado la reproducción técnica de la versión base. Los resultados mantienen el alcance descrito en la evaluación y en las limitaciones. La revisión personal, los materiales audiovisuales y el envío al campus siguen pendientes.


<!-- pagebreak -->
## Ampliación: sensibilidad económica posterior al 29N

He añadido esta ampliación el 5 de diciembre de 2026 para estudiar cómo podría cambiar la previsión ante un contexto económico posterior al corte de octubre. La base estadística y su evaluación se conservan; el nuevo cálculo aplica supuestos sobre esa base, sin volver a entrenar los modelos.

### Escenario base y escenario condicionado

**Escenario 1, mi previsión estadística original.** Mantengo 1.190.194 turismos nuevos estimados en 2027 y su estacionalidad y desglose por propulsión. No lo denomino «sin política» ni «continuidad del anterior Gobierno»: el histórico ya refleja políticas, precios y expectativas, sin identificar sus efectos por separado.

**Escenario 2, condicionado a medidas y transmisión económica posteriores al 29N.** Exploro cambios de demanda neta y calendario sobre esa base. No asigno una cifra central al efecto de PP o Vox, ni probabilidad de coalición.

Los porcentajes de la tabla son valores elegidos para estudiar sensibilidad; no proceden de una estimación econométrica, del programa electoral o de una ley aprobada.

He contrastado la victoria electoral del PP y la información publicada sobre contactos para formar Gobierno. Distingo resultado electoral, acuerdo de Gobierno, aprobación normativa y efecto económico: no son el mismo acontecimiento ni comparten necesariamente fecha.

Conservo como referencia [la información de RTVE de 2 de diciembre sobre los contactos](https://www.rtve.es/noticias/20261202/pp-vox-reconocen-contactos-apelan-discrecion-negociacion-tenemos-buscar-formula/17340446.shtml) y [los plazos publicados por EFE el 4 de diciembre](https://efe.com/espana/2026-12-04/pp-negociaciones-vox-formacion-gobierno/). No doy por aprobado un programa conjunto.

### Propuestas públicas y canales económicos

Descargo los dos PDF oficiales, identifico sus hashes y contrasto visualmente las páginas que utilizo. Mantengo los originales en mi investigación local y publico sus referencias y localizadores en `hipotesis_escenario_postelectoral_v1.json`. No convierto el lenguaje valorativo de los partidos en una conclusión de mi análisis.

| Fuente | Propuesta que identifico | Canal económico que examino |
| --- | --- | --- |
| PP, página PDF 47, medidas 177–180 | Rebajas y actualización de parámetros del IRPF, alivio fiscal para jóvenes y alimentos básicos | Posible renta disponible adicional, condicionada al diseño y la entrada en vigor |
| PP, páginas 43 y 47, medidas 155 y 184 | Cuenta vinculada a primera vivienda y tratamiento fiscal del ahorro | Posible destino del dinero a vivienda o inversión, que compite con comprar coche |
| Vox, página PDF 9, medida 2 | Reducción de IRPF, IVA y otros tributos, con atención a familias | Posible cambio de renta y costes, sin convertirlo en una rebaja individual calculada |
| Vox, páginas PDF 11–12, medida 8 | Revisión de normas sobre combustión y CO2, y propuestas energéticas | Expectativas sobre tecnología y coste de uso; no equivale a un cambio normativo efectivo en 2027 |
| Vox, página PDF 51, medida 94 | Apoyo para adquirir vehículos por necesidades familiares | Posible incentivo de compra; el pasaje no fija ayuda por vehículo ni una respuesta de ventas |

Consulto [el programa oficial del PP](https://www.pp.es/wp-content/uploads/2026/11/PROGRAMA-ELECTORAL-PP-2026-RECONSTRUCCION-NACIONAL.pdf) y [el programa oficial de Vox](https://www.voxespana.es/wp-content/uploads/2026/11/Programa-completo-A5-1.pdf). No sumo sus propuestas como si fueran un presupuesto aprobado. Para cuantificar necesitaría beneficiarios, bases fiscales, importes, financiación y calendario efectivo. No concluyo que haya una rebaja de impuestos igual para todos los hogares.

### Renta disponible, ahorro y compra de vehículos

Para plantear los escenarios he empezado por separar dos ideas: pagar menos impuestos y ahorrar una parte mayor de la renta disponible. No significan lo mismo. La relación contable es Yd = C + S y, por tanto, ΔS = ΔYd − ΔC.

Si aumenta la renta, un hogar puede consumir más y también ahorrar más. Ese ahorro puede destinarse a la entrada de un coche, pero también a vivienda, inversión, reducción de deuda o prudencia ante la incertidumbre. Por eso una mejora de renta no se traduce directamente en el mismo porcentaje de matriculaciones.

La compra de un coche es un gasto duradero, discontinuo y a menudo financiado: importan renta esperada, riqueza, empleo, acceso a crédito, coste de financiación y precio neto del vehículo.

El [Banco de España, artículo del 28 de enero de 2025](https://www.bde.es/wbe/es/publicaciones/analisis-economico-investigacion/boletin-economico/2025t5-articulo-01-algunos-factores-explicativos-de-la-debilidad-del-consumo-de-los-hogares-despues-de-la-pandemia.html), documenta heterogeneidad de hogares y debilidad del gasto real en duraderos, incluidos automóviles, después de la pandemia. Utilizo esa evidencia como contexto, no como una elasticidad para este cambio político.

El [BCE, recuadro sobre consumo, ahorro e incertidumbre de 2026](https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesBCE/BoletinEconomicoBCE/2026/Fich/bebce2601-2.pdf#page=15), explica el canal de ahorro precautorio con datos de la zona del euro; no traslado sus diferencias observadas a nuevas matriculaciones españolas como efecto causal.

Examino mecanismos con signos contrapuestos: renta disponible y ayudas podrían favorecer la compra; incertidumbre, espera de incentivos o mayor atractivo de ahorrar podrían aplazarla. El efecto neto depende también de cómo se financien las medidas y de qué hogares las reciban. Los tipos de crédito no se deducen del nombre del partido.

He mantenido sin cambios los costes de financiación, energía y vehículo en esta simulación. Además, la base incluye particulares, empresas y alquiler; una medida dirigida a hogares no tendría necesariamente el mismo efecto sobre los tres canales.

Si dispusiera de parámetros, plantearía una aproximación como: impacto de mercado ≈ cuota de particulares × elasticidad-renta × variación de renta real, más efectos de precio, crédito, flotas, oferta y expectativas, evitando solapamientos.

No he estimado esos componentes ni la cuota de exposición pertinente en esta ampliación y no les asigno valores para simular una precisión inexistente.

### Cálculo de la sensibilidad

Para cada mes t y propulsión k parto de la previsión B(t,k). Defino tres elementos:

- **δ:** variación hipotética neta del volumen de mercado, no de la renta.
- **λ(t):** grado de transmisión de la medida, entre 0 y 1.
- **r(k):** peso relativo para modificar la composición por propulsión.

Con ellos calculo el volumen total y su reparto:

V(t) = suma_k B(t,k) × [1 + λ(t) × δ].

W(t,k) = B(t,k) × [(1 − λ(t)) + λ(t) × r(k)].

V(t,k) = V(t) × W(t,k) / suma_k W(t,k).

Así conservo el total mensual y evito crear vehículos al redistribuir tecnologías. Por defecto fijo todos los pesos r(k) en uno: no tengo una estimación defendible de qué cuota ganaría gasolina, diésel, BEV, PHEV, HEV, gas o hidrógeno por el cambio político.

Mantengo el desglose original y permito pesos alternativos en una configuración explícita, con normalización. Un efecto favorable al motor de combustión no demuestra por sí solo mayor volumen total; podría reducir la urgencia de sustituir un coche antiguo.

Exploro cambios netos δ de −5 %, −2 %, 0 %, +2 % y +5 %. Son valores simétricos para estudiar sensibilidad, no intervalos de confianza ni escenarios equiprobables.

Comparo dos calendarios:

- Transmisión durante todo 2027.
- Transmisión solo entre julio y diciembre.

El segundo perfil permite ver cuánto importa un retraso. No predigo que una ley entre en vigor o se cobre en julio.

He acotado el ejercicio a un cambio neto de demanda y su calendario. Quedan fuera los efectos de anticipación, las diferencias por renta y un modelo macroeconómico completo. Los porcentajes permiten calcular qué ocurriría **si** se produjera ese cambio; no son estimaciones del PIB, del ahorro nacional ni de una elasticidad causal.

### Resultados bajo los supuestos planteados

Redondeo a turismos para leer la tabla; conservo decimales en los archivos reproducibles. Muestro sensibilidades dentro del segundo escenario, no cinco nuevas previsiones políticas.

| Transmisión supuesta | Cambio neto supuesto en meses activos | Turismos anuales condicionados | Diferencia frente a la base |
| --- | --- | --- | --- |
| Escenario 1, base | +0% | 1.190.194 | 0 |
| Escenario 2, todo el año | -5% | 1.130.685 | -59.510 |
| Escenario 2, todo el año | -2% | 1.166.391 | -23.804 |
| Escenario 2, todo el año | +0% | 1.190.194 | 0 |
| Escenario 2, todo el año | +2% | 1.213.998 | 23.804 |
| Escenario 2, todo el año | +5% | 1.249.704 | 59.510 |
| Escenario 2, julio–diciembre | -5% | 1.161.891 | -28.304 |
| Escenario 2, julio–diciembre | -2% | 1.178.873 | -11.321 |
| Escenario 2, julio–diciembre | +0% | 1.190.194 | 0 |
| Escenario 2, julio–diciembre | +2% | 1.201.516 | 11.321 |
| Escenario 2, julio–diciembre | +5% | 1.218.498 | 28.304 |

Si el cambio neto fuera +2 % durante todo el año, obtendría 1.213.998 turismos, unos 23.804 más. Si esa misma intensidad solo afectara a julio–diciembre, obtendría 1.201.516, unos 11.321 más. La diferencia no es exactamente la mitad porque mantengo la estacionalidad de las matriculaciones.

Estos resultados no afirman que una rebaja del IRPF cause un +2 % de ventas.

![Sensibilidad del volumen de 2027 al impacto y al calendario de aplicación. Los valores son supuestos, no efectos electorales estimados.](figures/sensibilidad_postelectoral_2027.png)

Para desviarme aproximadamente 10.000 turismos de mi base anual necesitaría un cambio neto de mercado de alrededor de 0,84 % si actuara todo el año. Ese umbral resulta útil para defender la relevancia de una medida, pero no demuestra que el programa vaya a producirlo.

### Aplicación al escenario asegurador

Mantengo los pesos históricos por primas de 2024 y las fracciones de alcance 50 %, 75 % y 100 %. Multiplico volumen condicionado × alcance × peso histórico. No actualizo cuotas de las compañías en función de preferencias políticas ni convierto oportunidades en nuevas pólizas observadas.

Mantengo Línea Directa separada, aplicando la hipótesis histórica del 8 % al segmento BEV y PHEV/EREV y evitando sumarla otra vez al mercado repartido. Si cambiara la composición, ese ejercicio podría moverse de forma distinta al total. Los límites de denominador y comparabilidad documentados en mi escenario asegurador siguen vigentes.

Conservo los desgloses por siete propulsiones, las tablas de grupos y el ejercicio separado de Línea Directa en `resultados_escenario_postelectoral_v1.json` y en los CSV locales generados. No sustituyo mis tablas originales: identifico expresamente esta ampliación condicionada.

### Reproducción y comprobaciones de la ampliación

Ejecuto desde la raíz del repositorio:

```bash
python src/escenarios_politicas.py
python -m unittest discover -s tests -q
```

Guardo el hash del CSV base, de la configuración y del código. Añado cuatro pruebas que comprueban ausencia de efecto sin transmisión, conservación del total al cambiar mezcla, impacto parcial y rechazo de parámetros inválidos. Con las catorce originales obtengo dieciocho pruebas superadas.

Reproduzco también mi cálculo anterior para verificar que conservo selección, métricas y previsiones; no vuelvo a seleccionar modelos con información posterior a la reserva.

He optado por una sensibilidad separada porque el histórico termina en octubre de 2026 y no contiene observaciones posteriores a las elecciones. Añadir una etiqueta «PP/Vox» al modelo no permitiría aprender un efecto que todavía no está observado. Para estimarlo necesitaría datos posteriores, controles y una estrategia causal; para proyectar una variable exógena, sus valores futuros o escenarios explícitos.

Mantengo la versión técnica original identificada con su etiqueta `tfm1-v1.0.0` y presento este análisis como ampliación posterior. No afirmo que haya mejorado MAE, RMSE o WAPE, ni que la sensibilidad sea una nueva previsión estadística validada.

Conservo mi flujo Mermaid editable en docs/diagramas/07_sensibilidad_economica.mmd. Vinculo programas [PE01–PE02], evidencia económica [PE03–PE04] y contexto de negociación y resultados [PE05–PE07] con el registro bibliográfico detallado que incorporo después de mis referencias generales. Identifico mis porcentajes y calendarios propios como [H01].

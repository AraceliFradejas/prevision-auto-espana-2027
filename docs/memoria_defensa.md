# Cómo calculo mis previsiones de matriculaciones y mis escenarios de seguros para 2027

Araceli Fradejas Muñoz

Máster de Data Science con IA de BIG school

## Qué he construido y cuál es mi conclusión

He desarrollado un proceso reproducible para estimar las matriculaciones mensuales de turismos nuevos en España durante 2027, diferenciando siete tecnologías de propulsión. Parto de 70 meses de información pública de ANFAC, de enero de 2021 a octubre de 2026. Comparo dos referencias sencillas, una regresión Ridge con calendario y un modelo de suavizado exponencial con tendencia amortiguada y estacionalidad aditiva.

He seleccionado un método por propulsión utilizando únicamente desarrollo de 2024 y 2025. Después he evaluado esa selección, sin retocarla, en enero–octubre de 2026. En esta reserva no mejoro la referencia estacional en el total del mercado: obtengo un WAPE del 7,67 % frente al 6,03 %. Sí reduzco un 7,48 % la suma de errores absolutos del desglose por propulsión. Presento ambas conclusiones porque responden a necesidades de planificación diferentes.

He generado estimaciones de 2027, explicaciones numéricas de sus componentes, bandas empíricas orientativas y escenarios de oportunidad aseguradora. No he entrenado un modelo de ventas de pólizas por compañía, porque no dispongo de una serie pública mensual suficiente para hacerlo. Utilizo únicamente información pública y separo las observaciones, las predicciones y las hipótesis de negocio.

En esta memoria explico los cálculos con ejemplos reales de mi ejecución y relaciono cada decisión con conceptos del máster. Conservo las cifras completas en archivos JSON y CSV, por lo que puedo reconstruir cada resultado sin depender de una diapositiva o de una explicación verbal.

## Por qué este proyecto forma parte de mi trayectoria

Mi elección del seguro de Autos parte de más de 27 años en Línea Directa, desde la venta de pólizas hasta el liderazgo de proyectos estratégicos. He trabajado en negocio, transformación digital y experiencia de cliente, definiendo requisitos y colaborando con tecnología. Mis publicaciones documentan formación RAG y divulgación de IA. Conecto estas experiencias con mi TFM y sus fuentes públicas en docs/mi_trayectoria_y_defensa.md.

Mi punto de partida comercial me lleva a preguntar qué representa una cifra para quien tiene que atender una oportunidad de contratación. Mi perspectiva de liderazgo de proyectos me lleva a preguntar qué decisión permite tomar, qué supuestos contiene y cómo comprobaría su resultado. Por eso doy tanta importancia a distinguir matriculaciones, oportunidades y pólizas: cada magnitud responde a una pregunta distinta.

Planteo este trabajo como un proyecto académico personal. Utilizo mi experiencia para formular preguntas y valorar la utilidad de las respuestas; todos los datos y documentos que incorporo proceden de fuentes públicas. No atribuyo a Línea Directa la promoción, aprobación ni validación del proyecto.

## Qué problema de negocio intento resolver

Quiero anticipar el volumen y la composición de la demanda asociada a vehículos nuevos para orientar la planificación comercial del seguro de Autos. Me interesa distinguir el tamaño total del mercado de su distribución por propulsión: una estimación correcta del total puede ocultar errores relevantes entre eléctricos, híbridos y vehículos de combustión.

Mi variable objetivo es un recuento mensual de matriculaciones. El problema pertenece a series temporales y también admite una formulación de regresión, porque predigo una cantidad numérica a partir del tiempo y del calendario. No lo trato como clasificación: no intento decidir si una persona contratará o no un seguro.

El impacto que puedo medir es la calidad de la planificación en unidades de vehículos. Puedo calcular cuántas unidades de error absoluto reduzco o aumento y cómo se modifica un escenario al cambiar su alcance. No puedo demostrar ingresos incrementales, beneficio, retorno de una campaña o ahorro real sin datos adicionales sobre precios, costes, conversiones y decisiones ejecutadas.

Desde mi experiencia, utilizaría el resultado para plantear preguntas sobre el calendario de actividad comercial y la composición del mercado por propulsión. Antes de convertirlo en una decisión de capacidad o de campaña, necesitaría validar la relación entre ese mercado y la demanda efectivamente atendida. El TFM permite fundamentar esa conversación con datos públicos, sin atribuirle un impacto económico que no he medido.

Por eso diferencio tres niveles. Primero observo matriculaciones históricas. Después estimo matriculaciones futuras. Finalmente exploro oportunidades aseguradoras bajo supuestos explícitos. No convierto automáticamente el tercer nivel en una previsión validada de pólizas.

## En qué fuentes me he apoyado

He utilizado las tablas nacionales de turismos por fuente de energía publicadas por ANFAC. En los informes aparece la elaboración de datos por IEA a partir de información de DGT. Selecciono la tabla de turismos y no el total de vehículos, porque este último puede incluir comerciales, industriales, autobuses u otros segmentos.

Para cada mes guardo el enlace oficial al PDF, la fecha de consulta, la página de la tabla y un hash SHA256. El hash identifica el contenido binario descargado: si cambia, sé que debo revisar la versión. No demuestra por sí solo que el documento sea verdadero ni que sea la primera versión publicada.

He contrastado programáticamente las cifras de los 70 PDF conservados. He comprobado que coinciden el mes y el año de la columna, que están presentes las categorías originales y que su suma coincide con el total mensual. También he revisado visualmente una muestra de tablas; no presento esa muestra como una revisión visual de las 70 páginas.

Para los escenarios aseguradores me apoyo en dos documentos públicos adicionales: una tabla histórica de grupos de Autos de 2024 incluida en un folleto de GCO que cita ICEA, y una referencia corporativa de Línea Directa sobre su segmento electrificado en 2024. Identifico sus periodos y limitaciones. Mantengo pendiente la tabla primaria completa de grupos de 2025 y no presento la de 2024 como un ranking vigente.

He consultado la documentación oficial de las bibliotecas y bibliografía de previsión para justificar la implementación. Utilizo el material del máster como apoyo de estudio conceptual, sin copiar sus notebooks, transcripciones o documentos docentes al repositorio público.

## Cómo defino la unidad de análisis y preparo los datos

Mi unidad de análisis es un par mes–propulsión. Cada registro contiene un periodo mensual, una categoría y un recuento de matriculaciones. Después añado campos de trazabilidad, como la URL, la página y el hash del PDF. Estas referencias no son variables predictoras: permiten auditar de dónde procede el número.

He armonizado once categorías originales en siete grupos estables. Mantengo los recuentos originales para poder revisar la transformación. No utilizo los subtotales históricos de BEV y PHEV sin comprobar sus definiciones, porque el tratamiento de EREV cambia entre publicaciones.

| Mi categoría | Qué sumo desde el origen |
|---|---|
| Gasolina | Gasolina |
| Diésel | Diésel |
| BEV | Eléctrico puro |
| PHEV y EREV | Enchufable gasolina, enchufable diésel y EREV |
| HEV | Híbrido no enchufable gasolina y diésel |
| Gas | GLP y GNC o GNL |
| Hidrógeno | Hidrógeno |

Conservo EREV como categoría original y lo agrupo siempre con PHEV en mi serie armonizada. Así evito que un cambio editorial en el subtotal produzca una variación artificial del objetivo.

En octubre de 2026, por ejemplo, calculo PHEV–EREV sumando 13.902, 420 y 297: obtengo 14.619. Calculo HEV sumando 39.931 y 3.383: obtengo 43.314. Después sumo gasolina 17.131, diésel 2.602, BEV 16.425, PHEV–EREV 14.619, HEV 43.314, gas 4.396 e hidrógeno 0: obtengo 98.487 turismos. Este resultado coincide con el total mensual del documento.

No he encontrado meses ausentes en el periodo reunido. No he imputado valores ni eliminado picos por su aspecto visual. Distingo una observación rara de un error: una caída mensual puede ser información real del mercado. Si faltara una categoría o no cuadrara una suma, detendría el proceso para revisar la fuente en lugar de completar el dato con una estimación no identificada.

He conservado pequeñas diferencias entre la suma de documentos mensuales y el acumulado de diciembre. Por ejemplo, en 2025 sumo 1.148.581 vehículos en los documentos mensuales y encuentro 1.148.650 en el acumulado publicado. La diferencia es −69. No conozco una causa verificada para cada diferencia, por lo que no reparto esos 69 vehículos entre meses para forzar una igualdad.

## Qué conceptos del máster aplico al explorar las series

Relaciono esta fase con EDA, limpieza, tipos de variables, agregaciones y visualización. Trato propulsión como una categoría nominal; no asigno números como gasolina igual a uno y eléctrico igual a dos para introducir una distancia que no tiene significado. Mantengo el mes como una variable temporal ordenada.

En el histórico observo cambios de nivel y de composición. No afirmo que una subida sea consecuencia de una ayuda, un precio o una campaña sin incorporar evidencia adicional. Un gráfico describe una asociación temporal; no identifica automáticamente una causa.

Distingo estacionalidad de estacionariedad. Con estacionalidad me refiero a patrones que se repiten con un periodo, por ejemplo doce meses. Con estacionariedad me refiero a propiedades de un proceso que se mantienen en el tiempo bajo determinados supuestos. Una serie puede ser estacional y cambiar de tendencia. No he realizado una prueba ADF ni afirmo haber demostrado estacionariedad.

Mis 490 registros no equivalen a 490 meses independientes: tengo 70 periodos y varias series relacionadas por el mismo mercado. Esta diferencia importa al valorar la cantidad de evidencia disponible. Tampoco completo diciembre de 2026 con un dato inventado para disponer de años enteros.

![Analizo el histórico por propulsión](figures/historico_memoria.png)

En el gráfico comparo las escalas y la evolución por propulsión. Mantengo las unidades y el periodo visibles. Más adelante comparo una referencia con observaciones de reserva. No confundo suavizar una curva con predecir datos que todavía no se conocen.

## Cómo organizo el proceso completo

He separado la auditoría de datos, la comparación de modelos, la evaluación congelada, la explicación y los escenarios. Esta organización me permite repetir una fase sin cambiar silenciosamente las demás.

![Explico mi proceso completo](diagramas/01_flujo_completo.png)

Implemento la auditoría y las referencias en `src/prevision_auto.py`. Comparo candidatos en `src/comparar_modelos.py`. Evalúo la selección ya guardada en `src/evaluar_seleccion.py`. Estudio bandas en `src/incertidumbre.py` y escenarios en `src/escenarios_aseguradores.py`. Genero ejemplos de esta defensa con `src/preparar_defensa.py`.

Conservo el código editable de los seis diagramas en `docs/diagramas/` y sus versiones Mermaid en `docs/flujos_mermaid.md`. Distingo el proceso ejecutado del seguimiento que solo planteo conceptualmente.

## Cómo separo entrenamiento desarrollo y reserva

Aplico validación temporal porque el orden importa. Si mezclara aleatoriamente meses pasados y futuros, podría aprender con información que no habría estado disponible al hacer la previsión. Por eso filtro las observaciones antes de calcular medias, desviaciones, coeficientes o estados del modelo.

Para desarrollo utilizo dos orígenes. Desde octubre de 2023 evalúo enero–diciembre de 2024. Desde octubre de 2024 evalúo enero–diciembre de 2025. Dispongo de 24 meses de evaluación por serie, procedentes de dos orígenes, no de 24 modelos entrenados de manera independiente.

Desde octubre de 2026, noviembre de 2026 es el horizonte uno y diciembre es el dos. Por tanto, enero de 2027 es el horizonte tres y diciembre de 2027 el catorce. Reproduzco esta distancia en desarrollo para no evaluar una tarea más fácil que la que realmente necesito resolver.

![Explico mis cortes temporales](diagramas/02_validacion_temporal.png)

Después de seleccionar los modelos guardo la elección por propulsión y los hashes del protocolo, del snapshot y de los candidatos. Solo entonces evalúo enero–octubre de 2026 desde octubre de 2025. Esta reserva reciente permite comprobar diez meses y horizontes tres a doce. No puedo afirmar una validación reciente de los horizontes trece y catorce porque sus observaciones todavía no estaban disponibles.

He comprobado mediante pruebas que cambiar a valores extremos los datos posteriores al origen no modifica ni el escalado ni las predicciones. También rechazo evaluar una selección con un snapshot incompatible. Estos controles comprueban riesgos concretos de fuga de información; no garantizan por sí solos que toda la metodología sea óptima.

Trabajo con documentos descargados en noviembre de 2026. Aunque corte las observaciones por mes, no dispongo de un archivo completo de primeras publicaciones que demuestre qué versión exacta habría conocido en cada fecha histórica. Declaro esta limitación de la simulación retrospectiva.

## Por qué empiezo con dos referencias sencillas

Mi primera referencia repite el último valor conocido en el origen para todos los meses futuros. Es útil como comparación mínima: si un modelo complejo no la mejora, necesito justificar su utilidad. No presupone una repetición anual ni aprende una tendencia.

La segunda referencia repite el último valor conocido del mismo mes del año. Por ejemplo, para enero de 2027 utiliza enero de 2026. Para noviembre de 2027 no utiliza noviembre de 2026 porque ese dato era futuro desde octubre de 2026: retrocede hasta noviembre de 2025. El mismo principio se aplica a diciembre.

He programado ese retroceso de doce en doce meses hasta encontrar un mes conocido en el origen. Esta regla evita un error frecuente cuando el horizonte supera un año. No relleno noviembre de 2026 con su valor real durante el backtest y después lo utilizo indirectamente para predecir noviembre de 2027.

En desarrollo, la referencia estacional reduce el MAE del mercado total de 15.619,46 a 10.720,08 vehículos mensuales, un 31,37 %. Sin embargo, empeora el MAE frente al último valor en cinco categorías. Este resultado me llevó a comparar métodos que pudieran recoger tendencia, sin descartar la referencia sencilla.

## Cómo calculo mi regresión Ridge con calendario

Relaciono este método con regresión lineal múltiple, regularización L2, estandarización y álgebra matricial. No utilizo una regresión logística: la salida no es una probabilidad de una clase, sino un recuento estimado.

Creo cinco entradas. La primera mide el tiempo transcurrido desde enero de 2021, en años. Las otras cuatro son seno y coseno del primer y segundo armónico anual. Con el primer par represento una oscilación de doce meses; con el segundo permito una forma estacional algo más flexible. No afirmo que estas funciones causen demanda: codifican un patrón de calendario conocido antes de predecir.

En enero de 2027 han transcurrido 72 meses desde enero de 2021, por lo que mi entrada de tendencia vale seis. El seno del primer y segundo armónico vale cero, y ambos cosenos valen uno. Así evito tratar diciembre y enero como extremos numéricos arbitrariamente alejados de un calendario cíclico.

Estandarizo cada entrada restando su media de entrenamiento y dividiendo por su desviación típica de entrenamiento. En mi implementación utilizo la desviación poblacional de la muestra de ajuste, con divisor n. Esto cambia escala y centro; no transforma una distribución en normal ni elimina valores extremos. Para el futuro reutilizo exactamente esos parámetros y no vuelvo a ajustarlos.

En BEV, con entrenamiento hasta octubre de 2026, la media de la entrada de tendencia es 2,875 y su desviación 1,683766. Para enero de 2027 calculo aproximadamente 1,855958 unidades estandarizadas. Multiplico ese valor por su coeficiente y obtengo la contribución de tendencia. En el anexo numérico muestro las cinco entradas originales, sus medias, desviaciones, valores estandarizados y contribuciones sin perder el vínculo con el código.

Ridge ajusta coeficientes minimizando la suma de errores cuadrados más una penalización sobre la suma de cuadrados de los coeficientes. Fijo la intensidad de penalización en diez antes de comparar. No he demostrado que diez sea el valor óptimo ni he realizado una búsqueda de hiperparámetros con la reserva.

Centro la matriz de entradas y la salida. Dejo el intercepto sin penalizar y lo calculo como la media del objetivo de entrenamiento. Resuelvo el sistema lineal con `numpy.linalg.solve`, sin calcular explícitamente una inversa. La penalización ayuda a controlar el tamaño de los coeficientes y la inestabilidad, pero no garantiza generalización ni elimina automáticamente observaciones anómalas.

Para BEV en enero de 2027 parto de un intercepto de 5.455,442857. Sumo tendencia 5.249,630421, seno uno 3,719975, coseno uno −160,082693, seno dos 10,265526 y coseno dos −452,399225. Obtengo 10.106,576862 turismos. Mantengo decimales durante el cálculo porque una predicción numérica de un recuento puede representar una estimación media; redondeo al comunicar, no antes de sumar las categorías.

Si la predicción fuera negativa, la limitaría a cero y guardaría el importe de esa corrección. No interpreto un coeficiente negativo como evidencia de una causa que reduzca las ventas. Su lectura depende de la escala, del resto de entradas y del periodo de entrenamiento.

## Cómo calculo el suavizado exponencial amortiguado

Aplico los conceptos de nivel, tendencia y estacionalidad de series temporales. Amplío esa base con bibliografía de previsión y la implementación oficial de Statsmodels. Distingo este desarrollo del contenido exacto de una clase: no atribuyo al curso una configuración que he fijado para mi proyecto.

El nivel resume la posición actual de la serie. La tendencia recoge su evolución y la estacionalidad representa desviaciones periódicas por mes. Utilizo componentes aditivos: expreso esos efectos en unidades que se suman. La tendencia amortiguada reduce progresivamente su contribución al avanzar el horizonte, en lugar de prolongar una recta con la misma pendiente indefinidamente.

Divido el objetivo por la media de entrenamiento, o por uno si esa media fuera menor. Esto estabiliza la escala numérica del ajuste. No aplico una transformación logarítmica ni cambio la definición del objetivo. Restauro las unidades de vehículos después de predecir.

Fijo un periodo estacional de doce meses, inicialización estimada, tendencia aditiva y amortiguación. Statsmodels optimiza los parámetros de suavizado y los estados iniciales utilizando los datos del entrenamiento. Esa estimación interna de parámetros no equivale a seleccionar familias o hiperparámetros con la reserva. Rechazo un ajuste si no converge o produce valores no finitos.

Para un horizonte h sumo el nivel final, la tendencia final multiplicada por la suma de los factores de amortiguación de los pasos uno a h y el componente estacional correspondiente. Cuanto más pequeño sea el factor de amortiguación dentro de su intervalo operativo, antes se reduce el crecimiento adicional atribuido a la tendencia.

En gasolina, enero de 2027 corresponde al horizonte tres. Mi explicación parte de un nivel de 21.396,932373, suma una contribución amortiguada de −270,452727 y añade la contribución estacional de −9.119,660514. Obtengo 12.006,819132 turismos. Compruebo que la suma reconstruye la predicción que devuelve la biblioteca dentro de la tolerancia numérica.

![Explico cómo calculo cada predicción](diagramas/03_calculo_prediccion.png)

## Cómo comparo y congelo mi selección

Comparo los cuatro métodos para cada una de las siete series. Obtengo 28 combinaciones método–propulsión y las evalúo desde los dos orígenes de desarrollo. En los métodos estimados ajusto únicamente con datos anteriores a cada origen; en las referencias aplico su regla sin estimar coeficientes.

Selecciono por categoría el menor MAE de los 24 meses de desarrollo. He elegido MAE porque expresa el error en vehículos y resulta interpretable para una planificación de volumen. Conservo también RMSE, WAPE y sesgo para no reducir la comparación a una sola perspectiva.

He fijado mis candidatos en el commit 02b5d52 y he congelado la selección antes de evaluar la reserva en ed8eed0. Conservo los hashes en `docs/seleccion_modelos_v1.json`. Estos registros muestran el orden de mis decisiones; no sustituyen una revisión metodológica.

En desarrollo selecciono suavizado amortiguado para gasolina, HEV, gas e hidrógeno, y Ridge para diésel, BEV y PHEV–EREV. En esta primera versión no he probado SARIMA, Prophet, bosques, boosting o redes neuronales. Puedo describirlos como alternativas futuras, pero no presento comparaciones que no he ejecutado.

Solo dispongo de dos orígenes de desarrollo. Por eso una pequeña diferencia de MAE puede ser inestable. No aseguro que el ganador de esa muestra sea el mejor método universal ni que un algoritmo complejo tenga más mérito académico por su complejidad.

## Cómo calculo e interpreto las métricas

Defino el error como predicción menos observado. Un error positivo significa sobreestimación y uno negativo significa subestimación. El sesgo es la media de esos errores con signo: me ayuda a identificar una desviación sistemática, pero puede ocultar compensaciones.

Calculo MAE sumando los errores absolutos y dividiendo por el número de meses. Así mido la desviación media en vehículos sin permitir que un error positivo cancele uno negativo. Calculo RMSE elevando al cuadrado los errores, promediándolos y tomando su raíz. Esta segunda métrica penaliza con más fuerza los errores grandes y vuelve a expresarse en vehículos.

Calculo WAPE dividiendo la suma de errores absolutos entre la suma de matriculaciones observadas. Para comunicarlo como porcentaje multiplico por cien. Si la suma observada fuera cero, no publicaría un cero ficticio: declararía la métrica no definida. No interpreto un WAPE del 7,67 % como una exactitud del 92,33 %, porque no estoy contando aciertos y fallos de clasificación.

<!-- equation:mae -->
<!-- equation:rmse -->
<!-- equation:wape -->

En los diez meses de la reserva, para el total de mi selección sumo 77.548,041763 unidades de error absoluto y observo 1.010.545 matriculaciones. Divido 77.548,041763 entre diez y obtengo MAE de 7.754,804176 vehículos por mes. Divido la misma suma entre 1.010.545 y multiplico por cien: obtengo WAPE de 7,673883 %. La suma de errores cuadrados es 1.001.084.294,294691; después de promediarla y tomar la raíz obtengo RMSE de 10.005,420003.

El sesgo medio del total es −5.172,915673 vehículos mensuales. Por tanto, en promedio subestimo el total en esta reserva. Eso no significa que todos los meses tengan error negativo: en el anexo presento los diez errores individuales para poder verificarlo.

## Por qué distingo el total del desglose por propulsión

Mi total se calcula sumando las predicciones de las categorías. Este enfoque de abajo arriba, o bottom up, garantiza coherencia aritmética. No ajusto después un total diferente y lo reparto sin explicar cómo.

Sin embargo, el error absoluto del total no equivale a sumar los errores absolutos de las categorías. En un ejemplo didáctico, si sobreestimo gasolina en diez y subestimo BEV en diez, el error total es cero, pero acumulo veinte unidades de error en la composición. Este ejemplo ilustra una propiedad aritmética, no es una observación adicional del dataset.

En la reserva real, mi selección obtiene MAE total de 7.754,80 frente a 6.095,20 de la referencia estacional. Por tanto, empeoro el total. Al sumar los errores absolutos de cada propulsión antes de agregarlos, paso de 226.068 unidades de error en diez meses con la referencia a 209.150,76 con mi selección. Reduzco aproximadamente 16.917,24 unidades, un 7,48 %.

La segunda medida puede ser útil para planificar recursos diferenciados por propulsión. Aun así, no demuestra que una campaña real vaya a vender más seguros ni que ese ahorro de error equivalga a euros. No elijo retrospectivamente la medida que me favorece: presento juntas la ganancia de composición y la pérdida de precisión total.

![Comparo el total observado y mis modelos en la reserva](figures/reserva_memoria.png)

## Cómo explico las variables sin confundirlas con causas

Relaciono esta fase con explicabilidad global y local. En una regresión lineal puedo explicar la predicción local mediante el intercepto y la contribución de cada entrada estandarizada. En el suavizado exponencial puedo mostrar nivel, tendencia y estación. Estas descomposiciones son exactas respecto a la forma del modelo, salvo redondeo y tolerancias numéricas.

No he ejecutado SHAP, LIME o PDP en esta versión. He utilizado explicabilidad intrínseca porque la estructura de los modelos permite reconstruir el cálculo. No presento mis contribuciones como valores Shapley.

Para resumir los doce meses de 2027, he calculado la media del valor absoluto de cada contribución, excluyendo el intercepto o nivel y la corrección de no negatividad. Esta es una medida descriptiva de mis componentes en esa ventana, no una importancia causal ni una prueba de cuánto empeoraría el modelo al retirar una variable. En BEV domina la tendencia con una contribución absoluta media aproximada de 6.019,58 turismos; en gasolina domina la estacionalidad con 5.625,79. Conservo el detalle de las siete series en el anexo numérico.

Tampoco comparo coeficientes de modelos diferentes como si sus unidades y escalas fueran idénticas. Incluso dentro de Ridge, una contribución local depende tanto del coeficiente como del valor de la entrada. Puedo explicar por qué una predicción es mayor en un mes según el modelo; no puedo concluir que cambiar el mes o intervenir sobre una variable cause un aumento comercial.

En mi defensa distinguiré lo que he calculado de lo que considero una hipótesis: puedo mostrar el valor de cada término, pero no atribuirle una interpretación causal o una evidencia de comportamiento de clientes que no he observado.

## Cómo construyo y limito mis bandas empíricas

He utilizado los 24 errores absolutos de desarrollo de la selección congelada. Ordeno esos errores y tomo la posición que resulta de redondear hacia arriba el producto de n más uno por 0,90. Con n igual a 24, el producto es 22,5 y tomo la posición 23. Utilizo ese error como radio y construyo una banda alrededor de cada predicción, limitando el extremo inferior a cero.

Este cálculo usa un estadístico de orden, relacionado con cuantiles y percentiles. No asigno automáticamente una interpretación probabilística válida. He usado la misma fase de desarrollo para seleccionar modelos y construir los radios, hay dependencia temporal y pueden cambiar las distribuciones. Estas circunstancias impiden prometer una cobertura futura del 90 %.

Además, ya conocía los errores puntuales de 2026 al diseñar el diagnóstico de bandas. Aunque no he ajustado el radio con esos errores, no presento la cobertura como una nueva validación independiente. Describo que el total queda dentro en nueve de diez meses y BEV en siete de diez. Diez observaciones permiten variaciones grandes y no sostienen una garantía.

Calculo una banda propia para el total con sus errores agregados. No sumo bandas marginales para presentar una banda conjunta ni sumo extremos mensuales para afirmar un intervalo anual. Agrupo horizontes porque solo tengo dos errores de desarrollo por horizonte; con este criterio no dispongo de una banda finita fiable del 90 % al calibrar separadamente con solo dos valores.

![Explico mis métricas y bandas](diagramas/04_metricas_y_bandas.png)

## Cómo traduzco las previsiones a escenarios de seguros

He mantenido dos bases de matriculaciones para 2027: mi referencia estacional y mi selección por propulsión. La primera suma 1.207.681 turismos y la segunda aproximadamente 1.190.194. No trato su diferencia como un intervalo de confianza. Son resultados de dos métodos y no sé todavía cuál se aproximará más a los datos futuros.

Para los grupos utilizo una referencia histórica pública de 2024: MAPFRE 18,7 %, Grupo Mutua Madrileña 17,8 %, Allianz 12,4 %, Generali 8,9 % y Grupo AXA 7,7 %. Proceden de primas del ramo de Autos y no de nuevas pólizas de turismos. Aplico esos porcentajes solo como pesos hipotéticos uniformes, sin atribuirles diferencias de calendario o combustible que no he medido.

La suma de las cuotas redondeadas es 65,5 %, aunque la tabla muestra un total del 65,4 %. Conservo esa diferencia de redondeo y calculo un resto del 34,5 % con los pesos utilizados. No normalizo los cinco grupos al cien por cien, porque eliminaría a los demás participantes del mercado y exageraría las oportunidades de los seleccionados.

Defino alcances ilustrativos del 50 %, 75 % y 100 % sobre el volumen estimado. Son hipótesis sobre mi perímetro de oportunidad, no tasas observadas de conversión ni probabilidades de los escenarios. Multiplico matriculaciones, alcance y peso histórico. Por ejemplo, con 1.190.194,474861 turismos, alcance 0,75 y peso de MAPFRE 0,187, obtengo 166.924,775099 unidades de oportunidad ponderada. Redondeo a 166.925 al presentar.

Incluyo Línea Directa como referencia adicional por mi vinculación profesional y por su interés para contextualizar el ejercicio. Mantengo los mismos criterios de trazabilidad y prudencia que aplico al resto de entidades: mi experiencia no sustituye la evidencia documental.

Para Línea Directa utilizo por separado una referencia corporativa de 2024 de aproximadamente el 8 % de nuevas matriculaciones del segmento eléctrico e híbrido enchufable. La aplico como hipótesis a la suma BEV más PHEV–EREV. Declaro que el texto corporativo también menciona coches y motos y no demuestra equivalencia exacta con mis categorías de turismos.

Con mi selección sumo aproximadamente 288.804,10 turismos de esas dos categorías. Con alcance 0,75 y referencia 0,08, obtengo 17.328,25 oportunidades hipotéticas. No las llamo ventas futuras validadas de Línea Directa. Tampoco las sumo al reparto anterior, porque ese mercado ya está incluido entre los grupos y el resto.

![Explico mis escenarios aseguradores](diagramas/05_escenarios_seguros.png)

## Cómo plantearía la operación y la mejora

Planteo un proceso por lotes mensual, después de que ANFAC publique datos. Validaría la nueva tabla, conservaría su versión y revisaría diferencias antes de actualizar el snapshot. Después recalcularía el origen y los horizontes: si cambiara el corte, no mantendría por costumbre los horizontes tres a catorce.

Reajustaría los parámetros de las familias fijadas con las nuevas observaciones y compararía errores, sesgo y resultados por propulsión frente a la referencia estacional. Vigilaría también categorías nuevas, cambios de definición, meses ausentes y fallos de convergencia. Distinguiría deriva de los datos de deterioro del rendimiento: una puede aparecer antes de disponer del objetivo observado.

No fijo umbrales de alerta como si hubieran sido validados en una operación real. Los definiría según el uso comercial y los documentaría antes de utilizarlos. Si modificara familias o variables a partir de los errores de 2026, dejaría de presentar esa misma reserva como independiente y necesitaría nuevos periodos de evaluación.

Conservaría el snapshot, los parámetros, el código y el entorno de cada ejecución para poder recuperar una versión anterior. No he desplegado una API ni un servicio productivo: el requisito del TFM es explicar conceptualmente cómo lo haría. No incorporaría información privada para mejorar el escenario.

![Explico mi seguimiento conceptual](diagramas/06_seguimiento_conceptual.png)

## Cómo relaciono el trabajo con los conceptos del máster

| Concepto que he estudiado | Cómo lo aplico y qué debo saber explicar |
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

Mi elección de armónicos de calendario, mi configuración de suavizado y mis bandas concretas son decisiones de este proyecto. Las justifico con el código y bibliografía, en lugar de afirmar que he reproducido literalmente una práctica del curso.

## Qué puedo afirmar y qué necesito mejorar

Puedo afirmar que he implementado un proceso reproducible, con fuentes públicas identificadas, coherencia aritmética, comparación temporal, una selección congelada y explicaciones de cada predicción. Puedo mostrar que mi selección reduce el error absoluto del desglose en la reserva, aunque no mejora el total frente a una referencia sencilla.

No puedo afirmar precisión garantizada en 2027, causalidad, cobertura futura del 90 %, ranking completo primario de 2025 confirmado o ventas de pólizas por compañía validadas. Tampoco afirmo un ahorro económico real, un despliegue productivo o una revisión visual completa de los 70 PDF.

Como mejoras estudiaría más orígenes temporales y nuevas observaciones, sensibilidad de la selección a las ventanas y una búsqueda de parámetros delimitada antes de una nueva prueba. Consideraría calendario laboral u otras variables solo si conozco su valor o su escenario al predecir. No incorporaría una variable futura real que en producción todavía no podría observar.

Conservo las limitaciones para que mi defensa pueda sostenerse con evidencia. Mi conclusión no depende de que gane siempre el modelo más complejo: depende de haber formulado el problema, comparado alternativas y comunicado sus resultados de manera verificable.

## Cómo respondería preguntas del tribunal

### Por qué no he hecho un reparto aleatorio de entrenamiento y test

Porque simulo una predicción futura. Si mezclara meses, podría ajustar transformaciones o modelos con información posterior al origen. He filtrado primero por fecha y he probado que alterar el futuro no cambia mis resultados históricos.

### Por qué enero de 2027 no es mi primer paso

Porque parto de octubre de 2026. Antes de llegar a enero tengo que generar noviembre y diciembre. Mi primer mes objetivo de 2027 está a tres pasos y el último a catorce.

### Por qué no he quitado los picos de la serie

Porque un valor extremo no es automáticamente un error. He comprobado su correspondencia con la fuente. Eliminarlo solo para suavizar la curva podría borrar demanda real y mejorar artificialmente la evaluación.

### Por qué utilizo Ridge y no una red neuronal

Porque tengo un histórico corto y necesito una referencia interpretable. Ridge me permite incorporar tendencia y calendario con pocos parámetros. No he demostrado que una red fuera peor: no la he entrenado en esta comparación.

### Qué hace la penalización igual a diez

Penaliza el tamaño de los coeficientes en la escala estandarizada de mis entradas. He fijado ese valor antes de comparar; no afirmo que sea universalmente pequeño, grande u óptimo. Su efecto depende de la escala y la formulación de la función de ajuste.

### Si estandarizo por qué no afirmo que mis datos sean normales

Porque restar una media y dividir por una desviación cambia localización y escala, pero no convierte cualquier distribución en gaussiana. Utilizo el escalado para que la penalización trate las entradas de forma coherente.

### Por qué no he usado SHAP

Porque mis modelos permiten reconstruir sus predicciones directamente con componentes. He elegido explicabilidad intrínseca y muestro cada término. No afirmo haber calculado valores Shapley ni considero que una biblioteca concreta sea un fin por sí misma.

### Si no he ganado al modelo estacional por qué sigue siendo útil el trabajo

Porque he detectado que mejorar el desglose no garantiza mejorar el total. He medido ambas cosas sin ocultar el resultado desfavorable. La comparación identifica una referencia fuerte y evita justificar complejidad sin evidencia.

### Si el WAPE es del 7 coma 67 por ciento cuál es mi exactitud

No convierto ese valor en una tasa de aciertos. Mi WAPE es un cociente de errores absolutos sobre volumen observado. Estoy evaluando recuentos, no clasificando casos como correctos o incorrectos.

### Qué significan los decimales si predigo vehículos

Representan una estimación numérica que puede interpretarse como un valor medio del modelo. Mantengo precisión al calcular y agrego antes de redondear. Al comunicar presento unidades enteras sin inventar una precisión individual.

### Por qué nueve meses cubiertos no garantizan una banda válida al noventa por ciento

Porque son solo diez observaciones dependientes y ya conocía los errores puntuales al diseñar el diagnóstico. Además, los radios proceden de desarrollo usado en selección. Describo cobertura observada y no prometo cobertura futura.

### Por qué no puedo presentar mis escenarios como ventas de las aseguradoras

Porque aplico supuestos de alcance y pesos históricos por primas a matriculaciones. No he observado contratos mensuales ni conversiones por compañía y combustible. El resultado mide oportunidades bajo hipótesis, no una variable objetivo aseguradora validada.

### Por qué mantengo un resto del mercado

Porque mis cinco grupos no representan todo el mercado. Normalizarlos al cien por cien exageraría sus volúmenes hipotéticos. El resto permite conservar el volumen total incluido en mi alcance.

### Por qué separo Línea Directa

Porque su referencia se limita al segmento electrificado y su universo no está reconciliado completamente con mis turismos. Además, ya forma parte del mercado general: sumarla como un volumen adicional produciría doble recuento.

### Qué haría si aparecen datos nuevos que contradicen mi modelo

Primero comprobaría calidad y definiciones. Después mediría el error por categoría y horizonte frente a la referencia. Si cambiara el modelo usando esos datos, registraría una versión nueva y buscaría otro periodo para su evaluación independiente.

### Qué aporta mi trayectoria profesional al proyecto

Aporto más de 27 años en Línea Directa, desde la venta de pólizas hasta el liderazgo de proyectos estratégicos. Esa evolución orienta mis preguntas: qué oportunidad comercial representa el mercado, cómo cambia su composición y qué evidencia necesito antes de convertir una previsión en una decisión. La calidad de mis modelos la demuestro con datos y evaluación temporal; mi trayectoria me ayuda a interpretar su utilidad y sus límites.

### Cómo demuestro mi autoría y mi comprensión

Puedo reconstruir una cifra desde el PDF, explicar el código y repetir los cálculos y sus pruebas. Mantengo mi autoría y documento el uso de asistencia de IA para preparar código y documentación, sin atribuirme como propios los datos o bibliotecas de terceros. Revisaré personalmente la argumentación antes de la defensa.

## Cómo reproduzco la ejecución y consulto la evidencia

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

Me apoyo en ANFAC para las observaciones; en los documentos públicos de GCO y Línea Directa para los supuestos históricos; en la documentación de NumPy y Statsmodels para la implementación; y en Forecasting Principles and Practice para la interpretación del suavizado. Los conceptos de EDA, regresión, series temporales, métricas y explicabilidad se relacionan con los bloques estudiados del máster. No incorporo material docente restringido al repositorio.


<!-- pagebreak -->
## Cómo cierro y documento la reproducción técnica

El 5 de diciembre de 2026 he completado el notebook de 11 celdas en una instalación limpia local y en Google Colab, con 14 pruebas sin fallos. Regenero comparación, reserva, previsión, bandas y escenarios. Conservo el código comprobado en el commit d51b4f8 y el registro en docs/validacion_tecnica_final.json. No presento esta comprobación como una nueva evaluación estadística.

Mi entorno local utiliza Python 3.12.16; el remoto utiliza Python 3.13.18. En ambos cargo NumPy 2.5.5 y pandas 3.1.1. He resuelto una discrepancia inicial entre bibliotecas cargadas e instaladas reiniciando la sesión de Colab; el cuaderno detecta esa situación y detiene la ejecución para evitar una mezcla silenciosa.

![Evidencia 1. Capturo mi entorno real de Colab, con revisión de código y versiones cargadas después del reinicio. Fecha: 5 de diciembre de 2026.](evidencias/cierre_tecnico_2026_12_05/02_entorno_versiones_colab.png)

Conservo los PNG originales sin retocar sus píxeles. La imagen documenta una ejecución concreta, no garantiza el comportamiento de futuras versiones del servicio. No he repetido en este cierre la descarga y auditoría visual de todos los PDF: parto del snapshot público versionado y auditado previamente.

<!-- pagebreak -->
### Cómo compruebo las métricas de reserva

En Colab reconstruyo las métricas desde observaciones y predicciones. La selección obtiene MAE aproximado de 7.754,80 turismos por mes y WAPE de 7,67 %. Mantengo la referencia estacional de 6,03 % y no presento la reproducción como una mejora del total.

![Evidencia 2. Capturo el código, la tabla de reserva y el cálculo de MAE y WAPE ejecutados en Colab. Mantengo visibles las referencias comparables.](evidencias/cierre_tecnico_2026_12_05/03_metricas_reserva_colab.png)

He obtenido pequeñas diferencias de coma flotante entre plataformas. En el bloque de métricas de reserva, la diferencia absoluta máxima es 0,007703. Registro el valor completo en el informe y uso tolerancias declaradas; no modifico los resultados de referencia para hacerlos coincidir.

<!-- pagebreak -->
### Cómo compruebo los doce meses de previsión

Regenero las doce filas mensuales por propulsión y el total anual. En local obtengo 1.190.194,474861 turismos y en Colab 1.190.194,474166. Ambas ejecuciones producen 1.190.194 al redondear a unidades. Las cifras son estimaciones, no observaciones de 2027 ni pólizas vendidas.

![Evidencia 3. Capturo la tabla de enero a diciembre de 2027 y su total anual redondeado, con las etiquetas de propulsión y mes.](evidencias/cierre_tecnico_2026_12_05/04_prevision_2027_colab.png)

La mayor diferencia mensual observada es 0,000352 turismos y la mayor diferencia entre agregados anuales por serie es 0,001109. Conservo la misma selección por propulsión en ambos entornos.

<!-- pagebreak -->
### Cómo acepto la reproducción y delimito el cierre

Mi verificador regenera las cinco fases, ejecuta las 14 pruebas y compara valores con los archivos documentados. Declaro tolerancias absolutas de 0,1 en recuentos y métricas en turismos y 0,000001 en WAPE y cobertura. En Colab la mayor diferencia del diagnóstico de bandas es 0,047532, dentro de la tolerancia de recuentos. No sumo diferencias de unidades distintas para construir un indicador de calidad.

![Evidencia 4. Capturo la celda 11 completada y el informe de compatibilidad, selección idéntica, 14 pruebas y diferencias por bloque.](evidencias/cierre_tecnico_2026_12_05/06_celda_final_reproduccion_colab.png)

Con estas comprobaciones cierro el alcance técnico del proyecto 1. Mantengo mi revisión personal, los materiales audiovisuales y el envío al campus pendientes. Mi reproducción no acredita ventas, precisión futura, cobertura garantizada de bandas o un despliegue productivo. Los guiones de preparación del vídeo permanecen fuera del repositorio.


<!-- pagebreak -->
## Cómo amplío mi previsión con un escenario económico posterior al 29N

Soy Araceli Fradejas Muñoz. Amplío mi trabajo el 5 de diciembre de 2026 con información pública posterior al corte de datos de octubre. Conservo la previsión y la evaluación congeladas; añado una capa de análisis de escenarios, sin reentrenar ni modificar retrospectivamente mi reserva.

### Qué dos escenarios comparo

**Escenario 1, mi previsión estadística original.** Mantengo 1.190.194 turismos nuevos estimados en 2027 y su estacionalidad y desglose por propulsión. No lo denomino «sin política» ni «continuidad del anterior Gobierno»: el histórico ya refleja políticas, precios y expectativas, sin identificar sus efectos por separado.

**Escenario 2, condicionado a medidas y transmisión económica posteriores al 29N.** Exploro cambios de demanda neta y calendario sobre esa base. No asigno una cifra central al efecto de PP o Vox, ni probabilidad de coalición. Los porcentajes de la tabla son valores elegidos para estudiar sensibilidad; no proceden de una estimación econométrica, del programa electoral o de una ley aprobada.

He contrastado la victoria electoral del PP y la información publicada sobre contactos para formar Gobierno. Distingo resultado electoral, acuerdo de Gobierno, aprobación normativa y efecto económico: no son el mismo acontecimiento ni comparten necesariamente fecha. Conservo como referencia [la información de RTVE de 2 de diciembre sobre los contactos](https://www.rtve.es/noticias/20261202/pp-vox-reconocen-contactos-apelan-discrecion-negociacion-tenemos-buscar-formula/17340446.shtml) y [los plazos publicados por EFE el 4 de diciembre](https://efe.com/espana/2026-12-04/pp-negociaciones-vox-formacion-gobierno/). No doy por aprobado un programa conjunto.

### En qué propuestas públicas me apoyo

Descargo los dos PDF oficiales, identifico sus hashes y contrasto visualmente las páginas que utilizo. Mantengo los originales en mi investigación local y publico sus referencias y localizadores en `hipotesis_escenario_postelectoral_v1.json`. No convierto el lenguaje valorativo de los partidos en una conclusión de mi análisis.

| Mi fuente | Qué propuesta identifico | Qué canal económico examino |
| --- | --- | --- |
| PP, página PDF 47, medidas 177–180 | Rebajas y actualización de parámetros del IRPF, alivio fiscal para jóvenes y alimentos básicos | Posible renta disponible adicional, condicionada al diseño y la entrada en vigor |
| PP, páginas 43 y 47, medidas 155 y 184 | Cuenta vinculada a primera vivienda y tratamiento fiscal del ahorro | Posible destino del dinero a vivienda o inversión, que compite con comprar coche |
| Vox, página PDF 9, medida 2 | Reducción de IRPF, IVA y otros tributos, con atención a familias | Posible cambio de renta y costes, sin convertirlo en una rebaja individual calculada |
| Vox, páginas PDF 11–12, medida 8 | Revisión de normas sobre combustión y CO2, y propuestas energéticas | Expectativas sobre tecnología y coste de uso; no equivale a un cambio normativo efectivo en 2027 |
| Vox, página PDF 51, medida 94 | Apoyo para adquirir vehículos por necesidades familiares | Posible incentivo de compra; el pasaje no fija ayuda por vehículo ni una respuesta de ventas |

Consulto [el programa oficial del PP](https://www.pp.es/wp-content/uploads/2026/11/PROGRAMA-ELECTORAL-PP-2026-RECONSTRUCCION-NACIONAL.pdf) y [el programa oficial de Vox](https://www.voxespana.es/wp-content/uploads/2026/11/Programa-completo-A5-1.pdf). No sumo sus propuestas como si fueran un presupuesto aprobado. Para cuantificar necesitaría beneficiarios, bases fiscales, importes, financiación y calendario efectivo. No concluyo que haya una rebaja de impuestos igual para todos los hogares.

### Cómo razono sobre renta, ahorro y compra de vehículos

Distingo **ahorro fiscal** —menos impuestos pagados— de **ahorro de los hogares** —parte de su renta disponible que no consumen—. En términos contables, Yd = C + S y, por tanto, ΔS = ΔYd − ΔC. Una subida de renta puede elevar simultáneamente consumo y ahorro; no demuestra que la compra de coches aumente en el mismo porcentaje.

No tomo más ahorro agregado como señal automática de más matriculaciones. Puede reflejar acumulación para una entrada, prudencia ante riesgos, inversión financiera o futura vivienda. Reducir deuda también cambia la posición financiera del hogar. La compra de un coche es un gasto duradero, discontinuo y a menudo financiado: importan renta esperada, riqueza, empleo, acceso a crédito, coste de financiación y precio neto del vehículo.

El [Banco de España, artículo del 28 de enero de 2025](https://www.bde.es/wbe/es/publicaciones/analisis-economico-investigacion/boletin-economico/2025t5-articulo-01-algunos-factores-explicativos-de-la-debilidad-del-consumo-de-los-hogares-despues-de-la-pandemia.html), documenta heterogeneidad de hogares y debilidad del gasto real en duraderos, incluidos automóviles, después de la pandemia. Utilizo esa evidencia como contexto, no como una elasticidad para este cambio político. El [BCE, recuadro sobre consumo, ahorro e incertidumbre de 2026](https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesBCE/BoletinEconomicoBCE/2026/Fich/bebce2601-2.pdf#page=15), explica el canal de ahorro precautorio con datos de la zona del euro; no traslado sus diferencias observadas a nuevas matriculaciones españolas como efecto causal.

Examino mecanismos con signos contrapuestos: renta disponible y ayudas podrían favorecer la compra; incertidumbre, espera de incentivos o mayor atractivo de ahorrar podrían aplazarla. El efecto neto depende también de cómo se financien las medidas y de qué hogares las reciban. Los tipos de crédito no se deducen del nombre del partido. No presupongo una bajada de financiación, energía o precios del coche.

Mi base incluye turismos de particulares, empresas y alquiler. Una mejora de renta familiar no afecta automáticamente a todos los canales por igual. Si dispusiera de parámetros, plantearía una aproximación como: impacto de mercado ≈ cuota de particulares × elasticidad-renta × variación de renta real, más efectos de precio, crédito, flotas, oferta y expectativas, evitando solapamientos. No he estimado esos componentes ni la cuota de exposición pertinente en esta ampliación y no les asigno valores para simular una precisión inexistente.

### Cómo calculo mi sensibilidad sin cambiar el modelo

Para el mes t y la propulsión k parto de mi previsión B(t,k). Defino δ como variación hipotética **neta del volumen de mercado**, no de la renta; λ(t) como transmisión de 0 a 1; y r(k) como peso relativo de composición. Calculo:

V(t) = suma_k B(t,k) × [1 + λ(t) × δ].

W(t,k) = B(t,k) × [(1 − λ(t)) + λ(t) × r(k)].

V(t,k) = V(t) × W(t,k) / suma_k W(t,k).

Así conservo el total mensual y evito crear vehículos al redistribuir tecnologías. Por defecto fijo todos los pesos r(k) en uno: no tengo una estimación defendible de qué cuota ganaría gasolina, diésel, BEV, PHEV, HEV, gas o hidrógeno por el cambio político. Mantengo el desglose original y permito pesos alternativos en una configuración explícita, con normalización. Un efecto favorable al motor de combustión no demuestra por sí solo mayor volumen total; podría reducir la urgencia de sustituir un coche antiguo.

Exploro δ de −5 %, −2 %, 0 %, +2 % y +5 %. Son magnitudes simétricas de sensibilidad y **no límites de un intervalo de confianza ni escenarios equiprobables**. Comparo transmisión durante todo 2027 con transmisión solo entre julio y diciembre. No predigo que una ley se apruebe o cobre en julio: utilizo ese perfil para mostrar cuánto importa el retraso.

Mi cálculo no reproduce anticipaciones con signo contrario antes y después de una medida, efectos distintos por renta o un equilibrio macroeconómico completo. No afirmo haber estimado crecimiento del PIB, ahorro nacional o elasticidades causales. Esta ampliación sirve para cuantificar qué ocurriría **si** se produjera un cambio neto de demanda de determinado tamaño.

### Qué cifras obtengo bajo esos supuestos

Redondeo a turismos para leer la tabla; conservo decimales en los archivos reproducibles. Muestro sensibilidades dentro del segundo escenario, no cinco nuevas previsiones políticas.

| Mi transmisión supuesta | Mi cambio neto supuesto en meses activos | Turismos anuales condicionados | Diferencia frente a mi base |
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

Si el cambio neto fuera +2 % durante todo el año, obtendría 1.213.998 turismos, unos 23.804 más. Si esa misma intensidad solo afectara a julio–diciembre, obtendría 1.201.516, unos 11.321 más. La diferencia no es exactamente la mitad porque mantengo la estacionalidad de las matriculaciones. Estos resultados no afirman que una rebaja del IRPF cause un +2 % de ventas.

![Comparo sensibilidades de impacto y calendario; no represento probabilidades ni efectos electorales estimados.](figures/sensibilidad_postelectoral_2027.png)

Para desviarme aproximadamente 10.000 turismos de mi base anual necesitaría un cambio neto de mercado de alrededor de 0,84 % si actuara todo el año. Ese umbral resulta útil para defender la relevancia de una medida, pero no demuestra que el programa vaya a producirlo.

### Cómo traslado la sensibilidad al ejercicio asegurador

Mantengo los pesos históricos por primas de 2024 y las fracciones de alcance 50 %, 75 % y 100 %. Multiplico volumen condicionado × alcance × peso histórico. No actualizo cuotas de las compañías en función de preferencias políticas ni convierto oportunidades en nuevas pólizas observadas.

Mantengo Línea Directa separada, aplicando la hipótesis histórica del 8 % al segmento BEV y PHEV/EREV y evitando sumarla otra vez al mercado repartido. Si cambiara la composición, ese ejercicio podría moverse de forma distinta al total. Los límites de denominador y comparabilidad documentados en mi escenario asegurador siguen vigentes.

Conservo los desgloses por siete propulsiones, las tablas de grupos y el ejercicio separado de Línea Directa en `resultados_escenario_postelectoral_v1.json` y en los CSV locales generados. No sustituyo mis tablas originales: identifico expresamente esta ampliación condicionada.

### Cómo lo reproduzco y qué he validado

Ejecuto desde la raíz del repositorio:

```bash
python src/escenarios_politicas.py
python -m unittest discover -s tests -q
```

Guardo el hash del CSV base, de la configuración y del código. Añado cuatro pruebas que comprueban ausencia de efecto sin transmisión, conservación del total al cambiar mezcla, impacto parcial y rechazo de parámetros inválidos. Con las catorce originales obtengo dieciocho pruebas superadas. Reproduzco también mi cálculo anterior para verificar que conservo selección, métricas y previsiones; no vuelvo a seleccionar modelos con información posterior a la reserva.

No añado un indicador «PP/Vox» como si hubiese aprendido su efecto de 2027: el histórico termina en octubre de 2026 y no contiene observaciones posteriores a estas elecciones. Para estimar causalidad necesitaría datos, controles y una estrategia de identificación, además de evaluar estabilidad y posibles efectos de anticipación. Una variable exógena necesita valores futuros o escenarios explícitos; el programa electoral no proporciona por sí solo esos valores.

Mantengo la versión técnica original identificada con su etiqueta `tfm1-v1.0.0` y presento este análisis como ampliación posterior. No afirmo que haya mejorado MAE, RMSE o WAPE, ni que la sensibilidad sea una nueva previsión estadística validada.

Conservo mi flujo Mermaid editable en docs/escenario_postelectoral_2027.md. Vinculo programas [PE01–PE02], evidencia económica [PE03–PE04] y contexto de negociación y resultados [PE05–PE07] con el registro bibliográfico detallado que incorporo después de mis referencias generales. Identifico mis porcentajes y calendarios propios como [H01].

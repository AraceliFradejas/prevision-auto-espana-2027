# Previsión de matriculaciones de turismos en España para 2027

Araceli Fradejas Muñoz

Máster de Data Science con IA de BIG school

## Resumen

En este trabajo estimo las matriculaciones mensuales de turismos nuevos en España durante 2027, con un desglose de siete tecnologías de propulsión y un proceso de cálculo reproducible. Parto de 70 meses de información pública de ANFAC, de enero de 2021 a octubre de 2026.

Comparo dos referencias sencillas, una regresión Ridge con calendario y un modelo de suavizado exponencial con tendencia amortiguada y estacionalidad aditiva.

Para cada propulsión selecciono un método con los datos de desarrollo de 2024 y 2025. Una vez fijada la selección, la evalúo en enero–octubre de 2026 sin modificarla a la vista de sus resultados.

La reserva ofrece dos resultados distintos:

- **Total del mercado:** obtengo un WAPE del 7,67 %, frente al 6,03 % de la referencia estacional. Mi selección no mejora esa referencia.
- **Desglose por propulsión:** reduzco un 7,48 % la suma de errores absolutos.

Presento ambos porque responden a necesidades de planificación diferentes.

He generado estimaciones de 2027, explicaciones numéricas de sus componentes, bandas empíricas orientativas y escenarios de oportunidad aseguradora. No he entrenado un modelo de ventas de pólizas por compañía, porque no dispongo de una serie pública mensual suficiente para hacerlo. Utilizo únicamente información pública y separo las observaciones, las predicciones y las hipótesis de negocio.

Las decisiones metodológicas se apoyan en ejemplos numéricos de la ejecución. Los archivos JSON y CSV conservan las cifras completas y permiten comprobar los resultados junto con el código.

## Motivación y trayectoria profesional

He elegido el seguro de Autos por mi trayectoria de más de 27 años en Línea Directa. Empecé vendiendo pólizas y he evolucionado hasta liderar proyectos estratégicos, con responsabilidades relacionadas con negocio, transformación digital y experiencia de cliente.

Esa combinación de experiencia comercial y colaboración con tecnología explica mi interés por aplicar Data Science a un problema del sector.

Desde la venta de pólizas aprendí a valorar qué representa una oportunidad para quien debe atenderla. Al liderar proyectos incorporé otra perspectiva: qué decisión permite tomar un resultado y con qué evidencia puedo sostenerlo. Por eso distingo matriculaciones, oportunidades y pólizas durante todo el estudio: cada magnitud responde a una pregunta distinta.

Planteo este trabajo como un proyecto académico personal. Utilizo mi experiencia para formular preguntas y valorar la utilidad de las respuestas; todos los datos y documentos que incorporo proceden de fuentes públicas. No atribuyo a Línea Directa la promoción, aprobación ni validación del proyecto.

## Objetivo y alcance del estudio

Quiero anticipar el volumen y la composición de la demanda asociada a vehículos nuevos para orientar la planificación comercial del seguro de Autos. Me interesa distinguir el tamaño total del mercado de su distribución por propulsión: una estimación correcta del total puede ocultar errores relevantes entre eléctricos, híbridos y vehículos de combustión.

Defino como variable objetivo el número mensual de matriculaciones. Abordo el problema como una previsión de series temporales y comparo también una formulación de regresión basada en tiempo y calendario. El objetivo es estimar un volumen; no clasifico personas según su probabilidad de contratar un seguro.

El impacto que puedo medir es la calidad de la planificación en unidades de vehículos. Puedo calcular cuántas unidades de error absoluto reduzco o aumento y cómo se modifica un escenario al cambiar su alcance.

No puedo demostrar ingresos incrementales, beneficio, retorno de una campaña o ahorro real sin datos adicionales sobre precios, costes, conversiones y decisiones ejecutadas.

Desde mi experiencia, utilizaría el resultado para plantear preguntas sobre el calendario de actividad comercial y la composición del mercado por propulsión. Antes de convertirlo en una decisión de capacidad o de campaña, necesitaría validar la relación entre ese mercado y la demanda efectivamente atendida.

El TFM permite fundamentar esa conversación con datos públicos, sin atribuirle un impacto económico que no he medido.

Organizo el análisis en tres niveles:

- Observo las matriculaciones históricas que recogen las fuentes públicas.
- Estimo su evolución futura con los modelos seleccionados.
- Exploro oportunidades aseguradoras con supuestos de alcance y reparto.

Mantengo separados estos niveles para no presentar el último como una previsión validada de pólizas.

## Fuentes de información

Antes de comparar modelos necesito tener claro qué estoy contando. Una cifra de vehículos puede incluir segmentos distintos, y un cambio en el modo de agrupar propulsiones puede parecer una variación del mercado. Por eso empiezo por fijar la fuente, el ámbito de turismos y las definiciones que mantendré durante toda la serie.

Esta decisión condiciona lo que después puedo interpretar como crecimiento o cambio de composición.

He utilizado las tablas nacionales de turismos por fuente de energía publicadas por ANFAC. En los informes aparece la elaboración de datos por IEA a partir de información de DGT. Selecciono la tabla de turismos y no el total de vehículos, porque este último puede incluir comerciales, industriales, autobuses u otros segmentos.

Para cada mes guardo el enlace oficial al PDF, la fecha de consulta, la página de la tabla y un hash SHA256. El hash identifica el contenido binario descargado: si cambia, sé que debo revisar la versión. No demuestra por sí solo que el documento sea verdadero ni que sea la primera versión publicada.

He contrastado programáticamente las cifras de los 70 PDF conservados. He comprobado que coinciden el mes y el año de la columna, que están presentes las categorías originales y que su suma coincide con el total mensual.

También he revisado visualmente una muestra de tablas; no presento esa muestra como una revisión visual de las 70 páginas.

Para los escenarios aseguradores me apoyo en dos documentos públicos adicionales: una tabla histórica de grupos de Autos de 2024 incluida en un folleto de GCO que cita ICEA, y una referencia corporativa de Línea Directa sobre su segmento electrificado en 2024. Identifico sus periodos y limitaciones.

Mantengo pendiente la tabla primaria completa de grupos de 2025 y no presento la de 2024 como un ranking vigente.

He consultado la documentación oficial de las bibliotecas y bibliografía de previsión para justificar la implementación. Utilizo el material del máster como apoyo de estudio conceptual, sin copiar sus notebooks, transcripciones o documentos docentes al repositorio público.

## Unidad de análisis y preparación de los datos

Trabajo con una observación por mes y propulsión: periodo mensual, categoría y número de matriculaciones. Añado la URL, la página y el hash del PDF para poder seguir el origen de cada cifra. Utilizo estos campos como referencias de auditoría, no como variables predictoras.

He armonizado once categorías originales en siete grupos estables. Mantengo los recuentos originales para poder revisar la transformación. No utilizo los subtotales históricos de BEV y PHEV sin comprobar sus definiciones, porque el tratamiento de EREV cambia entre publicaciones.

| Categoría armonizada | Categorías que sumo desde el origen |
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

No he encontrado meses ausentes en el periodo reunido. No he imputado valores ni eliminado picos por su aspecto visual. Distingo una observación rara de un error: una caída mensual puede ser información real del mercado.

Si faltara una categoría o no cuadrara una suma, detendría el proceso para revisar la fuente en lugar de completar el dato con una estimación no identificada.

He conservado pequeñas diferencias entre la suma de documentos mensuales y el acumulado de diciembre. Por ejemplo, en 2025 sumo 1.148.581 vehículos en los documentos mensuales y encuentro 1.148.650 en el acumulado publicado. La diferencia es −69.

No conozco una causa verificada para cada diferencia, por lo que no reparto esos 69 vehículos entre meses para forzar una igualdad.

## Análisis exploratorio de las series

En la exploración aplico los conceptos de EDA, limpieza, agregación y visualización. Trato la propulsión como una categoría nominal y el mes como una variable temporal ordenada. De este modo evito introducir una distancia artificial entre categorías mediante códigos numéricos.

En el histórico observo cambios de nivel y de composición. No afirmo que una subida sea consecuencia de una ayuda, un precio o una campaña sin incorporar evidencia adicional. Un gráfico describe una asociación temporal; no identifica automáticamente una causa.

Distingo estacionalidad de estacionariedad. Con estacionalidad me refiero a patrones que se repiten con un periodo, por ejemplo doce meses. Con estacionariedad me refiero a propiedades de un proceso que se mantienen en el tiempo bajo determinados supuestos. Una serie puede ser estacional y cambiar de tendencia.

No he realizado una prueba ADF ni afirmo haber demostrado estacionariedad.

Mis 490 registros no equivalen a 490 meses independientes: tengo 70 periodos y varias series relacionadas por el mismo mercado. Esta diferencia importa al valorar la cantidad de evidencia disponible. Tampoco completo diciembre de 2026 con un dato inventado para disponer de años enteros.

![Evolución mensual de las matriculaciones por propulsión](figures/historico_memoria.png)

La evolución muestra un cambio en la composición del mercado: los híbridos no enchufables ganan volumen y el diésel pierde peso. BEV y PHEV–EREV también crecen respecto al inicio del periodo. Por ello, modelo cada propulsión por separado; proyectar únicamente el total ocultaría necesidades comerciales diferentes.

Estas curvas describen el pasado. Para valorar la capacidad predictiva utilizo después meses que no intervienen en el ajuste ni en la selección del modelo.

## Diseño del proceso

Para que el resultado pueda revisarse, organizo el trabajo de modo que cada fase tenga una entrada y una salida identificables. Si aparece una diferencia en la previsión, necesito poder averiguar si procede del dato, de su preparación, del método elegido o de un supuesto posterior.

Esta separación también permite conservar la previsión base al ampliar el estudio con escenarios.

Divido el proceso en fases que puedo ejecutar y revisar por separado:

- **Auditoría:** compruebo las cifras y su procedencia.
- **Comparación:** evalúo los modelos con los periodos de desarrollo.
- **Reserva:** compruebo la selección congelada en un periodo posterior.
- **Interpretación:** reconstruyo las previsiones y examino su incertidumbre.
- **Escenarios:** aplico hipótesis de negocio sin alterar la previsión base.

Esta organización permite localizar una diferencia sin cambiar silenciosamente las demás fases.

![Fases del análisis: preparación, validación, previsión y escenarios](diagramas/01_flujo_completo.png)

Implemento la auditoría y las referencias en `src/prevision_auto.py`. Comparo candidatos en `src/comparar_modelos.py`. Evalúo la selección ya guardada en `src/evaluar_seleccion.py`. Estudio bandas en `src/incertidumbre.py` y escenarios en `src/escenarios_aseguradores.py`. Genero ejemplos de esta defensa con `src/preparar_defensa.py`.

Conservo el código editable de los seis diagramas en `docs/diagramas/` y sus versiones Mermaid en `docs/flujos_mermaid.md`. Distingo el proceso ejecutado del seguimiento que solo planteo conceptualmente.

## Entrenamiento, desarrollo y reserva temporal

Aplico validación temporal porque el orden importa. Si mezclara aleatoriamente meses pasados y futuros, podría aprender con información que no habría estado disponible al hacer la previsión. Por eso filtro las observaciones antes de calcular medias, desviaciones, coeficientes o estados del modelo.

Para desarrollo utilizo dos orígenes. Desde octubre de 2023 evalúo enero–diciembre de 2024. Desde octubre de 2024 evalúo enero–diciembre de 2025. Dispongo de 24 meses de evaluación por serie, procedentes de dos orígenes, no de 24 modelos entrenados de manera independiente.

Desde octubre de 2026, noviembre de 2026 es el horizonte uno y diciembre es el dos. Por tanto, enero de 2027 es el horizonte tres y diciembre de 2027 el catorce. Reproduzco esta distancia en desarrollo para no evaluar una tarea más fácil que la que realmente necesito resolver.

![Separación cronológica del entrenamiento, desarrollo y reserva](diagramas/02_validacion_temporal.png)

Después de seleccionar los modelos guardo la elección por propulsión y los hashes del protocolo, del snapshot y de los candidatos. Solo entonces evalúo enero–octubre de 2026 desde octubre de 2025. Esta reserva reciente permite comprobar diez meses y horizontes tres a doce.

No puedo afirmar una validación reciente de los horizontes trece y catorce porque sus observaciones todavía no estaban disponibles.

He comprobado mediante pruebas que cambiar a valores extremos los datos posteriores al origen no modifica ni el escalado ni las predicciones. También rechazo evaluar una selección con un snapshot incompatible. Estos controles comprueban riesgos concretos de fuga de información; no garantizan por sí solos que toda la metodología sea óptima.

Trabajo con documentos descargados en noviembre de 2026. Aunque corte las observaciones por mes, no dispongo de un archivo completo de primeras publicaciones que demuestre qué versión exacta habría conocido en cada fecha histórica. Declaro esta limitación de la simulación retrospectiva.

## Modelos de referencia

Antes de añadir complejidad necesito una respuesta sencilla con la que comparar. En un mercado con patrones de calendario, una previsión que repite el mes equivalente puede ser una referencia exigente.

Incluirla me permite valorar si la tendencia y la regularización aportan algo al uso que planteo, en lugar de considerar mejor un método por ser más elaborado.

Mi primera referencia repite el último valor conocido en el origen para todos los meses futuros. Es útil como comparación mínima: si un modelo complejo no la mejora, necesito justificar su utilidad. No presupone una repetición anual ni aprende una tendencia.

La segunda referencia repite el último valor conocido del mismo mes del año. Por ejemplo, para enero de 2027 utiliza enero de 2026. Para noviembre de 2027 no utiliza noviembre de 2026 porque ese dato era futuro desde octubre de 2026: retrocede hasta noviembre de 2025. El mismo principio se aplica a diciembre.

He programado ese retroceso de doce en doce meses hasta encontrar un mes conocido en el origen. Esta regla evita un error frecuente cuando el horizonte supera un año. No relleno noviembre de 2026 con su valor real durante el backtest y después lo utilizo indirectamente para predecir noviembre de 2027.

En desarrollo, la referencia estacional reduce el MAE del mercado total de 15.619,46 a 10.720,08 vehículos mensuales, un 31,37 %. Sin embargo, empeora el MAE frente al último valor en cinco categorías. Este resultado me llevó a comparar métodos que pudieran recoger tendencia, sin descartar la referencia sencilla.

## Regresión Ridge con variables de calendario

Con este método quiero representar una evolución gradual y un patrón anual utilizando entradas conocidas al hacer la previsión. El tiempo y el calendario cumplen ese requisito: puedo calcularlos para 2027 sin observar matriculaciones futuras.

Evito introducir renta, precios o ayudas como si conociera sus valores futuros, porque necesitaría datos adicionales y escenarios explícitos para utilizarlos correctamente.

Elijo una regresión regularizada que pueda explicar término a término. Con un histórico corto, me interesa mantener una estructura acotada y comprobar su utilidad frente a las referencias. Fijo la penalización antes de comparar; no sostengo que ese valor sea óptimo.

Así puedo atribuir los resultados al procedimiento registrado y conservar la reserva para su evaluación.

Con Ridge aplico regresión lineal múltiple, estandarización y regularización L2 para estimar un recuento. Su formulación me permite reconstruir la predicción a partir de las entradas y los coeficientes.

Utilizo cinco entradas conocidas para cualquier mes futuro:

- **Tendencia:** tiempo transcurrido desde enero de 2021, expresado en años.
- **Primer armónico anual:** un seno y un coseno para representar una oscilación de doce meses.
- **Segundo armónico anual:** otro seno y coseno para permitir una forma estacional más flexible.

Estas entradas codifican calendario. No las interpreto como causas de la demanda.

En enero de 2027 han transcurrido 72 meses desde enero de 2021, por lo que mi entrada de tendencia vale seis. El seno del primer y segundo armónico vale cero, y ambos cosenos valen uno. Así evito tratar diciembre y enero como extremos numéricos arbitrariamente alejados de un calendario cíclico.

Estandarizo cada entrada con los datos de entrenamiento:

- Calculo su media y la resto a cada valor.
- Divido por la desviación típica de entrenamiento; en mi implementación utilizo divisor n.
- Reutilizo esos mismos parámetros para transformar los meses futuros.

Así cambio centro y escala sin introducir información futura. El procedimiento no convierte una distribución en normal ni elimina valores extremos.

En BEV, con entrenamiento hasta octubre de 2026, la media de la entrada de tendencia es 2,875 y su desviación 1,683766. Para enero de 2027 calculo aproximadamente 1,855958 unidades estandarizadas. Multiplico ese valor por su coeficiente y obtengo la contribución de tendencia.

En el anexo numérico muestro las cinco entradas originales, sus medias, desviaciones, valores estandarizados y contribuciones sin perder el vínculo con el código.

Ridge ajusta coeficientes minimizando la suma de errores cuadrados más una penalización sobre la suma de cuadrados de los coeficientes. Fijo la intensidad de penalización en diez antes de comparar. No he demostrado que diez sea el valor óptimo ni he realizado una búsqueda de hiperparámetros con la reserva.

Centro la matriz de entradas y la salida. Dejo el intercepto sin penalizar y lo calculo como la media del objetivo de entrenamiento. Resuelvo el sistema lineal con `numpy.linalg.solve`, sin calcular explícitamente una inversa.

La penalización ayuda a controlar el tamaño de los coeficientes y la inestabilidad, pero no garantiza generalización ni elimina automáticamente observaciones anómalas.

Para BEV en enero de 2027 parto de un intercepto de 5.455,442857. Sumo tendencia 5.249,630421, seno uno 3,719975, coseno uno −160,082693, seno dos 10,265526 y coseno dos −452,399225. Obtengo 10.106,576862 turismos.

Mantengo decimales durante el cálculo porque una predicción numérica de un recuento puede representar una estimación media; redondeo al comunicar, no antes de sumar las categorías.

Si la predicción fuera negativa, la limitaría a cero y guardaría el importe de esa corrección. No interpreto un coeficiente negativo como evidencia de una causa que reduzca las ventas. Su lectura depende de la escala, del resto de entradas y del periodo de entrenamiento.

## Suavizado exponencial con tendencia amortiguada

Comparo este enfoque con Ridge porque representa la evolución de la serie de otra manera. En lugar de ajustar una única relación entre entradas y recuentos, actualiza nivel, tendencia y estacionalidad a partir del histórico.

La amortiguación permite que la contribución de la tendencia se reduzca al alejarme del último dato, algo relevante cuando debo generar hasta catorce pasos. Lo someto a la misma evaluación temporal para comprobar si esa representación resulta útil en cada propulsión.

Aplico los conceptos de nivel, tendencia y estacionalidad de series temporales. Amplío esa base con bibliografía de previsión y la implementación oficial de Statsmodels. Distingo este desarrollo del contenido exacto de una clase: no atribuyo al curso una configuración que he fijado para mi proyecto.

En este modelo separo tres componentes:

- **Nivel:** resume la posición actual de la serie.
- **Tendencia:** recoge su evolución.
- **Estacionalidad:** representa las desviaciones periódicas de cada mes.

Utilizo componentes aditivos, expresados en unidades que se suman. La amortiguación reduce progresivamente la contribución de la tendencia al avanzar el horizonte.

Divido el objetivo por la media de entrenamiento, o por uno si esa media fuera menor. Esto estabiliza la escala numérica del ajuste. No aplico una transformación logarítmica ni cambio la definición del objetivo. Restauro las unidades de vehículos después de predecir.

Fijo un periodo estacional de doce meses, inicialización estimada, tendencia aditiva y amortiguación. Statsmodels optimiza los parámetros de suavizado y los estados iniciales utilizando los datos del entrenamiento. Esa estimación interna de parámetros no equivale a seleccionar familias o hiperparámetros con la reserva. Rechazo un ajuste si no converge o produce valores no finitos.

Para un horizonte h sumo el nivel final, la tendencia final multiplicada por la suma de los factores de amortiguación de los pasos uno a h y el componente estacional correspondiente. Cuanto más pequeño sea el factor de amortiguación dentro de su intervalo operativo, antes se reduce el crecimiento adicional atribuido a la tendencia.

En gasolina, enero de 2027 corresponde al horizonte tres. Mi explicación parte de un nivel de 21.396,932373, suma una contribución amortiguada de −270,452727 y añade la contribución estacional de −9.119,660514. Obtengo 12.006,819132 turismos. Compruebo que la suma reconstruye la predicción que devuelve la biblioteca dentro de la tolerancia numérica.

![Cálculo de las predicciones con Ridge y suavizado exponencial](diagramas/03_calculo_prediccion.png)

## Comparación y selección de modelos

La mezcla del mercado cambia de forma desigual entre propulsiones. Por eso comparo las mismas alternativas para cada serie y permito una selección distinta por categoría, en lugar de imponer un único método al conjunto.

Esa decisión tiene una consecuencia que debo comprobar: la mejor composición por categorías no tiene por qué producir el menor error en el total, porque los errores pueden compensarse al agregarlos.

Comparo los cuatro métodos para cada una de las siete series. Obtengo 28 combinaciones método–propulsión y las evalúo desde los dos orígenes de desarrollo. En los métodos estimados ajusto únicamente con datos anteriores a cada origen; en las referencias aplico su regla sin estimar coeficientes.

Selecciono por categoría el menor MAE de los 24 meses de desarrollo. Elijo MAE porque expresa el error en vehículos y facilita su interpretación en una planificación de volumen. Conservo también RMSE, WAPE y sesgo para no reducir la comparación a una sola perspectiva.

He fijado mis candidatos en el commit 02b5d52 y he congelado la selección antes de evaluar la reserva en ed8eed0. Conservo los hashes en `docs/seleccion_modelos_v1.json`. Estos registros muestran el orden de mis decisiones; no sustituyen una revisión metodológica.

En desarrollo selecciono suavizado amortiguado para gasolina, HEV, gas e hidrógeno, y Ridge para diésel, BEV y PHEV–EREV. En esta primera versión no he probado SARIMA, Prophet, bosques, boosting o redes neuronales. Puedo describirlos como alternativas futuras, pero no presento comparaciones que no he ejecutado.

Solo dispongo de dos orígenes de desarrollo. Por eso una pequeña diferencia de MAE puede ser inestable. No aseguro que el ganador de esa muestra sea el mejor método universal ni que un algoritmo complejo tenga más mérito académico por su complejidad.

## Métricas de evaluación

Para planificar volumen necesito interpretar el error en vehículos y compararlo con el tamaño del mercado. Utilizo MAE como criterio de selección y lo acompaño de otras tres medidas:

- **MAE:** desviación absoluta media, en vehículos.
- **RMSE:** medida que da más peso a los errores grandes.
- **WAPE:** error absoluto en relación con el volumen observado.
- **Sesgo:** indica si tiendo a sobreestimar o subestimar.

El siguiente ejemplo permite reconstruir las métricas a partir de los errores de la reserva.

Defino el error como predicción menos observado. Un error positivo significa sobreestimación y uno negativo significa subestimación. El sesgo es la media de esos errores con signo: me ayuda a identificar una desviación sistemática, pero puede ocultar compensaciones.

Calculo MAE sumando los errores absolutos y dividiendo por el número de meses. Así mido la desviación media en vehículos sin permitir que un error positivo cancele uno negativo. Calculo RMSE elevando al cuadrado los errores, promediándolos y tomando su raíz.

Esta segunda métrica penaliza con más fuerza los errores grandes y vuelve a expresarse en vehículos.

Calculo WAPE dividiendo la suma de errores absolutos entre la suma de matriculaciones observadas. Para comunicarlo como porcentaje multiplico por cien. Si la suma observada fuera cero, no publicaría un cero ficticio: declararía la métrica no definida.

No interpreto un WAPE del 7,67 % como una exactitud del 92,33 %, porque no estoy contando aciertos y fallos de clasificación.

<!-- equation:mae -->
<!-- equation:rmse -->
<!-- equation:wape -->

Para reconstruir las métricas del total en los diez meses de reserva, parto de 77.548,041763 unidades de error absoluto y 1.010.545 matriculaciones observadas. Calculo:

- **MAE:** divido 77.548,041763 entre diez y obtengo 7.754,804176 vehículos por mes.
- **WAPE:** divido la misma suma entre 1.010.545 y multiplico por cien. Obtengo 7,673883 %.
- **RMSE:** parto de una suma de errores cuadrados de 1.001.084.294,294691; la divido entre diez y tomo la raíz. Obtengo 10.005,420003.

El sesgo medio del total es −5.172,915673 vehículos mensuales. Por tanto, en promedio subestimo el total en esta reserva. Eso no significa que todos los meses tengan error negativo: en el anexo presento los diez errores individuales para poder verificarlo.

## Resultados del total y del desglose por propulsión

Mi total se calcula sumando las predicciones de las categorías. Este enfoque de abajo arriba, o bottom up, garantiza coherencia aritmética. No ajusto después un total diferente y lo reparto sin explicar cómo.

Sin embargo, el error absoluto del total no equivale a sumar los errores absolutos de las categorías. En un ejemplo didáctico, si sobreestimo gasolina en diez y subestimo BEV en diez, el error total es cero, pero acumulo veinte unidades de error en la composición.

Este ejemplo ilustra una propiedad aritmética, no es una observación adicional del dataset.

En la reserva real, mi selección obtiene MAE total de 7.754,80 frente a 6.095,20 de la referencia estacional. Por tanto, empeoro el total. Al sumar los errores absolutos de cada propulsión antes de agregarlos, paso de 226.068 unidades de error en diez meses con la referencia a 209.150,76 con mi selección.

Reduzco aproximadamente 16.917,24 unidades, un 7,48 %.

La segunda medida puede ser útil para planificar recursos diferenciados por propulsión. Aun así, no demuestra que una campaña real vaya a vender más seguros ni que ese ahorro de error equivalga a euros. No elijo retrospectivamente la medida que me favorece: presento juntas la ganancia de composición y la pérdida de precisión total.

![Matriculaciones observadas y predicciones en la reserva temporal](figures/reserva_memoria.png)

## Interpretación de las predicciones

Relaciono esta fase con explicabilidad global y local. En una regresión lineal puedo explicar la predicción local mediante el intercepto y la contribución de cada entrada estandarizada. En el suavizado exponencial puedo mostrar nivel, tendencia y estación. Estas descomposiciones son exactas respecto a la forma del modelo, salvo redondeo y tolerancias numéricas.

No he ejecutado SHAP, LIME o PDP en esta versión. He utilizado explicabilidad intrínseca porque la estructura de los modelos permite reconstruir el cálculo. No presento mis contribuciones como valores Shapley.

Para resumir 2027 calculo la media del valor absoluto de cada contribución durante sus doce meses. Excluyo el intercepto o nivel y la corrección de no negatividad.

Los componentes dominantes en dos ejemplos son:

- **BEV:** la tendencia, con una contribución absoluta media aproximada de 6.019,58 turismos.
- **Gasolina:** la estacionalidad, con 5.625,79 turismos.

Conservo las siete series en el anexo numérico. Esta medida describe los componentes del modelo: no mide causalidad ni cuánto empeoraría al retirar una variable.

Tampoco comparo coeficientes de modelos diferentes como si sus unidades y escalas fueran idénticas. Incluso dentro de Ridge, una contribución local depende tanto del coeficiente como del valor de la entrada.

Puedo explicar por qué una predicción es mayor en un mes según el modelo; no puedo concluir que cambiar el mes o intervenir sobre una variable cause un aumento comercial.

Esta descomposición permite explicar el valor de cada término del modelo. La interpreto como una explicación del cálculo, sin atribuirle causalidad ni comportamientos de clientes que no he observado.

## Bandas empíricas e incertidumbre

Construyo las bandas a partir de los 24 errores absolutos de desarrollo de la selección congelada:

- Ordeno los errores de menor a mayor.
- Calculo (n + 1) × 0,90: con n = 24 obtengo 22,5.
- Redondeo hacia arriba y tomo el error de la posición 23 como radio.
- Sumo y resto ese radio a cada previsión, limitando el extremo inferior a cero.

El resultado es una banda empírica orientativa. Su interpretación y sus límites se explican a continuación.

Este cálculo usa un estadístico de orden, relacionado con cuantiles y percentiles. No asigno automáticamente una interpretación probabilística válida. He usado la misma fase de desarrollo para seleccionar modelos y construir los radios, hay dependencia temporal y pueden cambiar las distribuciones. Estas circunstancias impiden prometer una cobertura futura del 90 %.

Además, ya conocía los errores puntuales de 2026 al diseñar el diagnóstico de bandas. Aunque no he ajustado el radio con esos errores, no presento la cobertura como una nueva validación independiente. Describo que el total queda dentro en nueve de diez meses y BEV en siete de diez.

Diez observaciones permiten variaciones grandes y no sostienen una garantía.

Calculo una banda propia para el total con sus errores agregados. No sumo bandas marginales para presentar una banda conjunta ni sumo extremos mensuales para afirmar un intervalo anual.

Agrupo horizontes porque solo tengo dos errores de desarrollo por horizonte; con este criterio no dispongo de una banda finita fiable del 90 % al calibrar separadamente con solo dos valores.

![Evaluación del error y construcción de las bandas empíricas](diagramas/04_metricas_y_bandas.png)

## Escenarios de oportunidad aseguradora

Mi trayectoria comercial me lleva a preguntar qué podría significar el mercado estimado para el seguro de Autos. Para predecir pólizas por compañía necesitaría:

- Contratos mensuales observados.
- Tasas de conversión.
- Un desglose comparable por propulsión.

No dispongo de una serie pública suficiente con esos datos. Por eso planteo una simulación con pesos y alcances explícitos, útil para explorar sensibilidad y distinta de una previsión validada de ventas.

He mantenido dos bases de matriculaciones para 2027: mi referencia estacional y mi selección por propulsión. La primera suma 1.207.681 turismos y la segunda aproximadamente 1.190.194. No trato su diferencia como un intervalo de confianza. Son resultados de dos métodos y no sé todavía cuál se aproximará más a los datos futuros.

Para los grupos utilizo una referencia histórica pública de 2024: MAPFRE 18,7 %, Grupo Mutua Madrileña 17,8 %, Allianz 12,4 %, Generali 8,9 % y Grupo AXA 7,7 %. Proceden de primas del ramo de Autos y no de nuevas pólizas de turismos.

Aplico esos porcentajes solo como pesos hipotéticos uniformes, sin atribuirles diferencias de calendario o combustible que no he medido.

La suma de las cuotas redondeadas es 65,5 %, aunque la tabla muestra un total del 65,4 %. Conservo esa diferencia de redondeo y calculo un resto del 34,5 % con los pesos utilizados.

No normalizo los cinco grupos al cien por cien, porque eliminaría a los demás participantes del mercado y exageraría las oportunidades de los seleccionados.

Defino alcances ilustrativos del 50 %, 75 % y 100 % del volumen estimado. Son hipótesis sobre el perímetro de oportunidad, no conversiones observadas ni probabilidades.

Para el ejemplo de MAPFRE utilizo:

- Previsión total: 1.190.194,474861 turismos.
- Alcance supuesto: 0,75.
- Peso histórico: 0,187.

Multiplico las tres cifras y obtengo 166.924,775099 unidades de oportunidad ponderada. Al comunicar el resultado redondeo a 166.925.

Incluyo Línea Directa como referencia adicional por mi vinculación profesional y por su interés para contextualizar el ejercicio. Mantengo los mismos criterios de trazabilidad y prudencia que aplico al resto de entidades: mi experiencia no sustituye la evidencia documental.

Para Línea Directa utilizo por separado una referencia corporativa de 2024 de aproximadamente el 8 % de nuevas matriculaciones del segmento eléctrico e híbrido enchufable. La aplico como hipótesis a la suma BEV más PHEV–EREV. Declaro que el texto corporativo también menciona coches y motos y no demuestra equivalencia exacta con mis categorías de turismos.

Con mi selección sumo aproximadamente 288.804,10 turismos de esas dos categorías. Con alcance 0,75 y referencia 0,08, obtengo 17.328,25 oportunidades hipotéticas. No las llamo ventas futuras validadas de Línea Directa. Tampoco las sumo al reparto anterior, porque ese mercado ya está incluido entre los grupos y el resto.

![Conversión de matriculaciones previstas en escenarios de oportunidad aseguradora](diagramas/05_escenarios_seguros.png)

## Propuesta de actualización y seguimiento

Planteo un proceso por lotes mensual, después de que ANFAC publique datos. Validaría la nueva tabla, conservaría su versión y revisaría diferencias antes de actualizar el snapshot. Después recalcularía el origen y los horizontes: si cambiara el corte, no mantendría por costumbre los horizontes tres a catorce.

Reajustaría los parámetros de las familias fijadas con las nuevas observaciones y compararía errores, sesgo y resultados por propulsión frente a la referencia estacional. Vigilaría también categorías nuevas, cambios de definición, meses ausentes y fallos de convergencia. Distinguiría deriva de los datos de deterioro del rendimiento: una puede aparecer antes de disponer del objetivo observado.

No fijo umbrales de alerta como si hubieran sido validados en una operación real. Los definiría según el uso comercial y los documentaría antes de utilizarlos. Si modificara familias o variables a partir de los errores de 2026, dejaría de presentar esa misma reserva como independiente y necesitaría nuevos periodos de evaluación.

Conservaría el snapshot, los parámetros, el código y el entorno de cada ejecución para poder recuperar una versión anterior. No he desplegado una API ni un servicio productivo: el requisito del TFM es explicar conceptualmente cómo lo haría. No incorporaría información privada para mejorar el escenario.

![Propuesta de actualización y seguimiento del modelo](diagramas/06_seguimiento_conceptual.png)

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

Mi elección de armónicos de calendario, mi configuración de suavizado y mis bandas concretas son decisiones de este proyecto. Las justifico con el código y bibliografía, en lugar de afirmar que he reproducido literalmente una práctica del curso.

## Conclusiones y limitaciones

Puedo afirmar que he implementado un proceso reproducible, con fuentes públicas identificadas, coherencia aritmética, comparación temporal, una selección congelada y explicaciones de cada predicción. Puedo mostrar que mi selección reduce el error absoluto del desglose en la reserva, aunque no mejora el total frente a una referencia sencilla.

Con los datos y las pruebas realizados no puedo afirmar:

- Precisión garantizada en 2027 ni causalidad.
- Cobertura futura del 90 % para las bandas.
- Un ranking primario completo de 2025 confirmado.
- Ventas de pólizas por compañía validadas ni ahorro económico real.
- Un despliegue productivo o una revisión visual completa de los 70 PDF.

Estos límites acotan el uso del resultado y las mejoras que propongo.

Como mejoras estudiaría más orígenes temporales y nuevas observaciones, sensibilidad de la selección a las ventanas y una búsqueda de parámetros delimitada antes de una nueva prueba. Consideraría calendario laboral u otras variables solo si conozco su valor o su escenario al predecir.

No incorporaría una variable futura real que en producción todavía no podría observar.

El resultado principal del estudio es haber separado dos necesidades de planificación: estimar el total y anticipar su composición. La comparación muestra cuándo aporta valor la selección por propulsión y cuándo una referencia estacional sencilla sigue siendo preferible.

## Reproducción del análisis

Elijo Python para que la preparación, el ajuste y la evaluación puedan ejecutarse como un mismo proceso. Implemento Ridge con NumPy y utilizo Statsmodels para el suavizado; en ambos casos conservo entradas, parámetros y resultados para reconstruir una cifra.

La asistencia de IA me ayuda a preparar código y documentación, pero las previsiones proceden de estas operaciones numéricas, no de una respuesta generada por un LLM.

El notebook organiza la demostración en el orden del análisis. Puedo partir de una tabla pública, revisar su transformación, ejecutar los métodos y llegar a las métricas y a la previsión sin saltar directamente al gráfico final.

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

Conservo los PNG originales sin retocar sus píxeles. La imagen documenta una ejecución concreta, no garantiza el comportamiento de futuras versiones del servicio. No he repetido en este cierre la descarga y auditoría visual de todos los PDF: parto del snapshot público versionado y auditado previamente.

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

Con estas comprobaciones cierro el alcance técnico de la versión base. Mantengo mi revisión personal, los materiales audiovisuales y el envío al campus pendientes. Mi reproducción no acredita ventas, precisión futura, cobertura garantizada de bandas o un despliegue productivo. Los guiones de preparación del vídeo permanecen fuera del repositorio.


<!-- pagebreak -->
## Ampliación: sensibilidad económica posterior al 29N

El 5 de diciembre de 2026 amplío el trabajo con información pública posterior al corte de datos de octubre. Conservo la previsión y la evaluación congeladas; añado una capa de análisis de escenarios, sin reentrenar ni modificar retrospectivamente mi reserva.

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

Distingo **ahorro fiscal** —menos impuestos pagados— de **ahorro de los hogares** —parte de su renta disponible que no consumen—. En términos contables, Yd = C + S y, por tanto, ΔS = ΔYd − ΔC.

Una subida de renta puede elevar simultáneamente consumo y ahorro; no demuestra que la compra de coches aumente en el mismo porcentaje.

No tomo más ahorro agregado como señal automática de más matriculaciones. Puede reflejar acumulación para una entrada, prudencia ante riesgos, inversión financiera o futura vivienda. Reducir deuda también cambia la posición financiera del hogar.

La compra de un coche es un gasto duradero, discontinuo y a menudo financiado: importan renta esperada, riqueza, empleo, acceso a crédito, coste de financiación y precio neto del vehículo.

El [Banco de España, artículo del 28 de enero de 2025](https://www.bde.es/wbe/es/publicaciones/analisis-economico-investigacion/boletin-economico/2025t5-articulo-01-algunos-factores-explicativos-de-la-debilidad-del-consumo-de-los-hogares-despues-de-la-pandemia.html), documenta heterogeneidad de hogares y debilidad del gasto real en duraderos, incluidos automóviles, después de la pandemia. Utilizo esa evidencia como contexto, no como una elasticidad para este cambio político.

El [BCE, recuadro sobre consumo, ahorro e incertidumbre de 2026](https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesBCE/BoletinEconomicoBCE/2026/Fich/bebce2601-2.pdf#page=15), explica el canal de ahorro precautorio con datos de la zona del euro; no traslado sus diferencias observadas a nuevas matriculaciones españolas como efecto causal.

Examino mecanismos con signos contrapuestos: renta disponible y ayudas podrían favorecer la compra; incertidumbre, espera de incentivos o mayor atractivo de ahorrar podrían aplazarla. El efecto neto depende también de cómo se financien las medidas y de qué hogares las reciban. Los tipos de crédito no se deducen del nombre del partido.

No presupongo una bajada de financiación, energía o precios del coche.

Mi base incluye turismos de particulares, empresas y alquiler. Una mejora de renta familiar no afecta automáticamente a todos los canales por igual.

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

Mi cálculo no reproduce anticipaciones con signo contrario antes y después de una medida, efectos distintos por renta o un equilibrio macroeconómico completo. No afirmo haber estimado crecimiento del PIB, ahorro nacional o elasticidades causales. Esta ampliación sirve para cuantificar qué ocurriría **si** se produjera un cambio neto de demanda de determinado tamaño.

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

No añado un indicador «PP/Vox» como si hubiese aprendido su efecto de 2027: el histórico termina en octubre de 2026 y no contiene observaciones posteriores a estas elecciones. Para estimar causalidad necesitaría datos, controles y una estrategia de identificación, además de evaluar estabilidad y posibles efectos de anticipación.

Una variable exógena necesita valores futuros o escenarios explícitos; el programa electoral no proporciona por sí solo esos valores.

Mantengo la versión técnica original identificada con su etiqueta `tfm1-v1.0.0` y presento este análisis como ampliación posterior. No afirmo que haya mejorado MAE, RMSE o WAPE, ni que la sensibilidad sea una nueva previsión estadística validada.

Conservo mi flujo Mermaid editable en docs/diagramas/07_sensibilidad_economica.mmd. Vinculo programas [PE01–PE02], evidencia económica [PE03–PE04] y contexto de negociación y resultados [PE05–PE07] con el registro bibliográfico detallado que incorporo después de mis referencias generales. Identifico mis porcentajes y calendarios propios como [H01].

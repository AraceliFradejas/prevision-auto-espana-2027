# Cómo planteo la ejecución y el seguimiento

**Araceli Fradejas Muñoz**

Presento un diseño conceptual de operación. No he desplegado un servicio ni automatizado compras, contratación o comunicaciones con aseguradoras.

## Cómo ejecutaría el proceso

1. Comprobaría la publicación del nuevo informe mensual de ANFAC y guardaría su URL, fecha de consulta y hash.
2. Extraería la tabla nacional de turismos y validaría periodo, columnas, categorías, enteros no negativos y sumas. Si cambiara un documento o una definición, detendría la actualización para revisarla.
3. Generaría una nueva versión del snapshot sin sustituir silenciosamente la anterior. Conservaría las diferencias entre cifras mensuales y acumuladas.
4. Actualizaría explícitamente el origen y el horizonte objetivo del protocolo. Si dispusiera de noviembre de 2026, recalcularía los horizontes de 2027: no mantendría automáticamente 3–14.
5. Reajustaría las familias ya fijadas sobre los datos disponibles hasta el nuevo origen y ejecutaría las referencias y las comprobaciones de coherencia.
6. Publicaría artefactos versionados con fecha de corte, método, fuentes, supuestos y limitaciones. Mantendría separados los datos observados, las predicciones y los escenarios.

Planteo una ejecución mensual tras la publicación de datos. No presupongo una fecha exacta de publicación ni un dato futuro conocido. Para la primera versión puedo ejecutar el proceso localmente; no necesito un servicio de pago o información privada.

## Qué comprobaría al observar nuevos datos

Registraría errores por mes, propulsión y horizonte, sesgo, MAE, RMSE y WAPE cuando el denominador fuera distinto de cero. Mantendría la referencia estacional como comparación, aunque un modelo más complejo hubiera ganado en desarrollo.

Vigilaría también meses ausentes, cambios de etiquetas, aparición de categorías nuevas, revisiones de documentos, convergencia de ajustes y valores no finitos. Comprobaría que la suma de predicciones por categoría coincide con el total.

Usaría la cobertura y la anchura de las bandas solo como diagnósticos de estabilidad. Si descendiera la cobertura o aumentara la anchura, revisaría su utilidad; no anunciaría automáticamente una garantía del 90 %.

## Cuándo revisaría un modelo

Revisaría el modelo si detectara fallos de datos, cambios de definición, errores persistentes de signo o deterioro frente a la referencia. No fijo umbrales numéricos como si estuvieran validados: los acordaría según el uso de negocio y los documentaría antes de aplicarlos.

Distinguiría reajustar parámetros con nuevas observaciones de cambiar la familia del modelo. Si modificara familias, variables o reglas a partir de errores de 2026, trataría 2026 como información de desarrollo y utilizaría nuevos periodos para evaluar la versión siguiente.

## Cómo conservaría trazabilidad y capacidad de recuperación

Guardaré el snapshot, el protocolo, los parámetros, la selección, el entorno y el commit utilizados en cada ejecución. Compararé los artefactos reproducidos y conservaré la versión anterior si una actualización fallara.

Mantendré credenciales fuera del repositorio y utilizaré únicamente fuentes públicas. No incluiré información de clientes, pólizas o sistemas internos de aseguradoras. Antes de redistribuir documentos completos comprobaré sus condiciones; en esta versión publico referencias y cifras derivadas, no los informes completos.

## Cómo interpretaría el resultado de negocio

Utilizaría las matriculaciones como una señal de oportunidad sobre vehículos nuevos, no como toda la demanda de seguros de Autos. Mostraría la sensibilidad a los supuestos de alcance y reparto y no confundiría una cuota por primas con una cuota de nueva producción.

Mantendría Línea Directa como ejercicio separado cuando su referencia se limite al segmento electrificado. No la sumaría de nuevo a un total que ya incluye el resto del mercado, y no extrapolaría un porcentaje histórico a una cuota de 2027 demostrada.

# Cómo incorporo un escenario económico posterior al 29N a mi previsión de 2027

Soy Araceli Fradejas Muñoz. Amplío mi trabajo el 5 de diciembre de 2026 con información pública posterior al corte de datos de octubre. Conservo la previsión y la evaluación congeladas; añado una capa de análisis de escenarios, sin reentrenar ni modificar retrospectivamente mi reserva.

## Qué dos escenarios comparo

**Escenario 1, mi previsión estadística original.** Mantengo 1.190.194 turismos nuevos estimados en 2027 y su estacionalidad y desglose por propulsión. No lo denomino «sin política» ni «continuidad del anterior Gobierno»: el histórico ya refleja políticas, precios y expectativas, sin identificar sus efectos por separado.

**Escenario 2, condicionado a medidas y transmisión económica posteriores al 29N.** Exploro cambios de demanda neta y calendario sobre esa base. No asigno una cifra central al efecto de PP o Vox, ni probabilidad de coalición. Los porcentajes de la tabla son valores elegidos para estudiar sensibilidad; no proceden de una estimación econométrica, del programa electoral o de una ley aprobada.

He contrastado la victoria electoral del PP y la información publicada sobre contactos para formar Gobierno. Distingo resultado electoral, acuerdo de Gobierno, aprobación normativa y efecto económico: no son el mismo acontecimiento ni comparten necesariamente fecha. Conservo como referencia [la información de RTVE de 2 de diciembre sobre los contactos](https://www.rtve.es/noticias/20261202/pp-vox-reconocen-contactos-apelan-discrecion-negociacion-tenemos-buscar-formula/17340446.shtml) y [los plazos publicados por EFE el 4 de diciembre](https://efe.com/espana/2026-12-04/pp-negociaciones-vox-formacion-gobierno/). No doy por aprobado un programa conjunto.

## En qué propuestas públicas me apoyo

Descargo los dos PDF oficiales, identifico sus hashes y contrasto visualmente las páginas que utilizo. Mantengo los originales en mi investigación local y publico sus referencias y localizadores en `hipotesis_escenario_postelectoral_v1.json`. No convierto el lenguaje valorativo de los partidos en una conclusión de mi análisis.

| Mi fuente | Qué propuesta identifico | Qué canal económico examino |
| --- | --- | --- |
| PP, página PDF 47, medidas 177–180 | Rebajas y actualización de parámetros del IRPF, alivio fiscal para jóvenes y alimentos básicos | Posible renta disponible adicional, condicionada al diseño y la entrada en vigor |
| PP, páginas 43 y 47, medidas 155 y 184 | Cuenta vinculada a primera vivienda y tratamiento fiscal del ahorro | Posible destino del dinero a vivienda o inversión, que compite con comprar coche |
| Vox, página PDF 9, medida 2 | Reducción de IRPF, IVA y otros tributos, con atención a familias | Posible cambio de renta y costes, sin convertirlo en una rebaja individual calculada |
| Vox, páginas PDF 11–12, medida 8 | Revisión de normas sobre combustión y CO2, y propuestas energéticas | Expectativas sobre tecnología y coste de uso; no equivale a un cambio normativo efectivo en 2027 |
| Vox, página PDF 51, medida 94 | Apoyo para adquirir vehículos por necesidades familiares | Posible incentivo de compra; el pasaje no fija ayuda por vehículo ni una respuesta de ventas |

Consulto [el programa oficial del PP](https://www.pp.es/wp-content/uploads/2026/11/PROGRAMA-ELECTORAL-PP-2026-RECONSTRUCCION-NACIONAL.pdf) y [el programa oficial de Vox](https://www.voxespana.es/wp-content/uploads/2026/11/Programa-completo-A5-1.pdf). No sumo sus propuestas como si fueran un presupuesto aprobado. Para cuantificar necesitaría beneficiarios, bases fiscales, importes, financiación y calendario efectivo. No concluyo que haya una rebaja de impuestos igual para todos los hogares.

## Cómo razono sobre renta, ahorro y compra de vehículos

Distingo **ahorro fiscal** —menos impuestos pagados— de **ahorro de los hogares** —parte de su renta disponible que no consumen—. En términos contables, Yd = C + S y, por tanto, ΔS = ΔYd − ΔC. Una subida de renta puede elevar simultáneamente consumo y ahorro; no demuestra que la compra de coches aumente en el mismo porcentaje.

No tomo más ahorro agregado como señal automática de más matriculaciones. Puede reflejar acumulación para una entrada, prudencia ante riesgos, inversión financiera o futura vivienda. Reducir deuda también cambia la posición financiera del hogar. La compra de un coche es un gasto duradero, discontinuo y a menudo financiado: importan renta esperada, riqueza, empleo, acceso a crédito, coste de financiación y precio neto del vehículo.

El [Banco de España, artículo del 28 de enero de 2025](https://www.bde.es/wbe/es/publicaciones/analisis-economico-investigacion/boletin-economico/2025t5-articulo-01-algunos-factores-explicativos-de-la-debilidad-del-consumo-de-los-hogares-despues-de-la-pandemia.html), documenta heterogeneidad de hogares y debilidad del gasto real en duraderos, incluidos automóviles, después de la pandemia. Utilizo esa evidencia como contexto, no como una elasticidad para este cambio político. El [BCE, recuadro sobre consumo, ahorro e incertidumbre de 2026](https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesBCE/BoletinEconomicoBCE/2026/Fich/bebce2601-2.pdf#page=15), explica el canal de ahorro precautorio con datos de la zona del euro; no traslado sus diferencias observadas a nuevas matriculaciones españolas como efecto causal.

Examino mecanismos con signos contrapuestos: renta disponible y ayudas podrían favorecer la compra; incertidumbre, espera de incentivos o mayor atractivo de ahorrar podrían aplazarla. El efecto neto depende también de cómo se financien las medidas y de qué hogares las reciban. Los tipos de crédito no se deducen del nombre del partido. No presupongo una bajada de financiación, energía o precios del coche.

Mi base incluye turismos de particulares, empresas y alquiler. Una mejora de renta familiar no afecta automáticamente a todos los canales por igual. Si dispusiera de parámetros, plantearía una aproximación como: impacto de mercado ≈ cuota de particulares × elasticidad-renta × variación de renta real, más efectos de precio, crédito, flotas, oferta y expectativas, evitando solapamientos. No he estimado esos componentes ni la cuota de exposición pertinente en esta ampliación y no les asigno valores para simular una precisión inexistente.

## Cómo calculo mi sensibilidad sin cambiar el modelo

Para el mes t y la propulsión k parto de mi previsión B(t,k). Defino δ como variación hipotética **neta del volumen de mercado**, no de la renta; λ(t) como transmisión de 0 a 1; y r(k) como peso relativo de composición. Calculo:

V(t) = suma_k B(t,k) × [1 + λ(t) × δ].

W(t,k) = B(t,k) × [(1 − λ(t)) + λ(t) × r(k)].

V(t,k) = V(t) × W(t,k) / suma_k W(t,k).

Así conservo el total mensual y evito crear vehículos al redistribuir tecnologías. Por defecto fijo todos los pesos r(k) en uno: no tengo una estimación defendible de qué cuota ganaría gasolina, diésel, BEV, PHEV, HEV, gas o hidrógeno por el cambio político. Mantengo el desglose original y permito pesos alternativos en una configuración explícita, con normalización. Un efecto favorable al motor de combustión no demuestra por sí solo mayor volumen total; podría reducir la urgencia de sustituir un coche antiguo.

Exploro δ de −5 %, −2 %, 0 %, +2 % y +5 %. Son magnitudes simétricas de sensibilidad y **no límites de un intervalo de confianza ni escenarios equiprobables**. Comparo transmisión durante todo 2027 con transmisión solo entre julio y diciembre. No predigo que una ley se apruebe o cobre en julio: utilizo ese perfil para mostrar cuánto importa el retraso.

Mi cálculo no reproduce anticipaciones con signo contrario antes y después de una medida, efectos distintos por renta o un equilibrio macroeconómico completo. No afirmo haber estimado crecimiento del PIB, ahorro nacional o elasticidades causales. Esta ampliación sirve para cuantificar qué ocurriría **si** se produjera un cambio neto de demanda de determinado tamaño.

## Qué cifras obtengo bajo esos supuestos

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

## Cómo traslado la sensibilidad al ejercicio asegurador

Mantengo los pesos históricos por primas de 2024 y las fracciones de alcance 50 %, 75 % y 100 %. Multiplico volumen condicionado × alcance × peso histórico. No actualizo cuotas de las compañías en función de preferencias políticas ni convierto oportunidades en nuevas pólizas observadas.

Mantengo Línea Directa separada, aplicando la hipótesis histórica del 8 % al segmento BEV y PHEV/EREV y evitando sumarla otra vez al mercado repartido. Si cambiara la composición, ese ejercicio podría moverse de forma distinta al total. Los límites de denominador y comparabilidad documentados en mi escenario asegurador siguen vigentes.

Conservo los desgloses por siete propulsiones, las tablas de grupos y el ejercicio separado de Línea Directa en `resultados_escenario_postelectoral_v1.json` y en los CSV locales generados. No sustituyo mis tablas originales: identifico expresamente esta ampliación condicionada.

## Cómo lo reproduzco y qué he validado

Ejecuto desde la raíz del repositorio:

```bash
python src/escenarios_politicas.py
python -m unittest discover -s tests -q
```

Guardo el hash del CSV base, de la configuración y del código. Añado cuatro pruebas que comprueban ausencia de efecto sin transmisión, conservación del total al cambiar mezcla, impacto parcial y rechazo de parámetros inválidos. Con las catorce originales obtengo dieciocho pruebas superadas. Reproduzco también mi cálculo anterior para verificar que conservo selección, métricas y previsiones; no vuelvo a seleccionar modelos con información posterior a la reserva.

No añado un indicador «PP/Vox» como si hubiese aprendido su efecto de 2027: el histórico termina en octubre de 2026 y no contiene observaciones posteriores a estas elecciones. Para estimar causalidad necesitaría datos, controles y una estrategia de identificación, además de evaluar estabilidad y posibles efectos de anticipación. Una variable exógena necesita valores futuros o escenarios explícitos; el programa electoral no proporciona por sí solo esos valores.

Mantengo la versión técnica original identificada con su etiqueta `tfm1-v1.0.0` y presento este análisis como ampliación posterior. No afirmo que haya mejorado MAE, RMSE o WAPE, ni que la sensibilidad sea una nueva previsión estadística validada.

```mermaid
flowchart TD
  A[Conservo mi previsión estadística congelada] --> B[Escenario 1: base original]
  C[Contrasto propuestas públicas y su estado] --> D[Identifico renta, ahorro, crédito, precio y mezcla]
  D --> E[Declaro impacto neto y calendario como hipótesis]
  A --> F[Escenario 2: sensibilidad condicionada]
  E --> F
  F --> G[Conservo total mensual y desglose por tecnología]
  G --> H[Recalculo oportunidades aseguradoras con los mismos pesos]
  B --> I[Comparo sin sustituir el backtest]
  H --> I
```


## Cómo vinculo cada fuente con mis supuestos y cálculos

Conservo referencias con identificadores PE01–PE07 para distinguir programas oficiales, evidencia económica y noticias. Todas tienen fecha de consulta 5 de diciembre de 2026. Identifico las páginas PDF y las medidas que he contrastado, y guardo el hash de las copias de los dos programas. No atribuyo a la prensa ni a los partidos los porcentajes de sensibilidad de H01.

### PE01. Programa oficial

Partido Popular. La reconstrucción nacional. Programa electoral 2026. Noviembre de 2026. Páginas PDF 43 y 47; medidas 155, 177–180 y 184. Consulta: 5 de diciembre de 2026.

[PE01 — Consulto la fuente](https://www.pp.es/wp-content/uploads/2026/11/PROGRAMA-ELECTORAL-PP-2026-RECONSTRUCCION-NACIONAL.pdf)

Identifico propuestas fiscales, de ahorro y vivienda para definir mecanismos económicos posibles. No obtengo de este programa una elasticidad de matriculaciones ni el impacto neto de demanda de mi tabla.

SHA-256 de mi copia pública conservada: `ae0c35d7ef3faf540acaa79d47abbe3ae2bf56a3a755c4e78a8f5bf3ea49789c`.

### PE02. Programa oficial

Vox. Es sentido común. Programa electoral para las elecciones generales del 29 de noviembre de 2026. Noviembre de 2026. Páginas PDF 9, 11–12 y 51; medidas 2, 8 y 94. Consulta: 5 de diciembre de 2026.

[PE02 — Consulto la fuente](https://www.voxespana.es/wp-content/uploads/2026/11/Programa-completo-A5-1.pdf)

Identifico propuestas tributarias, energéticas, de movilidad y apoyo familiar que podrían afectar demanda o composición. No interpreto esas propuestas como programa conjunto de Gobierno, normas aprobadas o cuantías de ayuda por vehículo.

SHA-256 de mi copia pública conservada: `065abf6720be2f7b19b8e911920c2ee2ce5c2059d0ae8bf09770bc790ed11b65`.

### PE03. Análisis económico institucional

Carmen Martínez Carrascal, Banco de España. Algunos factores explicativos de la debilidad del consumo de los hogares después de la pandemia. 28 de enero de 2025. Boletín Económico, 2025/T1, artículo 01; resumen e ideas principales. Consulta: 5 de diciembre de 2026.

[PE03 — Consulto la fuente](https://www.bde.es/wbe/es/publicaciones/analisis-economico-investigacion/boletin-economico/2025t5-articulo-01-algunos-factores-explicativos-de-la-debilidad-del-consumo-de-los-hogares-despues-de-la-pandemia.html)

Fundamento la distinción entre evolución de renta, heterogeneidad de hogares y consumo de bienes duraderos. No traslado sus resultados descriptivos a una elasticidad causal del cambio electoral de 2026.

### PE04. Análisis económico institucional

Maria Dimou, Maarten Dossche, Teresa Hütten y Georgi Kocharkov, Banco Central Europeo. El consumo y el ahorro en un contexto de incertidumbre: información reciente procedente de la encuesta CES. 2026, Boletín Económico número 1. Recuadro 3; páginas PDF 15–20 del archivo de recuadros, numeración impresa 60–65; pasajes utilizados en páginas PDF 15–19. Consulta: 5 de diciembre de 2026.

[PE04 — Consulto la fuente](https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesBCE/BoletinEconomicoBCE/2026/Fich/bebce2601-2.pdf)

Fundamento el mecanismo de ahorro precautorio y aplazamiento de consumo ante incertidumbre. La evidencia de la zona del euro no proporciona un efecto causal PP/Vox sobre matriculaciones españolas.

### PE05. Noticia de contexto político

M.ª Carmen Cruz Martín, RTVE. PP y Vox reconocen contactos y apelan a la discreción para la negociación: «Tenemos que buscar la fórmula». 2 de diciembre de 2026; actualización 14:56. Entradilla y primeros párrafos sobre contactos y negociación. Consulta: 5 de diciembre de 2026.

[PE05 — Consulto la fuente](https://www.rtve.es/noticias/20261202/pp-vox-reconocen-contactos-apelan-discrecion-negociacion-tenemos-buscar-formula/17340446.shtml)

Documento el estado de los contactos descrito por la noticia y distingo negociación de aprobación de medidas. No utilizo esta noticia para fijar porcentajes de crecimiento o fechas de cobro de ayudas.

### PE06. Noticia de contexto político

Agencia EFE. El PP dice que se va a dar prisa y «probablemente» para enero habrá ya un nuevo Gobierno. 4 de diciembre de 2026. Entradilla y párrafos sobre calendario institucional e incertidumbre de la fecha. Consulta: 5 de diciembre de 2026.

[PE06 — Consulto la fuente](https://efe.com/espana/2026-12-04/pp-negociaciones-vox-formacion-gobierno/)

Documento por qué separo resultado electoral, investidura, aprobación y transmisión económica. La expectativa publicada no fija una fecha efectiva. Mi perfil julio–diciembre es un supuesto propio.

### PE07. Noticia de resultados electorales

RTVE. El PP gana las elecciones y logra con Vox una holgada mayoría absoluta…. 29 de noviembre de 2026; actualización 30 de noviembre. Crónica de resultados; no utilizo escaños como regresores. Consulta: 5 de diciembre de 2026.

[PE07 — Consulto la fuente](https://www.rtve.es/noticias/20261129/resultados-elecciones-2026-cronica-ganador/17336304.shtml)

Sitúo el acontecimiento que motiva mi ampliación posterior al corte de octubre de 2026. El resultado electoral no demuestra por sí solo un efecto económico ni una coalición formalizada.

### H01. Qué cifras fijo como hipótesis propias

Fijo −5 %, −2 %, 0 %, +2 % y +5 % como cambios netos hipotéticos de demanda y comparo transmisión todo el año o solo julio–diciembre. Mantengo pesos de mezcla iguales a uno por defecto. No he obtenido esos valores de un programa o noticia: los elijo para mostrar sensibilidad. Mi cifra base procede de ANFAC y de mis modelos congelados; el resultado condicionado procede de aplicar la fórmula declarada a esa base. No presento los porcentajes como efecto electoral estimado, probabilidad o intervalo de confianza.

# Previsión de matriculaciones de turismos en España para 2027

**Araceli Fradejas Muñoz · Trabajo Fin de Máster · Máster de Data Science con IA, BIG school**

Desarrollo una previsión mensual por tecnología de propulsión y exploro su relación con el seguro de autos, utilizando exclusivamente información pública.

[Versión en castellano](#versión-en-castellano) · [English version](#english-version)

**Mi versión actual — 5 de diciembre de 2026.** He cerrado técnicamente mi previsión con 70 meses de información pública y he añadido una sensibilidad económica condicionada, con fuentes y supuestos explícitos. He comprobado 18 pruebas y las 12 celdas actuales del notebook localmente. Mi ejecución real de Colab de once celdas corresponde a la versión base. Publico mi memoria completa de **35 páginas en PDF y Word**, con gráficos, cálculos, referencias y evidencias. Mantengo pendientes mi revisión personal, los materiales audiovisuales y el envío al campus.

[Memoria completa en PDF](docs/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.pdf) · [Memoria editable en Word](docs/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.docx) · [Fuente de la memoria](docs/memoria_defensa.md) · [Mis resultados](docs/memoria_defensa.md#comparación-y-selección-de-modelos) · [Mi estado de validación](docs/memoria_defensa.md#conclusiones-y-limitaciones)

[Mi documentación técnica](docs/README.md) · [Mi estado de validación](docs/memoria_defensa.md#conclusiones-y-limitaciones)

## Versión en castellano

### Memoria completa y evidencias

Consulto la memoria completa de 35 páginas en [PDF para lectura](docs/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.pdf), [Word editable](docs/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.docx) y conservo el [relato de partida](docs/memoria_defensa.md) junto con el [generador y los anexos numéricos](src/generar_memoria.py). Registro la identidad de ambos archivos en [mi comprobación de publicación](docs/publicacion_memoria.json).

Documento la ejecución real de mi versión base en Colab. Conservo el contraste completo y las tolerancias en [mi registro técnico](docs/memoria_defensa.md#comprobación-técnica-y-evidencias-de-colab). Estas capturas no acreditan una ejecución remota de la ampliación económica posterior; esa ampliación está comprobada localmente. Distingo previsiones de matriculaciones, escenarios hipotéticos y ventas de pólizas.

**Compruebo mis métricas en Colab.**

<a href="docs/evidencias/cierre_tecnico_2026_12_05/03_metricas_reserva_colab.png"><img src="docs/evidencias/cierre_tecnico_2026_12_05/03_metricas_reserva_colab.png" alt="Compruebo mis métricas en Colab" width="800"></a>

**Ejecuto mi previsión mensual de 2027 en Colab.**

<a href="docs/evidencias/cierre_tecnico_2026_12_05/04_prevision_2027_colab.png"><img src="docs/evidencias/cierre_tecnico_2026_12_05/04_prevision_2027_colab.png" alt="Ejecuto mi previsión mensual de 2027 en Colab" width="800"></a>

Abro cada captura para ampliar sus detalles; conservo las imágenes originales y su procedencia.



### Notebook y ejecución paso a paso

He preparado [mi notebook guiado](notebooks/01_analisis_y_prevision_guiada.ipynb), con explicaciones en primera persona, código y salidas reales de una ejecución local. Ejecuto mis módulos y añado preguntas para practicar la defensa. Documento [cómo preparo el entorno y qué he comprobado](notebooks/README.md).

[![Abro en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AraceliFradejas/prevision-auto-espana-2027/blob/main/notebooks/01_analisis_y_prevision_guiada.ipynb)

He comprobado el recorrido local con instalación limpia y una ejecución real de Colab. Documento las versiones, diferencias numéricas y capturas en [mi validación técnica final](docs/memoria_defensa.md#comprobación-técnica-y-evidencias-de-colab). Si Colab conserva versiones cargadas anteriores a la instalación, reinicio la sesión y ejecuto todo.

### Sensibilidad económica posterior al 29N

Conservo mi previsión estadística original de 1.190.194 turismos y añado [un escenario condicionado y sus cálculos](docs/memoria_defensa.md#ampliación-sensibilidad-económica-posterior-al-29n), con programas públicos, mecanismos de renta, ahorro y compra y sensibilidad al calendario. No interpreto una propuesta como ley ni estimo una subida de matriculaciones a partir del nombre de un partido.

Exploro cambios **hipotéticos netos de demanda** de −5 %, −2 %, 0 %, +2 % y +5 %. Si supongo +2 % todo el año, obtengo 1.213.998 turismos; si solo se transmite en julio–diciembre, 1.201.516. Son ejemplos de cálculo, no una previsión del efecto PP/Vox ni un intervalo de confianza. Mantengo la mezcla por propulsión por defecto y recalculo oportunidades aseguradoras con los mismos pesos históricos.

Conservo [las hipótesis y fuentes](docs/hipotesis_escenario_postelectoral_v1.json), [los resultados](docs/resultados_escenario_postelectoral_v1.json) y la ampliación en mi memoria y notebook. Con las cuatro pruebas adicionales compruebo 18 pruebas y ejecuto 12 celdas localmente. La ejecución remota anterior de once celdas corresponde al cierre de la versión base, no a esta ampliación. No cambio selección, métricas o previsión base después de evaluar la reserva.

![Comparo sensibilidad de impacto y calendario, sin probabilidades políticas](docs/figures/sensibilidad_postelectoral_2027.png)

### Motivación y trayectoria profesional

Después de más de 27 años en Línea Directa, desde la venta de pólizas hasta el liderazgo de proyectos estratégicos, quiero conectar mi experiencia con las herramientas de Data Science e IA. Me interesa anticipar cambios del mercado y explicar qué decisiones puedo fundamentar con una previsión.

Mi experiencia comercial me lleva a preguntar cuándo aparece una oportunidad; mi experiencia en proyectos me lleva a exigir trazabilidad, supuestos y métricas. Por eso distingo matriculaciones, oportunidades hipotéticas y ventas de pólizas. Desarrollo este trabajo a título personal: no atribuyo su aprobación o validación a mi empresa.

Conecto también mi formación anterior en estrategia, Big Data y gestión con [mi mapa de aprendizajes de ENEB](docs/memoria_defensa.md#relación-con-los-conceptos-del-máster) y [mi trayectoria profesional](docs/memoria_defensa.md#motivación-y-trayectoria-profesional).

### Método y resultados

Trabajo con 70 meses de informes públicos de ANFAC, de enero de 2021 a octubre de 2026. He contrastado programáticamente las tablas con sus PDF y armonizado once categorías originales en siete series de propulsión. No he revisado visualmente todas las páginas ni incorporado microdatos de DGT al modelo.

Comparo último valor, referencia estacional de doce meses, Ridge con calendario y suavizado exponencial amortiguado. Selecciono modelos con dos cortes de desarrollo, para 2024 y 2025, y congelo esa selección antes de evaluar enero–octubre de 2026. Con origen en octubre de 2026 genero catorce pasos: mi previsión de 2027 corresponde a los horizontes 3–14.

| Qué mido | Qué he obtenido | Cómo lo interpreto |
| --- | --- | --- |
| WAPE del total en la reserva de 2026 | 7,67 % con mi selección; 6,03 % con la referencia estacional | No supero la referencia en el mercado total. |
| Suma de errores absolutos del desglose por propulsión | Reduzco un 7,48 % frente a la referencia | No traslado esa mejora al total ni a un retorno económico. |
| Matriculaciones estimadas para 2027 | Aproximadamente 1.190.194 turismos | Presento una estimación de matriculaciones, no pólizas vendidas. |

<a href="docs/figures/reserva_memoria.png"><img src="docs/figures/reserva_memoria.png" alt="Comparo las matriculaciones observadas con mi selección y mi referencia estacional en la reserva de 2026" width="800"></a>

*Conservo una figura calculada con mis resultados de enero–octubre de 2026. Muestro el error de mi selección frente a una referencia sencilla; no presento una captura de una aplicación publicada.*

<a href="docs/figures/historico_memoria.png"><img src="docs/figures/historico_memoria.png" alt="Analizo el histórico mensual de matriculaciones utilizado en mi proyecto" width="800"></a>

*Utilizo el histórico para explicar estacionalidad y cambios de tendencia. Documento periodos, unidades y procedencia en mi [snapshot de ANFAC](docs/snapshot_anfac.json).*

Reúno los resultados y las capturas en la [memoria única](docs/memoria_defensa.md). Conservo la [procedencia de las evidencias](docs/evidencias/README.md) para distinguir las ejecuciones y sus versiones.

### Cómo organizo mi proceso

```mermaid
flowchart TD
  A["Registro fuentes públicas y hashes"] --> B["Audito y armonizo siete series"]
  B --> C["Comparo modelos en desarrollo"]
  C --> D["Congelo mi selección"]
  D --> E["Evalúo la reserva de 2026"]
  D --> F["Estimo los meses de 2027"]
  E --> G["Explico errores y limitaciones"]
  F --> H["Exploro bandas y escenarios"]
  G --> I["Documento mi defensa"]
  H --> I
```

Explico mis cálculos, métricas y decisiones en [mi memoria](docs/memoria_defensa.md), con ejemplos reconstruibles en [mi archivo de cálculos](docs/ejemplos_defensa.json). Conservo [seis flujos Mermaid editables](docs/flujos_mermaid.md) y un flujo adicional de CRISP-DM en mi ampliación ENEB.

### Qué límites mantengo explícitos

Construyo bandas empíricas a partir de 24 residuos de desarrollo. Su cobertura observada es descriptiva: no garantizo un 90 % de cobertura futura. Explico la reutilización de datos y las decisiones posteriores a observar la reserva en [mis bandas y escenarios](docs/memoria_defensa.md#bandas-empíricas-e-incertidumbre).

Para explorar el negocio asegurador utilizo pesos históricos por primas de 2024: MAPFRE, Mutua Madrileña, Allianz, Generali y AXA. No los presento como ranking vigente ni como cuotas de nuevas pólizas. Mantengo un ejercicio separado de Línea Directa sobre electrificados, sin sumarlo al reparto anterior. La verificación de la tabla primaria ICEA 2025 sigue como mejora pendiente; no condiciona la reproducción del ejercicio histórico.

Mi [operación y seguimiento](docs/memoria_defensa.md#propuesta-de-actualización-y-seguimiento) es una propuesta conceptual. No he desplegado un servicio de producción.

### Cómo reproduzco mi trabajo

Utilizo Python 3.12 y las dependencias fijadas para mis modelos. Desde la raíz del repositorio ejecuto:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-modelos.txt
python src/prevision_auto.py
python src/comparar_modelos.py
python src/evaluar_seleccion.py
python src/incertidumbre.py
python src/escenarios_aseguradores.py
python -m unittest discover -s tests -v
python src/verificar_reproduccion.py
```

Reproduzco las cifras desde el snapshot incluido, sin claves API. Genero tablas en `data/processed/` y salidas en `results/`, excluidas de Git. No reemplazo automáticamente la selección congelada después de ver la reserva. En mis 18 pruebas actuales compruebo, entre otros riesgos, invariancia frente a datos futuros, reconstrucción de contribuciones y conservación de volumen.

Si descargo los PDF desde las referencias del snapshot, los nombro `YYYY-MM.pdf` y los audito con Poppler (`pdftotext`):

```bash
python src/prevision_auto.py --pdf-root /ruta/a/mis/pdf
```

Detengo la auditoría si cambia un hash. No redistribuyo los PDF completos. Para regenerar mis figuras instalo `matplotlib==3.11.2` y ejecuto `src/graficar_modelos.py`, `src/graficar_incertidumbre.py` o `src/graficos_memoria.py`, según la figura.

Para reconstruir mis ejemplos y mi memoria ampliada ejecuto:

```bash
python -m pip install -r requirements-documentos.txt
python src/preparar_defensa.py
python src/graficos_memoria.py
python src/generar_memoria.py --output docs/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.docx
```

Necesito Matplotlib para los gráficos. Conservo mi memoria Word con las evidencias del cierre técnico; reviso su presentación renderizada tras regenerarla.

### Cómo encuentro mi documentación

| Carpeta o documento | Para qué lo utilizo |
| --- | --- |
| `src/` y `tests/` | Mantengo mis scripts y verificaciones. |
| [Protocolo temporal](docs/protocolo_evaluacion.json) | Fijo cortes, horizontes y métricas. |
| [Selección congelada](docs/seleccion_modelos_v1.json) | Conservo mis decisiones previas a la reserva. |
| [Resultados versionados](docs/resultados_modelos_v1.json) | Conservo las cifras de evaluación y previsión. |
| [Hipótesis aseguradoras](docs/hipotesis_aseguradoras_v1.json) | Identifico fuentes y supuestos de mis escenarios. |
| [Revisión de requisitos](docs/revision_requisitos.json) | Relaciono mi trabajo con el enunciado. |

### Autoría, fuentes y continuidad

Soy **Araceli Fradejas Muñoz**, autora de este TFM. Utilizo asistencia de IA para desarrollar y documentar el trabajo y asumo la revisión de mis decisiones y conclusiones. Identifico fuentes, bibliotecas y adaptaciones; documento esa asistencia conforme a los requisitos académicos aplicables. No incorporo información interna de aseguradoras ni materiales privados del campus. Respeto los derechos de los documentos y las marcas de terceros.

Conecto este trabajo con [mi comparador documental RAG](https://github.com/AraceliFradejas/comparador-seguros-auto-rag). Antes de entregar completaré mi revisión, presentación y vídeo, y fijaré la versión final del repositorio.

**Comparto mi trayectoria y mis proyectos en:**
[GitHub](https://github.com/AraceliFradejas) · [LinkedIn](https://www.linkedin.com/in/araceli-fradejas-munoz-transformaciondigital/) · [X](https://x.com/AraceliFradejas) · [Medium](https://medium.com/@araceli.fradejas) · [YouTube](https://www.youtube.com/@aracelifradejasmunoz2758)

*Araceli Fradejas Muñoz · Proyecto académico personal · BIG school · 2026*

## English version

### How I read my complete report

I provide my complete 35-page report in Spanish as [PDF](docs/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.pdf) and [editable Word](docs/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.docx). I retain the [source narrative](docs/memoria_defensa.md), the generator and the numerical records used to compose it. I show original execution screenshots in [my evidence gallery](#memoria-completa-y-evidencias) and retain their provenance. I keep measured results separate from assumptions and outstanding checks.


### How I add a conditional post-election economic scenario

I retain the original statistical forecast of 1,190,194 registrations. I add a [documented conditional sensitivity](docs/memoria_defensa.md#ampliación-sensibilidad-económica-posterior-al-29n) based on public proposals and explicit transmission assumptions, rather than estimating a causal party effect. An assumed net market-demand increase of 2% gives 1,213,998 registrations with full-year transmission or 1,201,516 if it only applies from July to December. I do not interpret those assumptions as an estimated income change, policy forecast or confidence interval. I retain the original propulsion mix by default and recompute the hypothetical insurance opportunities with the same historical weights.

I have checked 18 tests and 12 code cells locally after the extension. The earlier remote eleven-cell Colab run remains evidence of the original baseline version; I do not claim remote execution of the new cell.




### How I demonstrate and learn the process

I provide a [guided executable notebook](notebooks/01_analisis_y_prevision_guiada.ipynb) with Spanish explanations, defence questions and real outputs from a full local execution. I run the existing project modules rather than duplicating their calculations. I document setup and verification in [my notebook guide](notebooks/README.md). I verified a fresh local installation and a real Colab run of my baseline eleven-cell notebook, including its 14 checks and the end-to-end reproduction verifier. I document numerical tolerances and original screenshots in my [technical validation record](docs/memoria_defensa.md#comprobación-técnica-y-evidencias-de-colab).

### My project and personal motivation

I develop a monthly forecast of new passenger-car registrations in Spain for 2027, split by propulsion technology, and explore insurance-market scenarios using public information only.

After more than 27 years at Línea Directa, from selling policies to leading strategic projects, I want to connect my professional experience with Data Science and AI. I focus on reproducible decisions, clear assumptions and measurable errors. I distinguish vehicle registrations from hypothetical opportunities and actual policy sales. I undertake this academic project personally and do not claim endorsement or validation by my employer.

I have completed the technical scope, including data auditing, model comparison, temporal evaluation, scenarios and my Word report with execution evidence. I have verified 14 checks, a clean installation and the notebook locally and in Colab. My personal review, video and submission remain pending. I maintain the code and technical documentation on `main`; I have not submitted it to the campus.

### What I built and measured

I use 70 months of public ANFAC reports, from January 2021 to October 2026. I programmatically checked the monthly tables against their PDFs and harmonised eleven original categories into seven propulsion series. I have not visually reviewed every page or incorporated DGT microdata into the model.

I compare last value, a twelve-month seasonal baseline, calendar-based Ridge regression and damped exponential smoothing. I select models using development forecasts for 2024 and 2025, freeze that selection, and evaluate January–October 2026. From October 2026 I forecast fourteen steps; the months of 2027 correspond to horizons 3–14.

| What I measure | My result | My interpretation |
| --- | --- | --- |
| Total-market WAPE on the 2026 holdout | 7.67% for my selection; 6.03% for the seasonal baseline | I do not outperform the baseline on the total. |
| Sum of absolute errors across propulsion categories | I reduce it by 7.48% | I do not interpret this as a total-market or financial improvement. |
| Estimated registrations in 2027 | Approximately 1,190,194 passenger cars | I forecast registrations, not insurance policies. |

![I compare my selected models and seasonal baseline against the 2026 holdout](docs/figures/reserva_memoria.png)

*I generate this figure from recorded January–October 2026 results. I show measured forecasting behaviour, rather than a screenshot of a deployed application.*

I consolidate results and screenshots in [one report](docs/memoria_defensa.md). I retain [evidence provenance](docs/evidencias/README.md) to identify each execution and version.

### How I make the work reproducible

I follow the sequence shown in my Mermaid diagram above: public-source registration → data auditing → development comparison → frozen selection → holdout evaluation → forecasting, explanation and scenarios.

I use Python 3.12. From the repository root, I run the following without API credentials:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-modelos.txt
python src/prevision_auto.py
python src/comparar_modelos.py
python src/evaluar_seleccion.py
python src/incertidumbre.py
python src/escenarios_aseguradores.py
python -m unittest discover -s tests -v
```

I reproduce the figures from the included [public-data snapshot](docs/snapshot_anfac.json). I write generated tables and detailed outputs to `data/processed/` and `results/`, which I exclude from Git. I preserve the frozen selection instead of automatically replacing it after observing the holdout. My 18 current tests cover concrete risks including future-data invariance, contribution reconstruction and scenario-volume conservation.

For an independent PDF audit, I download the originals from their recorded URLs, name them `YYYY-MM.pdf`, install Poppler and run `python src/prevision_auto.py --pdf-root /path/to/my/pdfs`. I stop if a hash changes and do not redistribute full third-party PDFs.

I install `matplotlib==3.11.2` to regenerate figures with `src/graficos_memoria.py`, `src/graficar_modelos.py` or `src/graficar_incertidumbre.py`. For the Word report I additionally install `requirements-documentos.txt`, run `src/preparar_defensa.py`, regenerate the report figures and run `src/generar_memoria.py --output docs/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.docx`. I review the rendered layout after regeneration.

### Limitations and documentation

I build exploratory empirical bands using 24 development residuals. I report descriptive coverage and do not guarantee 90% future coverage. I explain data reuse and decisions made after observing the holdout in [my uncertainty analysis](docs/memoria_defensa.md#bandas-empíricas-e-incertidumbre).

I use historical 2024 premium weights for MAPFRE, Mutua Madrileña, Allianz, Generali and AXA as explicit insurance scenarios. I do not treat them as current rankings or new-policy market shares. I keep my separate Línea Directa electrified-vehicle exercise outside that allocation. Verification of the primary ICEA 2025 table remains an optional improvement to this historical exercise. I describe [operations and monitoring](docs/memoria_defensa.md#propuesta-de-actualización-y-seguimiento) conceptually; I have not deployed a production service.

I keep my detailed technical documentation in Spanish: [Word report](docs/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.docx), [text report](docs/memoria_defensa.md), [evaluation protocol](docs/protocolo_evaluacion.json), [model comparison](docs/memoria_defensa.md#comparación-y-selección-de-modelos), [versioned metrics](docs/resultados_modelos_v1.json), [editable Mermaid flows](docs/flujos_mermaid.md), [ENEB learning connections](docs/memoria_defensa.md#relación-con-los-conceptos-del-máster) and [validation status](docs/memoria_defensa.md#conclusiones-y-limitaciones). I maintain implementation scripts in `src/` and checks in `tests/`.

### My authorship and links

I am **Araceli Fradejas Muñoz**, the author of this academic project. I use AI assistance in development and documentation and take responsibility for reviewing my decisions and conclusions. I cite public sources, libraries and adaptations and document assistance according to applicable academic requirements. I do not include internal insurer information or private course materials, and I respect third-party document and trademark rights.

I connect this work with [my insurance RAG project](https://github.com/AraceliFradejas/comparador-seguros-auto-rag).

**I share my professional journey and projects on:**
[GitHub](https://github.com/AraceliFradejas) · [LinkedIn](https://www.linkedin.com/in/araceli-fradejas-munoz-transformaciondigital/) · [X](https://x.com/AraceliFradejas) · [Medium](https://medium.com/@araceli.fradejas) · [YouTube](https://www.youtube.com/@aracelifradejasmunoz2758)

*Araceli Fradejas Muñoz · Personal academic project · BIG school · 2026*

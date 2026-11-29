# Previsión de matriculaciones de turismos en España para 2027

**Autora: Araceli Fradejas Muñoz**  
Trabajo Fin de Máster — Máster de Data Science con IA, BIG school.

En este proyecto desarrollo una previsión mensual por tecnología de propulsión y analizo oportunidades para el seguro de autos, utilizando exclusivamente fuentes públicas.

## Por qué he elegido este proyecto

Mi trayectoria de más de 27 años en Línea Directa, desde la venta de pólizas hasta el liderazgo de proyectos estratégicos, motiva mi elección del seguro de Autos. Quiero conectar esa experiencia con lo aprendido en Data Science e IA para fundamentar decisiones de planificación con datos reproducibles.

Desde mi perspectiva comercial me interesa anticipar cuándo y cómo cambia la oportunidad de mercado; desde la gestión de proyectos me interesa conocer los supuestos, los errores y las condiciones para utilizar una previsión. Por eso separo las matriculaciones estimadas de las oportunidades hipotéticas y de las ventas de pólizas.

Desarrollo este TFM a título personal y exclusivamente con fuentes públicas. No atribuyo a Línea Directa la aprobación ni la validación del trabajo. Explico [cómo conecto mi trayectoria con los dos proyectos](docs/mi_trayectoria_y_defensa.md).

## Cómo explico mi trabajo para la defensa

He preparado una [memoria detallada en primera persona](docs/memoria_defensa.md) y su [versión ampliada en Word con ENEB](docs/Memoria_defensa_Araceli_Proyecto1_ENEB.docx). Explico la preparación de datos, los modelos, los cortes temporales y cada métrica con cálculos reproducibles, una relación con los conceptos del máster y preguntas de defensa. Conservo los números del ejemplo en [mi archivo de cálculos](docs/ejemplos_defensa.json).

He integrado [seis diagramas Mermaid editables](docs/flujos_mermaid.md). Este es mi esquema general:

```mermaid
flowchart TD
  A["Documento 70 informes públicos"] --> B["Valido y armonizo siete series"]
  B --> C["Comparo y congelo mis modelos"]
  C --> D["Evalúo 2026 y predigo 2027"]
  D --> E["Explico y exploro bandas"]
  D --> F["Construyo escenarios de seguros"]
  E --> G["Comunico y planteo seguimiento"]
  F --> G
```

He [contrastado los requisitos del primer proyecto](docs/revision_requisitos.json). Mantengo la documentación para revisión personal y ensayo antes de entregar; no he enviado el TFM al campus.

## Objetivo y alcance

Mi objetivo es estimar las matriculaciones de turismos nuevos en España durante enero–diciembre de 2027, diferenciando tecnologías de propulsión. Estudio su relación con el seguro de autos mediante escenarios explícitos, sin equiparar las matriculaciones con ventas de pólizas de una aseguradora.

Trabajo con 70 meses, de enero de 2021 a octubre de 2026, procedentes de informes públicos de ANFAC. He contrastado programáticamente las tablas y armonizado once categorías originales en siete series. No he incorporado microdatos de DGT al modelado.

## Método realizado

1. He registrado fuentes, fechas de consulta, periodos, unidades y hashes.
2. He auditado la calidad, explorado la evolución y armonizado las categorías de propulsión.
3. He comparado último valor, referencia estacional, Ridge con calendario y suavizado amortiguado.
4. He seleccionado en desarrollo y evaluado una selección congelada mediante cortes temporales.
5. He explicado contribuciones, cuantificado errores y construido bandas orientativas y escenarios explícitos.

Con origen en octubre de 2026 genero 14 pasos hasta diciembre de 2027; los meses de 2027 corresponden a los horizontes 3–14. Si actualizo el origen, recalcularé los horizontes y registraré una versión nueva.

Utilizo pesos históricos por primas únicamente como supuestos de escenarios, no como cuotas observadas de nuevas contrataciones.

## Organización del proyecto

- En `docs/` conservo fuentes, protocolos, métricas versionadas, memoria y diagramas.
- En `src/` mantengo los scripts reproducibles; no necesito un notebook para ejecutar el proceso.
- En `tests/` compruebo riesgos concretos del cálculo y la evaluación.
- En `data/processed/` y `results/` genero las tablas y salidas detalladas, excluidas de Git por defecto.

## Estado

He implementado mi auditoría reproducible, dos referencias y dos familias adicionales de modelos: Ridge con calendario y suavizado exponencial amortiguado. He contrastado programáticamente las 70 tablas mensuales con sus PDF, seleccionado modelos en desarrollo 2024–2025 y evaluado mi selección congelada en la reserva parcial de 2026.

En mi primera comparación de desarrollo reduzco el MAE del mercado total de 15.619 a 10.720 turismos al utilizar la referencia estacional, pero empeoro frente al último valor en cinco de las siete categorías por propulsión. Por eso he ampliado la comparación con modelos de tendencia. Conservo las cifras y limitaciones de esa primera fase en [mis primeros resultados](docs/primeros_resultados.md).

En mi evaluación posterior de 2026 no supero la referencia estacional en el total: obtengo un WAPE del 7,67 % frente al 6,03 %. Sí reduzco un 7,48 % la suma de errores absolutos del desglose por propulsión. Distingo ambas medidas y documento la selección, las explicaciones y las estimaciones de 2027 en [mi comparación de modelos](docs/comparacion_modelos.md).

He añadido [bandas empíricas y escenarios de sensibilidad](docs/incertidumbre_y_escenarios.md), identificando sus limitaciones. Utilizo pesos históricos de primas de 2024 como hipótesis y mantengo un ejercicio separado de Línea Directa en el segmento electrificado. No presento estos escenarios como ventas observadas o predicciones validadas de pólizas. Mantengo pendiente verificar la tabla primaria completa de grupos de 2025. Documento también [cómo planteo operar y vigilar el proceso](docs/operacion_conceptual.md), sin afirmar que haya desplegado un servicio.

![Analizo el histórico y comparo la referencia estacional en desarrollo](docs/figures/historico_y_referencia.png)

## Cómo reproduzco esta primera versión

Para la auditoría del snapshot y el cálculo de referencias utilizo Python 3.9 o posterior y su biblioteca estándar, sin credenciales ni servicios externos. Desde la raíz del repositorio ejecuto:

```bash
python3 src/prevision_auto.py
python3 -m unittest discover -s tests -v
```

Genero la tabla mensual en `data/processed/` y la auditoría, las métricas, el backtest y la previsión de referencia en `results/baseline_v1/`. Incluyo en el repositorio el [snapshot de cifras y referencias públicas](docs/snapshot_anfac.json) necesario para reproducirlos. No redistribuyo los PDF completos.

Si dispongo de los PDF originales descargados desde sus URL y de Poppler (`pdftotext`), contrasto también su hash, los encabezados y las cifras extraídas. Sustituyo la ruta del ejemplo por mi carpeta de documentos:

```bash
python3 src/prevision_auto.py --pdf-root /ruta/a/mis/pdf
```

Identifico cada PDF mediante el nombre `YYYY-MM.pdf`. Si un documento cambia de hash, detengo la auditoría para revisar la nueva versión; no sustituyo cifras silenciosamente.

Para regenerar el gráfico utilizo Python 3.12 y Matplotlib 3.11.2, en un entorno virtual:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install 'matplotlib==3.11.2'
python src/graficar_referencia.py
```

He comprobado el cálculo principal y las pruebas con Python 3.9.6, y el gráfico con Python 3.12.14. Documento el [protocolo temporal](docs/protocolo_evaluacion.json) antes de comparar modelos más complejos.

## Cómo reproduzco mis modelos

Utilizo Python 3.12 y fijo las dependencias del entorno con el que he comprobado la ejecución:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-modelos.txt
python src/prevision_auto.py
python src/comparar_modelos.py
python src/evaluar_seleccion.py
python -m unittest discover -s tests -v
```

Genero la comparación de desarrollo en `results/modelos_v1/` y la evaluación de reserva, las predicciones y sus explicaciones en `results/seleccion_v1/`. Para evaluar utilizo la selección congelada que incluyo en `docs/seleccion_modelos_v1.json`: no la reemplazo automáticamente por otra selección después de observar la reserva. Verifico los hashes del snapshot, el protocolo y los candidatos antes de evaluarla.

Con las dependencias de gráficos instaladas, ejecuto `python src/graficar_modelos.py` para regenerar la figura de reserva y estimaciones.

## Cómo reproduzco mis bandas y escenarios

Después de generar los resultados anteriores, ejecuto:

```bash
python src/incertidumbre.py
python src/escenarios_aseguradores.py
python -m unittest discover -s tests -v
```

Genero las bandas y su diagnóstico en `results/incertidumbre_v1/`, y los repartos hipotéticos en `results/escenarios_v1/`. Fijo el método en [mi protocolo de bandas](docs/protocolo_bandas_v1.json) y las fuentes y supuestos en [mis hipótesis aseguradoras](docs/hipotesis_aseguradoras_v1.json).

Con Matplotlib instalado, ejecuto `python src/graficar_incertidumbre.py` para regenerar la figura de bandas y sensibilidad. He comprobado catorce pruebas, incluidas la invariancia frente a datos futuros, la reconstrucción de contribuciones, los límites no negativos y la conservación del volumen en los escenarios.

## Cómo regenero mi memoria y los ejemplos

Después de generar los resultados del proyecto, ejecuto `python src/preparar_defensa.py` para reconstruir los ejemplos numéricos y `python src/graficos_memoria.py` para crear gráficos legibles a tamaño de página. Instalo las dependencias de documentos con `python -m pip install -r requirements-documentos.txt` y ejecuto `python src/generar_memoria.py` para componer el Word.

Los archivos Mermaid y sus imágenes se conservan en `docs/diagramas/`. Documento allí su reproducción. He renderizado la memoria con LibreOffice y he revisado las páginas generadas antes de compartir el documento.

## Autoría y procedencia

Soy **Araceli Fradejas Muñoz**, autora de este TFM. Citaré las fuentes, las bibliotecas y las adaptaciones de código que utilice. Documentaré el uso de herramientas de IA conforme a las normas académicas aplicables y revisaré los resultados reproducibles antes de formular mis conclusiones.

Utilizaré exclusivamente información pública. No incorporaré datos internos de aseguradoras ni materiales docentes del campus. Conservaré las referencias y comprobaré las condiciones de uso de los documentos antes de redistribuirlos.

## Cómo conecto mi formación anterior con este TFM

He preparado [un mapa de conexiones con mis ejercicios de ENEB](docs/conexiones_eneb.md). Relaciono estrategia, CRISP-DM, trazabilidad, indicadores y gestión de proyectos con mi trabajo actual. Distingo ideas adaptadas, resultados comprobados y mejoras futuras.

He integrado mis conexiones con ENEB en dos páginas adicionales de la memoria, incluyendo un flujo CRISP-DM. Para regenerar esta versión ejecuto `python src/generar_memoria.py --integrar-eneb --output docs/Memoria_defensa_Araceli_Proyecto1_ENEB.docx`. Conservo también la versión anterior.

## Qué considero terminado y qué falta para entregar

He completado mi primera versión técnica: datos, comparación, evaluación, explicabilidad, escenarios, operación conceptual y memoria. Mantengo limitaciones explícitas; no necesito que el modelo más complejo gane para comunicar un resultado válido.

Antes de entregar revisaré personalmente la argumentación, prepararé la presentación y el vídeo y comprobaré los enlaces y la versión final del repositorio. La tabla primaria ICEA 2025 es una mejora pendiente de contraste: utilizo explícitamente pesos históricos de 2024 y no afirmo disponer del ranking vigente. El enunciado de P1 no exige un ranking asegurador concreto.

He guardado el trabajo en una rama y una propuesta en borrador; todavía no lo he integrado en la rama principal ni enviado al campus. Distingo ese cierre de entrega del trabajo técnico ya desarrollado. Detallo el estado en [mi lista de cierre](docs/cierre_proyecto1.md).

# Previsión de matriculaciones de turismos en España para 2027

**Autora: Araceli Fradejas Muñoz**  
Trabajo Fin de Máster — Máster de Data Science con IA, BIG school.

Previsión mensual por tecnología de propulsión y análisis de oportunidades para el seguro de autos, utilizando exclusivamente fuentes públicas.

## Objetivo y alcance

Estimar las matriculaciones de turismos nuevos en España durante enero–diciembre de 2027, diferenciando tecnologías de propulsión. La relación con el seguro de autos se estudiará mediante escenarios explícitos; las matriculaciones no equivalen a ventas de pólizas de una aseguradora.

El histórico reunido para auditar contiene 70 meses, de enero de 2021 a octubre de 2026, a partir de informes públicos de ANFAC. La extracción y la armonización de categorías están pendientes de validación completa. Los datos de DGT requieren conciliar previamente su universo con el de ANFAC.

## Método previsto

1. Registrar fuentes, fechas de consulta, periodos, unidades y transformaciones.
2. Auditar calidad, estacionalidad y cambios en las categorías de propulsión.
3. Construir una referencia estacional y compararla con modelos de series temporales y regresión.
4. Evaluar mediante cortes temporales, sin utilizar información posterior al origen de cada predicción.
5. Analizar errores, incertidumbre y explicabilidad antes de formular conclusiones de negocio.

Con origen en octubre de 2026 se necesitan 14 pasos de predicción hasta diciembre de 2027: los meses objetivo de 2027 corresponden a los horizontes 3–14. El protocolo se ajustará si cambia el último mes observado.

Las cuotas por primas, si se emplean en escenarios aseguradores, no se presentarán como cuotas observadas de nueva contratación.

## Organización local

- `docs/`: alcance, diccionario y registro de fuentes.
- `data/`: datos y sus transformaciones; originales fuera del control de versiones por defecto.
- `notebooks/`: exploración y experimentos.
- `src/`: código reproducible.
- `results/`: métricas, gráficos y predicciones identificadas por versión.

## Estado

Inicio del proyecto. Investigación preliminar y definición metodológica disponibles; todavía no hay modelos entrenados ni predicciones validadas. Las instrucciones de ejecución se incorporarán con la primera implementación comprobada.

## Autoría y procedencia

Autora del TFM: **Araceli Fradejas Muñoz**. Las fuentes, bibliotecas y adaptaciones de código se citarán. El uso de herramientas de IA se documentará conforme a las normas académicas aplicables. Las conclusiones se apoyarán en resultados reproducibles y revisados por la autora.

Solo se utilizará información pública. No se incorporarán datos internos de aseguradoras ni materiales docentes del campus. El acceso público a un documento no implica permiso automático para redistribuirlo: se conservarán referencias y se comprobarán sus condiciones de uso.

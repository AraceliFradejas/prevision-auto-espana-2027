# Previsión de matriculaciones de turismos en España para 2027

**Autora: Araceli Fradejas Muñoz**  
Trabajo Fin de Máster — Máster de Data Science con IA, BIG school.

En este proyecto desarrollo una previsión mensual por tecnología de propulsión y analizo oportunidades para el seguro de autos, utilizando exclusivamente fuentes públicas.

## Objetivo y alcance

Mi objetivo es estimar las matriculaciones de turismos nuevos en España durante enero–diciembre de 2027, diferenciando tecnologías de propulsión. Estudiaré su relación con el seguro de autos mediante escenarios explícitos, sin equiparar las matriculaciones con ventas de pólizas de una aseguradora.

Parto de un histórico preliminar de 70 meses, de enero de 2021 a octubre de 2026, procedente de informes públicos de ANFAC. Antes de modelar, validaré completamente la extracción y la armonización de categorías. Si utilizo datos de DGT, conciliaré previamente su universo con el de ANFAC.

## Método previsto

1. Registraré fuentes, fechas de consulta, periodos, unidades y transformaciones.
2. Auditaré calidad, estacionalidad y cambios en las categorías de propulsión.
3. Construiré una referencia estacional y la compararé con modelos de series temporales y regresión.
4. Evaluaré mediante cortes temporales, sin utilizar información posterior al origen de cada predicción.
5. Analizaré errores, incertidumbre y explicabilidad antes de formular conclusiones de negocio.

Si sitúo el origen en octubre de 2026, generaré 14 pasos de predicción hasta diciembre de 2027 y evaluaré los meses objetivo de 2027 en los horizontes 3–14. Ajustaré el protocolo si cambia el último mes observado.

Si empleo cuotas por primas en escenarios aseguradores, las identificaré como supuestos y no como cuotas observadas de nueva contratación.

## Organización local

- En `docs/` documentaré el alcance, el diccionario y las fuentes.
- En `data/` organizaré los datos y sus transformaciones; mantendré los originales fuera del control de versiones por defecto.
- En `notebooks/` desarrollaré la exploración y los experimentos.
- En `src/` mantendré el código reproducible.
- En `results/` guardaré métricas, gráficos y predicciones identificadas por versión.

## Estado

Me encuentro en la fase inicial, con investigación preliminar y una propuesta metodológica. Todavía no he entrenado modelos ni validado predicciones. Incorporaré las instrucciones de ejecución con la primera implementación comprobada.

## Autoría y procedencia

Soy **Araceli Fradejas Muñoz**, autora de este TFM. Citaré las fuentes, las bibliotecas y las adaptaciones de código que utilice. Documentaré el uso de herramientas de IA conforme a las normas académicas aplicables y revisaré los resultados reproducibles antes de formular mis conclusiones.

Utilizaré exclusivamente información pública. No incorporaré datos internos de aseguradoras ni materiales docentes del campus. Conservaré las referencias y comprobaré las condiciones de uso de los documentos antes de redistribuirlos.

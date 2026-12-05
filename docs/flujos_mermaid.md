# Diagramas del proceso de previsión

Conservo siete diagramas editables para defender el flujo ejecutado y distinguirlo del seguimiento conceptual. Los relaciono con mi memoria y mis scripts.

## Proceso completo

```mermaid
flowchart TD
  A["Documento 70 informes públicos"] --> B["Valido y armonizo siete series"]
  B --> C["Comparo y congelo mis modelos"]
  C --> D["Evalúo 2026 y predigo 2027"]
  D --> E["Interpretación y bandas empíricas"]
  D --> F["Construyo escenarios de seguros"]
  E --> G["Comunico y planteo seguimiento"]
  F --> G
```

[Consulto el archivo editable](diagramas/01_flujo_completo.mmd)

## Cortes temporales

```mermaid
flowchart TD
  A["Corto siempre en el pasado"] --> B["Desde octubre de 2023 evalúo 2024"]
  A --> C["Desde octubre de 2024 evalúo 2025"]
  B --> D["Selecciono con 24 meses y congelo"]
  C --> D
  D --> E["Desde octubre de 2025 evalúo enero a octubre de 2026"]
  E --> F["Desde octubre de 2026 genero 14 pasos"]
  F --> G["Presento 2027 en horizontes 3 a 14"]
```

[Consulto el archivo editable](diagramas/02_validacion_temporal.mmd)

## Cálculo de una predicción

```mermaid
flowchart TD
  A["Filtro datos hasta el origen"] --> B{"¿Qué modelo elegí?"}
  B -->|Ridge| C["Creo y estandarizo cinco entradas"]
  C --> D["Ajusto Ridge con alfa igual a 10"]
  B -->|Suavizado| E["Estimo nivel, tendencia y estación"]
  D --> F["Proyecto y limito a cero"]
  E --> F
  F --> G["Reconstruyo con contribuciones"]
  G --> H["Sumo categorías para el total"]
```

[Consulto el archivo editable](diagramas/03_calculo_prediccion.mmd)

## Errores y bandas

```mermaid
flowchart TD
  A["Resto observado a predicción"] --> B["Calculo MAE, RMSE, WAPE y sesgo"]
  B --> C["Distingo total y desglose"]
  A --> D["Ordeno 24 errores de desarrollo"]
  D --> E["Tomo el error de posición 23"]
  E --> F["Creo bandas y describo cobertura"]
  F --> G["Declaro límites sin prometer cobertura"]
```

[Consulto el archivo editable](diagramas/04_metricas_y_bandas.mmd)

## Escenarios aseguradores

```mermaid
flowchart TD
  A["Parto de dos estimaciones de 2027"] --> B["Exploro alcances de 50, 75 y 100 por ciento"]
  B --> C["Aplico pesos de cinco grupos de 2024"]
  C --> D["Mantengo el resto del mercado"]
  B --> E["Aíslo BEV y PHEV con EREV"]
  E --> F["Exploro Línea Directa por separado"]
  D --> G["Presento oportunidades hipotéticas"]
  F --> G
  G --> H["No las llamo ventas ni sumo el solapamiento"]
```

[Consulto el archivo editable](diagramas/05_escenarios_seguros.mmd)

## Propuesta de seguimiento

```mermaid
flowchart TD
  A["Recibiría el informe mensual"] --> B["Validaría y versionaría datos"]
  B --> C{"¿Pasan mis controles?"}
  C -->|No| D["Revisaría antes de actualizar"]
  C -->|Sí| E["Reajustaría y vigilaría el error"]
  E --> F["Compararía con mi referencia"]
  F --> G["Revisaría deterioros con nuevos datos"]
  G --> A
```

[Consulto el archivo editable](diagramas/06_seguimiento_conceptual.mmd)

## Sensibilidad económica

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

[Consulto el archivo editable](diagramas/07_sensibilidad_economica.mmd)

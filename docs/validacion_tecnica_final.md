# Mi validación técnica final

**Araceli Fradejas Muñoz · 5 de diciembre de 2026**

He cerrado la reproducción técnica del proyecto 1 con una instalación limpia, una copia del repositorio y un kernel local nuevo, y con una ejecución real de Google Colab. He comprobado 11 celdas de código y 14 pruebas sin fallos. Mi código de validación corresponde al commit `d51b4f8`; identifico las entradas y capturas mediante hashes en [mi registro](validacion_tecnica_final.json).

## Qué he reconstruido

Regenero auditoría del snapshot, referencias, comparación, selección, reserva, previsión mensual y anual, bandas y escenarios. Comparo la selección y los valores documentados; no reemplazo automáticamente modelos, protocolos o fuentes congelados. Mi instalación local utiliza Python 3.12.16; Colab utiliza Python 3.13.18. Ambas utilizan NumPy 2.5.5 y pandas 3.1.1.

| Mi comprobación | Mi resultado local limpio | Mi resultado en Colab |
| --- | --- | --- |
| Notebook | 11 celdas, sin errores | 11 celdas completadas tras reiniciar |
| Pruebas | 14 superadas | 14 superadas dentro del verificador |
| Selección por propulsión | Idéntica | Idéntica |
| Diferencia máxima en métricas de reserva | 0 | 0,007703 |
| Diferencia máxima en previsiones mensuales | 0 | 0,000352 turismos |
| Diferencia máxima en agregados anuales | Inferior a 0,000001 | 0,001109 turismos |
| Diferencia máxima en diagnóstico de bandas | Inferior a 0,000001 | 0,047532 |
| Diferencia máxima en escenarios | Inferior a 0,000001 | 0,000240 oportunidades hipotéticas |
| Total anual 2027 | 1.190.194,474861 | 1.190.194,474166 |

No exijo identidad binaria entre plataformas. Declaro tolerancias absolutas de 0,1 para recuentos y métricas en turismos y 0,000001 para WAPE y cobertura. Registro las diferencias observadas, no solo el resultado de aceptación. Las diferencias no cambian la selección ni las conclusiones de la memoria. Un resultado «compatible» acredita reproducción numérica dentro de esas tolerancias, no precisión futura.

## Cómo repito la comprobación

```bash
python -m pip install -r requirements-modelos.txt -r requirements-notebooks.txt
python -m pip check
python src/verificar_reproduccion.py
```

Genero el informe detallado en `results/validacion_final/reproduccion.json`, fuera de Git. También ejecuto el verificador en la última celda del notebook. Si una discrepancia supera la tolerancia, detengo la comprobación; he contrastado que rechaza una diferencia incompatible.

## Qué he resuelto en Colab

Colab puede conservar una biblioteca cargada antes de que `pip` instale la versión fijada. He detectado NumPy 2.4.6 cargado frente a 2.5.5 instalado. He añadido un control que compara versiones cargadas e instaladas y detiene el recorrido si no coinciden. Reinicio la sesión y ejecuto todo para cargar 2.5.5. No oculto el incidente ni elimino el control para continuar.

He observado también un aviso de una biblioteca opcional de aceleración de pandas preinstalada por Colab. No forma parte de mis modelos ni ha impedido las 11 celdas o las 14 pruebas. No presento mi comprobación como una garantía de que cualquier actualización futura de Colab carezca de avisos.

## Dónde están mis capturas

Conservo [mis seis capturas originales y sus explicaciones](evidencias/cierre_tecnico_2026_12_05/README.md). Las he tomado de la interfaz real durante la ejecución; no he generado ni retocado pantallas de resultados. La memoria incorpora las capturas del entorno, las métricas, la previsión y el verificador final con pies explicativos.

## Qué no cambia con el cierre

Mi WAPE total sigue siendo 7,67 % frente al 6,03 % estacional. La reducción del error del desglose sigue siendo 7,48 %. La reproducción no transforma mis escenarios en ventas observadas de seguros ni garantiza cobertura futura de las bandas. No he vuelto a descargar los 70 PDF en este cierre: compruebo el snapshot y la procedencia auditada previamente.

He cerrado el alcance técnico definido. Mantengo mi revisión personal, el vídeo, la presentación final y el envío al campus pendientes. Mantengo los guiones audiovisuales fuera del repositorio.

Conservo los protocolos y metadatos de etapas anteriores como registros históricos: sus textos prospectivos corresponden al momento de congelación y no sustituyen este estado final. No altero sus hashes para reescribir decisiones previas a la reserva.

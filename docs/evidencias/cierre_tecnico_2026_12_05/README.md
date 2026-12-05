# Mis evidencias de ejecución real

**Araceli Fradejas Muñoz · Google Colab · 5 de diciembre de 2026 · Código d51b4f8**

He capturado estas pantallas directamente durante mis comprobaciones. Conservo los PNG originales sin retocar sus píxeles. Documento sus hashes en `../../validacion_tecnica_final.json`. Las imágenes muestran el entorno y las salidas; el código, protocolo y registro numérico permiten repetir la comprobación.

| Mi captura | Qué demuestra | Qué no demuestra |
| --- | --- | --- |
| [01 · Control de versiones](01_control_versiones_antes_reinicio.png) | Registro el incidente previo al reinicio: biblioteca cargada distinta de la instalada. | No la presento como una ejecución final correcta. |
| [02 · Entorno](02_entorno_versiones_colab.png) | Muestro Python 3.13.18, revisión d51b4f8 y las versiones cargadas tras reiniciar. | No garantiza versiones futuras de Colab. |
| [03 · Métricas](03_metricas_reserva_colab.png) | Recalculo MAE y WAPE y comparo las tres referencias/sistemas en la reserva. | No demuestra que mi selección supere al estacional; no lo hace en el total. |
| [04 · Previsión](04_prevision_2027_colab.png) | Genero doce meses por propulsión y el total anual redondeado. | No son matriculaciones observadas de 2027 ni pólizas vendidas. |
| [05 · Contraste](05_contraste_integral_colab.png) | Registro diferencias numéricas por bloque y resultado compatible. | No equivale a nueva validación estadística. |
| [06 · Celda final](06_celda_final_reproduccion_colab.png) | Muestro la celda 11 completada y el informe de selección y 14 pruebas. | No sustituye la revisión personal de mi memoria. |

Abro el [registro completo](../../memoria_defensa.md#comprobación-técnica-y-evidencias-de-colab) para interpretar tolerancias y límites. Las pequeñas diferencias de plataforma están documentadas. Mantengo separados el incidente previo al reinicio y la ejecución final.

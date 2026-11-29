# Cómo interpreto la incertidumbre y los escenarios aseguradores

**Araceli Fradejas Muñoz · 29 de noviembre de 2026**

## Qué significan mis bandas

He construido bandas simétricas utilizando los 24 errores absolutos de desarrollo de cada serie y de su total. Para una referencia del 90 %, utilizo el error que ocupa la posición 23 al ordenar esos 24 valores. Limito el extremo inferior a cero y calculo la banda del total con sus propios errores; no sumo bandas por categoría como si fueran una banda conjunta.

Presento bandas empíricas orientativas, sin garantizar cobertura futura del 90 %. He utilizado desarrollo para seleccionar los modelos y calcular sus radios, por lo que puedo infravalorar incertidumbre. Además, ya había observado los errores puntuales de 2026 antes de diseñar este diagnóstico: no lo presento como una nueva prueba independiente.

| Serie | Meses de 2026 dentro de mi banda | Meses comprobados |
|---|---:|---:|
| Gasolina | 9 | 10 |
| Diésel | 10 | 10 |
| BEV | 7 | 10 |
| PHEV y EREV | 10 | 10 |
| HEV | 9 | 10 |
| Gas | 10 | 10 |
| Hidrógeno | 9 | 10 |
| Total | 9 | 10 |

En el total obtengo una anchura media aproximada de 36.514 turismos por mes. No interpreto esa anchura como incertidumbre anual, ni sumo extremos mensuales para asignar una probabilidad a todo 2027. Para cada horizonte dispongo de solo dos errores de desarrollo: no anuncio una calibración fiable por horizonte. Todavía no puedo validar los horizontes 13 y 14 en la reserva reciente.

## Cómo construyo mis escenarios de grupos

He localizado una tabla pública de GCO que reproduce cuotas de Autos por grupos al cierre de 2024 y atribuye su procedencia a ICEA. Conservo URL, página PDF 42, página impresa 31 y hash en [mis hipótesis](hipotesis_aseguradoras_v1.json). No presento esta tabla histórica como el ranking vigente de 2025. [Fuente pública de GCO](https://www.gco.com/doc/esp/gco/anexos-10-a-19-del-folleto--/29102025_anexos_10_a_19_folleto.pdf).

He utilizado únicamente como pesos hipotéticos las cuotas redondeadas de MAPFRE, Grupo Mutua Madrileña, Allianz, Generali y Grupo AXA. Mantengo el resto del mercado y no normalizo los cinco grupos al 100 %. La suma de los porcentajes redondeados difiere en 0,1 puntos del total mostrado en la fuente; conservo esa diferencia documentada.

Mi cálculo es `matriculaciones estimadas × fracción de alcance × peso histórico`. Exploro fracciones de alcance del 50 %, 75 % y 100 % como supuestos ilustrativos, no como conversiones medidas ni probabilidades de los escenarios.

Si utilizo mi selección experimental de matriculaciones, un alcance del 75 % y los pesos históricos, obtengo estas unidades de oportunidad ponderada para 2027:

| Grupo o resto | Oportunidades hipotéticas, redondeadas |
|---|---:|
| MAPFRE | 166.925 |
| Grupo Mutua Madrileña | 158.891 |
| Allianz | 110.688 |
| Generali | 79.445 |
| Grupo AXA | 68.734 |
| Resto del mercado | 307.963 |

No identifico estas cifras como ventas de pólizas. Las cuotas por primas incluyen un negocio más amplio que los turismos nuevos y no demuestran cuotas de nueva contratación por combustible. Tampoco he observado una serie pública mensual por compañía con la que validar estos repartos. No completo esa ausencia con información privada.

## Cómo utilizo Línea Directa como referencia

He localizado en su informe de 2024 una referencia corporativa de aproximadamente el 8 % de nuevas matriculaciones del segmento eléctrico e híbrido enchufable. He contrastado visualmente la página PDF 140, impresa 129. No he verificado de forma independiente su denominador. [Informe de Línea Directa](https://www.lineadirectaaseguradora.com/documents/1712153/1887619/Informe%2BAnual%2BIntegrado%2B2024%2BES.pdf/b3af9f08-54ae-28a2-4787-80f60ac16a79?t=1741193032077).

Mantengo ese porcentaje como hipótesis sobre mis categorías BEV y PHEV–EREV. Declaro la diferencia de universo: la referencia corporativa también menciona coches y motos y no confirma mi tratamiento de EREV.

Con mi selección experimental y un alcance del 75 %, obtengo unas 17.328 unidades de oportunidad; con la referencia estacional obtengo unas 17.617. No interpreto esa diferencia como un intervalo de confianza ni como una previsión validada de ventas de Línea Directa. Mantengo este ejercicio separado del reparto anterior, porque se solapa con el resto del mercado y no puedo sumarlo de nuevo al total.

![Exploro bandas y sensibilidad de mis supuestos](figures/incertidumbre_y_sensibilidad.png)

## Qué he comprobado y qué mantengo abierto

He comprobado la conservación del volumen con el resto del mercado, el rechazo de pesos superiores al 100 %, los límites no negativos y la imposibilidad de asignar una banda finita del 90 % con este criterio cuando solo dispongo de dos errores.

Mantengo pendiente contrastar la tabla primaria completa de grupos de 2025. Esta limitación no impide mostrar sensibilidad con una referencia histórica claramente identificada, pero sí me impide presentar el reparto como cuotas actuales verificadas. También necesitaría nuevos periodos para evaluar de forma independiente cualquier mejora diseñada después de observar 2026.

He planteado la ejecución mensual, el control de fuentes, el seguimiento de errores y la revisión de modelos en [mi diseño conceptual de operación](operacion_conceptual.md).

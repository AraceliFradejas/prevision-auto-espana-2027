# Cómo mantengo mis diagramas Mermaid

He definido seis flujos en archivos `.mmd`, los he validado y he generado sus imágenes con Mermaid CLI 12.2.0. Conservo el mismo contenido en [mi página de flujos](../flujos_mermaid.md), que puedo visualizar en GitHub sin instalar el generador.

He utilizado `mermaid_config.json` para mantener la tipografía y los colores. Para reproducir una imagen, después de instalar Mermaid CLI y disponer de un navegador compatible con Puppeteer, ejecuto desde la raíz del repositorio:

```bash
npx --package @mermaid-js/mermaid-cli@12.2.0 mmdc -i docs/diagramas/01_flujo_completo.mmd -o docs/diagramas/01_flujo_completo.png -c docs/diagramas/mermaid_config.json --size 2000 -s 2 -b white
```

Si mi instalación requiere indicar un navegador, utilizo la opción `-p` con una configuración local de Puppeteer; no comparto un perfil personal del navegador. Para actualizar el Markdown integrado, ejecuto `python src/documentar_flujos.py`.

En la memoria explico cada diagrama con detalle y ejemplos. No interpreto las flechas de un flujo como evidencia de causalidad entre variables del mercado.

Conservo además el [flujo de sensibilidad económica](07_sensibilidad_economica.mmd), trasladado desde la nota auxiliar a la documentación canónica de diagramas.

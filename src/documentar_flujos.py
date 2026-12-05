"""Integro mis fuentes Mermaid en una página que GitHub puede representar."""
from prevision_auto import ROOT

titles = ['Proceso completo', 'Cortes temporales',
          'Cálculo de una predicción', 'Errores y bandas',
          'Escenarios aseguradores', 'Propuesta de seguimiento', 'Sensibilidad económica']
files = sorted((ROOT / 'docs/diagramas').glob('*.mmd'))
if len(files) != len(titles):
    raise ValueError('Necesito las siete fuentes Mermaid previstas')
intro = '# Diagramas del proceso de previsión\n\nConservo siete diagramas editables para defender el flujo ejecutado y distinguirlo del seguimiento conceptual. Los relaciono con mi memoria y mis scripts.\n\n'
body = ''.join('## ' + title + '\n\n```mermaid\n' + path.read_text() +
               '```\n\n[Consulto el archivo editable](diagramas/' + path.name + ')\n\n'
               for title, path in zip(titles, files))
(ROOT / 'docs/flujos_mermaid.md').write_text((intro + body).rstrip() + '\n')
print('He integrado mis siete flujos Mermaid')

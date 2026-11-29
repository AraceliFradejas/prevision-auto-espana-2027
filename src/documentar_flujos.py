"""Integro mis fuentes Mermaid en una página que GitHub puede representar."""
from prevision_auto import ROOT

titles = ['Explico el proceso completo', 'Explico mis cortes temporales',
          'Explico cómo obtengo una predicción', 'Explico errores y bandas',
          'Explico los escenarios aseguradores', 'Explico mi seguimiento conceptual']
files = sorted((ROOT / 'docs/diagramas').glob('*.mmd'))
if len(files) != len(titles):
    raise ValueError('Necesito las seis fuentes Mermaid previstas')
intro = '# Cómo explico mi proyecto con Mermaid\n\nConservo seis diagramas editables para defender el flujo ejecutado y distinguirlo del seguimiento conceptual. Los relaciono con mi memoria y mis scripts.\n\n'
body = ''.join('## ' + title + '\n\n```mermaid\n' + path.read_text() +
               '```\n\n[Consulto el archivo editable](diagramas/' + path.name + ')\n\n'
               for title, path in zip(titles, files))
(ROOT / 'docs/flujos_mermaid.md').write_text((intro + body).rstrip() + '\n')
print('He integrado mis seis flujos Mermaid')

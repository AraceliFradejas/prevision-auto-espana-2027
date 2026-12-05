"""Compongo mi memoria editable a partir del relato y mis ejemplos numéricos.

Necesito python-docx y Pillow. Verifico el documento renderizado antes de entregarlo.
"""
import argparse
import json
from pathlib import Path
import re

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image

from prevision_auto import ROOT


def text_math(text):
    run = OxmlElement('m:r')
    item = OxmlElement('m:t')
    item.text = text
    run.append(item)
    return run


def equation(doc, name):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    outer, math = OxmlElement('m:oMathPara'), OxmlElement('m:oMath')
    label = {'mae': 'MAE = ', 'rmse': 'RMSE = ', 'wape': 'WAPE = '}[name]
    math.append(text_math(label))
    fraction = OxmlElement('m:f')
    numerator, denominator = OxmlElement('m:num'), OxmlElement('m:den')
    def variable(predicted=False):
        base = text_math('y')
        if predicted:
            accent = OxmlElement('m:acc')
            props = OxmlElement('m:accPr')
            mark = OxmlElement('m:chr')
            mark.set(qn('m:val'), '\u0302')
            props.append(mark)
            element = OxmlElement('m:e')
            element.append(base)
            accent.extend([props, element])
            base = accent
        subscript = OxmlElement('m:sSub')
        element, sub = OxmlElement('m:e'), OxmlElement('m:sub')
        element.append(base)
        sub.append(text_math('t'))
        subscript.extend([element, sub])
        return subscript
    numerator.append(text_math('∑ '))
    error = [text_math('(' if name == 'rmse' else '|'), variable(True), text_math(' − '), variable(), text_math(')' if name == 'rmse' else '|')]
    if name == 'rmse':
        squared = OxmlElement('m:sSup')
        element, sup = OxmlElement('m:e'), OxmlElement('m:sup')
        element.extend(error)
        sup.append(text_math('2'))
        squared.extend([element, sup])
        numerator.append(squared)
    else:
        numerator.extend(error)
    if name == 'wape':
        denominator.append(text_math('∑ '))
        denominator.append(variable())
    else:
        denominator.append(text_math('n'))
    fraction.extend([numerator, denominator])
    if name == 'rmse':
        radical = OxmlElement('m:rad')
        props = OxmlElement('m:radPr')
        hide = OxmlElement('m:degHide')
        hide.set(qn('m:val'), '1')
        props.append(hide)
        value = OxmlElement('m:e')
        value.append(fraction)
        radical.extend([props, OxmlElement('m:deg'), value])
        math.append(radical)
    else:
        math.append(fraction)
    if name == 'wape':
        math.append(text_math(' × 100'))
    outer.append(math)
    para._p.append(outer)


def clean(text):
    return re.sub(r'`([^`]+)`', r'\1', re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)).replace('**', '')


def table(doc, rows, widths=None, size=10):
    tab = doc.add_table(rows=0, cols=len(rows[0]))
    tab.alignment = WD_TABLE_ALIGNMENT.CENTER
    tab.autofit = False
    if widths is None:
        widths = [6.9 / len(rows[0])] * len(rows[0])
    for column, width in zip(tab.columns, widths):
        column.width = Inches(width)
    for i, values in enumerate(rows):
        row = tab.add_row()
        props = row._tr.get_or_add_trPr()
        no_split = OxmlElement('w:cantSplit')
        props.append(no_split)
        if i == 0:
            props.append(OxmlElement('w:tblHeader'))
        for j, (cell, value) in enumerate(zip(row.cells, values)):
            cell.width = Inches(widths[j])
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            tcpr = cell._tc.get_or_add_tcPr()
            borders = OxmlElement('w:tcBorders')
            for edge in ['top', 'left', 'bottom', 'right']:
                border = OxmlElement('w:' + edge)
                for key, val in [('val', 'single'), ('sz', '5'), ('color', 'D9D9D9')]:
                    border.set(qn('w:' + key), val)
                borders.append(border)
            tcpr.append(borders)
            margins = OxmlElement('w:tcMar')
            for side in ['top', 'left', 'bottom', 'right']:
                item = OxmlElement('w:' + side)
                item.set(qn('w:w'), '55' if side in ['top', 'bottom'] else '85')
                item.set(qn('w:type'), 'dxa')
                margins.append(item)
            tcpr.append(margins)
            fill = OxmlElement('w:shd')
            fill.set(qn('w:fill'), '24476A' if i == 0 else ('F0F4F7' if i % 2 == 0 else 'FFFFFF'))
            tcpr.append(fill)
            para = cell.paragraphs[0]
            para.paragraph_format.space_after = Pt(2)
            para.paragraph_format.space_before = Pt(2)
            para.paragraph_format.line_spacing = 1.05
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            run = para.add_run(clean(str(value)))
            run.font.size = Pt(size)
            run.font.bold = i == 0
            run.font.color.rgb = RGBColor.from_string('FFFFFF' if i == 0 else '000000')
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return tab


def number(value, decimals=3):
    return f'{value:,.{decimals}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def picture(doc, path, caption):
    width, height = Image.open(path).size
    physical_width = min(6.9, 5.7 * width / height)
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.keep_with_next = True
    run = para.add_run()
    inline = run.add_picture(str(path), width=Inches(physical_width))
    inline._inline.docPr.set('descr', caption)
    cap = doc.add_paragraph(caption, style='Caption')
    cap.paragraph_format.space_after = Pt(10)


def add_link(doc, label, url):
    para = doc.add_paragraph()
    para.paragraph_format.space_after = Pt(2)
    relation = doc.part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    link = OxmlElement('w:hyperlink')
    link.set(qn('r:id'), relation)
    run = OxmlElement('w:r')
    props = OxmlElement('w:rPr')
    color = OxmlElement('w:color')
    color.set(qn('w:val'), '24476A')
    props.append(color)
    run.append(props)
    text = OxmlElement('w:t')
    text.text = label
    run.append(text)
    link.append(run)
    para._p.append(link)


def prose(doc, text, bullet=False):
    """Compongo texto o una viñeta nativa y conservo el énfasis del Markdown."""
    para = doc.add_paragraph(style='List Bullet' if bullet else 'Normal')
    para.paragraph_format.keep_together = bullet
    para.paragraph_format.keep_with_next = text.rstrip().endswith(':')
    for part in re.split(r'(\*\*.*?\*\*)', text):
        if not part:
            continue
        bold = part.startswith('**') and part.endswith('**')
        run = para.add_run(clean(part[2:-2] if bold else part))
        run.bold = bold
    return para


def build(output):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    section.top_margin, section.bottom_margin = Inches(.72), Inches(.72)
    section.left_margin, section.right_margin = Inches(.8), Inches(.8)
    normal = doc.styles['Normal']
    normal.font.name = 'Arial'
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.line_spacing = 1.12
    normal.paragraph_format.space_after = Pt(6)
    for name, size in [('Title', 22), ('Subtitle', 12), ('Heading 1', 15), ('Heading 2', 12), ('Caption', 10)]:
        style = doc.styles[name]
        style.font.name = 'Arial'
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.space_before = Pt(12 if 'Heading' in name else 0)
        style.paragraph_format.space_after = Pt(7)
        if name.startswith('Heading'):
            style.paragraph_format.keep_with_next = True
    bullet_style = doc.styles['List Bullet']
    bullet_style.font.name = 'Arial'
    bullet_style.font.size = Pt(11)
    bullet_style.paragraph_format.left_indent = Inches(.22)
    bullet_style.paragraph_format.first_line_indent = Inches(-.15)
    bullet_style.paragraph_format.line_spacing = 1.12
    bullet_style.paragraph_format.space_before = Pt(0)
    bullet_style.paragraph_format.space_after = Pt(4)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = footer.add_run('Araceli Fradejas Muñoz  ·  ')
    run.font.size = Pt(9)
    field = OxmlElement('w:fldSimple')
    field.set(qn('w:instr'), 'PAGE')
    footer._p.append(field)
    doc.core_properties.author = 'Araceli Fradejas Muñoz'
    doc.core_properties.last_modified_by = 'Araceli Fradejas Muñoz'
    doc.core_properties.title = 'Previsión de matriculaciones de turismos en España para 2027'
    lines = (ROOT / 'docs/memoria_defensa.md').read_text().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith('# '):
            doc.add_paragraph(line[2:], style='Title')
        elif line.startswith('## '):
            doc.add_heading(line[3:], level=1)
        elif line.startswith('### '):
            doc.add_heading(line[4:], level=2)
        elif line == '<!-- pagebreak -->':
            doc.add_page_break()
        elif line.startswith('<!-- equation:'):
            equation(doc, line.split(':')[1].split()[0])
        elif line.startswith('!['):
            match = re.match(r'!\[([^\]]+)\]\(([^)]+)\)', line)
            picture(doc, ROOT / 'docs' / match[2], match[1])
        elif line.startswith('- '):
            para = prose(doc, line[2:], bullet=True)
            para.paragraph_format.keep_with_next = i + 1 < len(lines) and lines[i + 1].strip().startswith('- ')
        elif line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = [x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.match(r'^:?-+:?$', x) for x in cells):
                    rows.append(cells)
                i += 1
            table(doc, rows, [1.75, 5.15] if len(rows[0]) == 2 else None)
            continue
        elif line.startswith('```'):
            i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                para = doc.add_paragraph()
                para.paragraph_format.space_after = Pt(3)
                run = para.add_run(lines[i])
                run.font.name = 'Courier New'
                run.font.size = Pt(9)
                i += 1
        else:
            para = prose(doc, line)
            if line.startswith(('V(t) =', 'W(t,k) =')):
                para.paragraph_format.keep_with_next = True
        i += 1
    doc.add_page_break()
    doc.add_heading('Anexo numérico: reconstrucción de los cálculos', level=1)
    doc.add_paragraph('He reunido aquí los datos que permiten reconstruir los ejemplos de la memoria. Las tablas están redondeadas para facilitar su lectura; los archivos de cálculo conservan los decimales completos.')
    examples = json.loads((ROOT / 'docs/ejemplos_defensa.json').read_text())
    doc.add_heading('Transformación de las cinco entradas de BEV en enero de 2027', level=2)
    steps = examples['ridge_BEV_enero_2027']['pasos']
    table(doc, [['Variable', 'Entrada', 'Media train', 'Desviación train']] +
          [[r['variable'], number(r['valor_original'], 6), number(r['media_train'], 6), number(r['desviacion_train'], 6)] for r in steps], [1.65, 1.55, 1.85, 1.85])
    doc.add_paragraph('Resto a cada entrada su media y divido por la desviación. Multiplico el resultado estandarizado por el coeficiente para obtener la contribución en turismos.')
    table(doc, [['Variable', 'Estandarizada', 'Coeficiente', 'Contribución']] +
          [[r['variable'], number(r['valor_estandarizado'], 6), number(r['coeficiente'], 6), number(r['contribucion'], 6)] for r in steps], [1.65, 1.75, 1.75, 1.75])
    doc.add_heading('Errores mensuales del total en la reserva de 2026', level=2)
    errors = examples['errores_total_reserva']
    table(doc, [['Mes', 'Observado', 'Predicción', 'Error con signo']] +
          [[r['mes'], number(r['observado'], 0), number(r['prediccion'], 3), number(r['error'], 3)] for r in errors], [1.05, 1.6, 2.1, 2.15])
    table(doc, [['Mes', 'Error absoluto', 'Error cuadrado']] +
          [[r['mes'], number(r['error_absoluto'], 3), number(r['error_cuadrado'], 3)] for r in errors], [1.05, 2.65, 3.2])
    doc.add_paragraph('Divido la suma de errores absolutos por diez para calcular MAE. La divido por el volumen observado para calcular WAPE. Para RMSE divido la suma de cuadrados por diez y tomo la raíz cuadrada.')
    doc.add_heading('Contribuciones de los componentes en 2027', level=2)
    doc.add_paragraph('Calculo la media de las contribuciones absolutas en los doce meses de 2027, excluyendo el nivel o intercepto y la corrección de no negatividad. Utilizo esta medida como descripción del modelo, sin atribuir causalidad ni equipararla con una pérdida de rendimiento al retirar variables.')
    table(doc, [['Propulsión', 'Componente de mayor magnitud', 'Media absoluta en turismos']] +
          [[name, values[0]['componente'], number(values[0]['media_contribucion_absoluta'], 3)]
           for name, values in examples['importancia_componentes_2027'].items()], [1.3, 3.1, 2.5])
    doc.add_page_break()
    doc.add_heading('Referencias públicas y bibliografía', level=1)
    doc.add_paragraph('He utilizado las siguientes fuentes para preparar los datos y justificar los métodos. El snapshot conserva los enlaces, páginas y hashes de cada informe mensual. Ridge está implementado con NumPy; la documentación de Scikit learn se utiliza como referencia conceptual.')
    refs = [
        ('ANFAC y los informes mensuales de matriculaciones', 'https://anfac.com/category/notas-de-matriculacion/'),
        ('GCO y la tabla histórica de Autos 2024 en página PDF 42', 'https://www.gco.com/doc/esp/gco/anexos-10-a-19-del-folleto--/29102025_anexos_10_a_19_folleto.pdf'),
        ('Línea Directa e informe de 2024 en página PDF 140', json.loads((ROOT / 'docs/hipotesis_aseguradoras_v1.json').read_text())['linea_directa_segmento_2024']['fuente']),
        ('Statsmodels y su implementación de ExponentialSmoothing', 'https://www.statsmodels.org/stable/generated/statsmodels.tsa.holtwinters.ExponentialSmoothing.html'),
        ('NumPy y la resolución de sistemas lineales', 'https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html'),
        ('Scikit learn y la explicación conceptual de Ridge', 'https://scikit-learn.org/stable/modules/linear_model.html#ridge-regression-and-classification'),
        ('Forecasting Principles and Practice y el suavizado exponencial', 'https://otexts.com/fpp3/exponential-smoothing.html'),
        ('Mermaid y los diagramas de flujo editables', 'https://mermaid.js.org/syntax/flowchart.html'),
        ('Mi repositorio y sus resultados versionados', 'https://github.com/AraceliFradejas/prevision-auto-espana-2027/tree/main'),
        ('PP, programa de 2026, páginas PDF 43 y 47, propuestas que analizo sin tratarlas como leyes', 'https://www.pp.es/wp-content/uploads/2026/11/PROGRAMA-ELECTORAL-PP-2026-RECONSTRUCCION-NACIONAL.pdf'),
        ('Vox, programa de 2026, páginas PDF 9, 11, 12 y 51', 'https://www.voxespana.es/wp-content/uploads/2026/11/Programa-completo-A5-1.pdf'),
        ('Banco de España, factores de consumo de los hogares, 28 de enero de 2025', 'https://www.bde.es/wbe/es/publicaciones/analisis-economico-investigacion/boletin-economico/2025t5-articulo-01-algunos-factores-explicativos-de-la-debilidad-del-consumo-de-los-hogares-despues-de-la-pandemia.html'),
        ('BCE, consumo, ahorro e incertidumbre, Boletín Económico 1 de 2026, páginas PDF 15 a 19', 'https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesBCE/BoletinEconomicoBCE/2026/Fich/bebce2601-2.pdf'),
        ('Mi escenario postelectoral, fórmulas, fuentes y límites', 'https://github.com/AraceliFradejas/prevision-auto-espana-2027/blob/main/docs/memoria_defensa.md#ampliación-sensibilidad-económica-posterior-al-29n'),
    ]
    for label, url in refs:
        add_link(doc, label, url)
    doc.add_page_break()
    doc.add_heading('Referencias del escenario posterior al 29N', level=1)
    evidence = json.loads((ROOT / 'docs/referencias_escenario_postelectoral.json').read_text())
    doc.add_paragraph('He asignado un código a cada referencia para relacionarla con el análisis: programas oficiales, estudios económicos y noticias de contexto. La fecha de consulta es el 5 de diciembre de 2026. Los porcentajes de sensibilidad son supuestos propios, identificados como H01.')
    doc.add_paragraph(evidence['base_numerica'])
    for source in evidence['referencias']:
        heading = doc.add_heading(source['id'] + '. ' + source['tipo'], level=2)
        citation = doc.add_paragraph(source['autor'] + '. ' + source['titulo'] + '. ' + source['fecha_publicacion'] + '. ' + source['localizador'] + '. Consulta: ' + source['fecha_consulta'] + '.')
        citation.paragraph_format.keep_with_next = True
        add_link(doc, source['id'] + ': documento o noticia original', source['url'])
        doc.add_paragraph(source['uso'] + ' ' + source['limite'])
        if source.get('sha256'):
            para = doc.add_paragraph('SHA-256 de mi copia pública conservada:')
            para.paragraph_format.keep_with_next = True
            run = doc.add_paragraph().add_run(source['sha256'])
            run.font.name = 'Courier New'
            run.font.size = Pt(8)
    doc.add_heading('H01. Supuestos numéricos de la sensibilidad', level=2)
    doc.add_paragraph('Elijo cambios netos de demanda de −5 %, −2 %, 0 %, +2 % y +5 %, y perfiles de transmisión todo el año o solo julio–diciembre. Mantengo pesos de mezcla iguales a uno por defecto. Ningún programa o noticia de mi registro estima esos porcentajes de matriculaciones ni fija julio como fecha efectiva. No los interpreto como probabilidades, elasticidades estimadas o intervalos de confianza.')
    doc.add_paragraph('Calculo las cifras condicionadas con mi base estadística y mi fórmula. Estas fuentes contextualizan mecanismos, sin estimar un efecto electoral.')
    for element in list(doc.styles.element.iter(qn('w:pBdr'))) + list(doc._element.iter(qn('w:pBdr'))):
        element.getparent().remove(element)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    print(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT.parent / 'output/memorias_editables/Memoria_Prevision_matriculaciones_turismos_Espana_2027_Araceli_Fradejas.docx')
    args = parser.parse_args()
    build(args.output)

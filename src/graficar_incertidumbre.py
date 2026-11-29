"""Muestro incertidumbre orientativa y sensibilidad de mi referencia de Línea Directa."""
import csv
import json
from datetime import datetime

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from prevision_auto import ROOT

with (ROOT / 'results/incertidumbre_v1/bandas_2027.csv').open() as file:
    bands = [r for r in csv.DictReader(file) if r['propulsion'] == 'TOTAL']
diag = json.loads((ROOT / 'results/incertidumbre_v1/diagnostico_bandas.json').read_text())
scenario = json.loads((ROOT / 'results/escenarios_v1/resumen_escenarios.json').read_text())
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig, axes = plt.subplots(3, 1, figsize=(12, 12), constrained_layout=True)
dates = [datetime.strptime(r['mes'], '%Y-%m') for r in bands]
axes[0].plot(dates, [float(r['prediccion']) for r in bands], color='#24476A', label='Selección por propulsión')
axes[0].fill_between(dates, [float(r['limite_inferior']) for r in bands],
                     [float(r['limite_superior']) for r in bands], color='#24476A', alpha=.18,
                     label='Banda empírica orientativa; sin garantía del 90 %')
axes[0].set_title('Exploro la incertidumbre del total de 2027 | bandas mensuales, no anuales', loc='left', weight='bold')
axes[0].set_ylabel('Turismos')
axes[0].yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v/1000:.0f} mil'))
axes[0].legend(frameon=False, fontsize=9)
rows = diag['diagnostico_2026']
axes[1].bar([r['propulsion'] for r in rows], [r['cobertura_observada'] * 100 for r in rows], color='#557F91')
axes[1].axhline(90, color='#B96523', linestyle='--', label='Referencia del 90 %, no garantía')
axes[1].set_ylim(0, 110)
axes[1].set_ylabel('Meses cubiertos (%)')
axes[1].set_title('Describo diez meses de 2026 | ya conocidos al diseñar este diagnóstico', loc='left', weight='bold')
axes[1].legend(frameon=False, fontsize=9)
direct = scenario['linea_directa_segmento_anual_no_agregar']
for base, color, label in [('seleccion_modelos_v1', '#24476A', 'Base: selección por propulsión'),
                          ('referencia_estacional', '#B96523', 'Base: referencia estacional')]:
    parts = sorted([r for r in direct if r['base_matriculaciones'] == base], key=lambda x:x['fraccion_alcance'])
    axes[2].plot([r['fraccion_alcance'] * 100 for r in parts],
                 [r['oportunidades_hipoteticas'] for r in parts], marker='o', color=color, label=label)
axes[2].set_title('Exploro mi escenario de Línea Directa | segmento BEV + PHEV–EREV', loc='left', weight='bold')
axes[2].set_xlabel('Fracción hipotética de matriculaciones en mi perímetro (%)')
axes[2].set_ylabel('Oportunidades hipotéticas\n(no ventas de pólizas)')
axes[2].yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v/1000:.0f} mil'))
axes[2].legend(frameon=False, fontsize=9)
for ax in axes:
    ax.grid(axis='y', alpha=.2)
fig.supxlabel('Fuentes: ANFAC y referencia corporativa de Línea Directa 2024 (8 % del segmento). No he demostrado equivalencia de universos ni cuota de 2027.', fontsize=9)
out = ROOT / 'docs/figures/incertidumbre_y_sensibilidad.png'
fig.savefig(out, dpi=160)
plt.close(fig)
print(out)

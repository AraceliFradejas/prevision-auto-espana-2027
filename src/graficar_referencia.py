"""Represento el histórico y los errores de desarrollo; no muestro la reserva."""
import csv
import json
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'results/baseline_v1'
OUT = ROOT / 'docs/figures'
OUT.mkdir(parents=True, exist_ok=True)
with (ROOT / 'data/processed/matriculaciones_mensuales.csv').open() as file:
    rows = list(csv.DictReader(file))
with (DATA / 'backtest_desarrollo.csv').open() as file:
    backtest = list(csv.DictReader(file))
scores = json.loads((DATA / 'metricas_desarrollo.json').read_text())
categories = list(dict.fromkeys(r['propulsion'] for r in rows))
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig, axes = plt.subplots(2, 1, figsize=(12, 9), constrained_layout=True)
for name in categories:
    part = [r for r in rows if r['propulsion'] == name]
    axes[0].plot([datetime.strptime(r['mes'], '%Y-%m') for r in part],
                 [int(r['matriculaciones']) for r in part], label=name, linewidth=1.5)
axes[0].set_title('Analizo la evolución mensual por propulsión | 2021–octubre de 2026', loc='left', weight='bold')
axes[0].set_ylabel('Turismos matriculados')
axes[0].yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v/1000:.0f} mil'))
axes[0].legend(ncol=4, frameon=False, fontsize=9)
axes[0].grid(axis='y', alpha=.2)
total = [r for r in backtest if r['propulsion'] == 'TOTAL']
reference = [r for r in total if r['modelo'] == 'ingenuo_estacional_12']
dates = [datetime.strptime(r['mes'], '%Y-%m') for r in reference]
axes[1].plot(dates, [int(r['observado']) for r in reference], label='Observado', color='#24476A', linewidth=2)
axes[1].plot(dates, [int(r['prediccion']) for r in reference], label='Referencia estacional', color='#B96523', linestyle='--')
axes[1].set_title('Comparo mi referencia con el mercado observado | desarrollo 2024–2025', loc='left', weight='bold')
axes[1].set_ylabel('Turismos matriculados')
axes[1].yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v/1000:.0f} mil'))
axes[1].legend(frameon=False)
axes[1].grid(axis='y', alpha=.2)
fig.supxlabel('Fuente: ANFAC / tablas nacionales. Orígenes: octubre de 2023 y octubre de 2024. No evalúo la reserva de 2026.', fontsize=9)
fig.savefig(OUT / 'historico_y_referencia.png', dpi=160)
plt.close(fig)
print(OUT / 'historico_y_referencia.png')

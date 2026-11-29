"""Comparo mi reserva y muestro las dos estimaciones de 2027 sin intervalos."""
import csv
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from prevision_auto import ROOT


def load(path):
    with path.open() as file:
        return list(csv.DictReader(file))


snapshot = load(ROOT / 'data/processed/matriculaciones_mensuales.csv')
reserve = load(ROOT / 'results/seleccion_v1/backtest_reserva_2026.csv')
forecast = load(ROOT / 'results/seleccion_v1/prevision_2027.csv')
baseline = load(ROOT / 'results/baseline_v1/prevision_referencia_2027.csv')
source = {r['mes']: 0 for r in snapshot}
for row in snapshot:
    source[row['mes']] += int(row['matriculaciones'])
targets = sorted({r['mes'] for r in reserve})
observed = [sum(float(r['observado']) for r in reserve if r['mes'] == t) for t in targets]
selected = [sum(float(r['prediccion']) for r in reserve if r['mes'] == t) for t in targets]
seasonal = [source[f'{int(t[:4])-1}{t[4:]}'] for t in targets]
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig, axes = plt.subplots(2, 1, figsize=(12, 8), constrained_layout=True)
dates = [datetime.strptime(t, '%Y-%m') for t in targets]
axes[0].plot(dates, observed, label='Observado', color='#24476A', linewidth=2)
axes[0].plot(dates, selected, label='Selección congelada', color='#8D4C9D')
axes[0].plot(dates, seasonal, label='Referencia estacional', color='#B96523', linestyle='--')
axes[0].set_title('Evalúo mi selección sin reajustarla | reserva enero–octubre de 2026', loc='left', weight='bold')
for data, label, color, style in [(forecast, 'Selección por propulsión (experimental)', '#8D4C9D', '-'),
                                 (baseline, 'Referencia estacional', '#B96523', '--')]:
    rows = sorted([r for r in data if r['propulsion'] == 'TOTAL'], key=lambda r: r['mes'])
    axes[1].plot([datetime.strptime(r['mes'], '%Y-%m') for r in rows],
                 [float(r['prediccion']) for r in rows], label=label, color=color, linestyle=style)
axes[1].set_title('Comparo dos estimaciones de 2027 | no son ventas de seguros ni datos observados', loc='left', weight='bold')
for ax in axes:
    ax.set_ylabel('Turismos matriculados')
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v/1000:.0f} mil'))
    ax.grid(axis='y', alpha=.2)
    ax.legend(frameon=False, fontsize=9)
fig.supxlabel('Fuente: ANFAC. Reserva: origen octubre de 2025. Previsión: origen octubre de 2026. Todavía no incluyo intervalos evaluados.', fontsize=9)
out = ROOT / 'docs/figures/comparacion_modelos.png'
out.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(out, dpi=160)
plt.close(fig)
print(out)

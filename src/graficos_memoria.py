"""Genero gráficos de una sola escena para que pueda leerlos en la memoria."""
import csv
from datetime import datetime
import json

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from prevision_auto import ROOT


def draw():
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                         'axes.spines.top': False, 'axes.spines.right': False})
    source = json.loads((ROOT / 'docs/snapshot_anfac.json').read_text())
    fig, ax = plt.subplots(figsize=(7.2, 4.6), constrained_layout=True)
    for name, parts in source['armonizacion'].items():
        ax.plot([datetime.strptime(r['month'], '%Y-%m') for r in source['meses']],
                [sum(r['atomic'][k] for k in parts) for r in source['meses']], label=name, linewidth=1.5)
    ax.set_title('Evolución de las matriculaciones por propulsión', loc='left', fontsize=14, weight='bold')
    ax.set_ylabel('Turismos por mes')
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v/1000:.0f} mil'))
    ax.legend(ncol=3, frameon=False, fontsize=9)
    ax.grid(axis='y', alpha=.2)
    fig.supxlabel('Fuente: ANFAC. Enero de 2021 a octubre de 2026.', fontsize=10)
    fig.savefig(ROOT / 'docs/figures/historico_memoria.png', dpi=180)
    plt.close(fig)
    with (ROOT / 'results/seleccion_v1/backtest_reserva_2026.csv').open() as file:
        rows = list(csv.DictReader(file))
    months = sorted({r['mes'] for r in rows})
    dates = [datetime.strptime(m, '%Y-%m') for m in months]
    observed = [sum(float(r['observado']) for r in rows if r['mes'] == m) for m in months]
    prediction = [sum(float(r['prediccion']) for r in rows if r['mes'] == m) for m in months]
    market = {r['month']: r['reported_total'] for r in source['meses']}
    baseline = [market[str(int(m[:4])-1) + m[4:]] for m in months]
    fig, ax = plt.subplots(figsize=(7.2, 4.3), constrained_layout=True)
    for values, label, style in [(observed, 'Observado', '-'), (prediction, 'Selección congelada', '-'), (baseline, 'Referencia estacional', '--')]:
        ax.plot(dates, values, label=label, linestyle=style)
    ax.set_title('Matriculaciones observadas y previstas en 2026', loc='left', fontsize=14, weight='bold')
    ax.set_xticks(dates, ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct'])
    ax.set_ylabel('Turismos por mes')
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v/1000:.0f} mil'))
    ax.legend(frameon=False, fontsize=10)
    ax.grid(axis='y', alpha=.2)
    fig.supxlabel('Fuente: ANFAC. Origen octubre de 2025. Enero a octubre de 2026.', fontsize=10)
    fig.savefig(ROOT / 'docs/figures/reserva_memoria.png', dpi=180)
    plt.close(fig)


if __name__ == '__main__':
    draw()

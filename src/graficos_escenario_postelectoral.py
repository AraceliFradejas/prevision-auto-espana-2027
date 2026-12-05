"""Represento sensibilidades de impacto y calendario, sin atribuirles probabilidades."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]


def build():
    result=json.loads((ROOT/'docs/resultados_escenario_postelectoral_v1.json').read_text())
    totals=result['totales_anuales']
    fig,ax=plt.subplots(figsize=(10,5.5))
    for profile,label,color,marker in [('todo_2027','Transmisión todo el año','#23657e','o'),
                                      ('solo_julio_diciembre','Transmisión julio–diciembre','#668b64','s')]:
        rows=[r for r in totals if r['perfil']==profile]
        ax.plot([100*r['impacto_neto_hipotetico'] for r in rows],
                [r['diferencia_unidades'] for r in rows],label=label,color=color,marker=marker,lw=2)
    ax.axhline(0,color='#777777',lw=1)
    ax.axvline(0,color='#aaaaaa',lw=.8,ls=':')
    ax.set(title='Variación de las matriculaciones bajo supuestos de impacto y calendario',
           xlabel='Cambio neto hipotético de mercado en meses activos (%)',
           ylabel='Diferencia anual frente a mi base (turismos)')
    ax.grid(axis='y',alpha=.2);ax.legend(loc='upper left')
    fig.text(.5,.015,'Sensibilidad no calibrada: no estimo un efecto PP/Vox ni un intervalo de confianza.',ha='center',fontsize=10)
    fig.tight_layout(rect=(0,.04,1,1))
    output=ROOT/'docs/figures/sensibilidad_postelectoral_2027.png'
    fig.savefig(output,dpi=180,bbox_inches='tight');plt.close(fig)
    print(output)


if __name__=='__main__':build()

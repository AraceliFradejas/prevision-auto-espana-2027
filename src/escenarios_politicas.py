"""Comparo mi previsión congelada con sensibilidades económicas, sin estimar causalidad política."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

from prevision_auto import ROOT, write_csv
from escenarios_aseguradores import weights_with_remainder, scenario


def project_month(volumes, impact, transmission, relative_weights):
    if not volumes or set(volumes)!=set(relative_weights):
        raise ValueError('Necesito pesos para todas y solo las propulsiones de mi base')
    if not math.isfinite(impact) or impact<=-1 or not math.isfinite(transmission) or not 0<=transmission<=1:
        raise ValueError('Necesito impacto finito mayor que -1 y transmisión entre cero y uno')
    if any(not math.isfinite(v) or v<0 for v in [*volumes.values(),*relative_weights.values()]):
        raise ValueError('Necesito volúmenes y pesos finitos no negativos')
    total=sum(volumes.values())
    if total<=0:raise ValueError('Necesito una base mensual positiva')
    # Interpolo pesos desde la mezcla original: sin transmisión no altero ni volumen ni composición.
    raw={k:v*((1-transmission)+transmission*relative_weights[k]) for k,v in volumes.items()}
    denominator=sum(raw.values())
    if denominator<=0:raise ValueError('No puedo eliminar todas las propulsiones')
    target=total*(1+impact*transmission)
    return {k:target*v/denominator for k,v in raw.items()}


def run(output, config_path=ROOT/'docs/hipotesis_escenario_postelectoral_v1.json'):
    config=json.loads(config_path.read_text())
    base_path=ROOT/config['base_csv']
    with base_path.open() as file:base=list(csv.DictReader(file))
    months=sorted({r['mes'] for r in base})
    if months!=[f'2027-{m:02}' for m in range(1,13)]:raise ValueError('Necesito los doce meses de 2027')
    monthly=[];annual=[];insurance=[];direct=[]
    insurer_config=json.loads((ROOT/'docs/hipotesis_aseguradoras_v1.json').read_text())
    weights=weights_with_remainder(insurer_config['grupos_primas_2024']['pesos'])
    categories=set(config['pesos_relativos_propulsion'])
    cases=[('escenario_1_base','sin_ajuste',0,[0]*12)]
    for profile,lambdas in config['transmision_mensual'].items():
        if len(lambdas)!=12:raise ValueError('Necesito doce valores de transmisión')
        cases.extend(('escenario_2_condicionado',profile,impact,lambdas) for impact in config['impactos_netos_de_sensibilidad'])
    for name,profile,impact,lambdas in cases:
        for i,month in enumerate(months):
            rows=[r for r in base if r['mes']==month and r['propulsion']!='TOTAL']
            totals=[float(r['prediccion']) for r in base if r['mes']==month and r['propulsion']=='TOTAL']
            volumes={r['propulsion']:float(r['prediccion']) for r in rows}
            if len(rows)!=7 or set(volumes)!=categories or len(totals)!=1 or not math.isclose(sum(volumes.values()),totals[0],abs_tol=1e-6):
                raise ValueError('Mi base mensual no es coherente')
            projected=project_month(volumes,impact,lambdas[i],config['pesos_relativos_propulsion'])
            for category,value in [*projected.items(),('TOTAL',sum(projected.values()))]:
                original=sum(volumes.values()) if category=='TOTAL' else volumes[category]
                monthly.append({'escenario':name,'perfil':profile,'impacto_neto_hipotetico':impact,
                    'mes':month,'transmision':lambdas[i],'propulsion':category,'base':original,
                    'volumen_condicionado':value,'diferencia_unidades':value-original,
                    'naturaleza':'sensibilidad_no_prediccion_politica'})
        for category in sorted(categories|{'TOTAL'}):
            subset=[r for r in monthly if r['escenario']==name and r['perfil']==profile and r['impacto_neto_hipotetico']==impact and r['propulsion']==category]
            original=sum(r['base'] for r in subset);value=sum(r['volumen_condicionado'] for r in subset)
            row={'escenario':name,'perfil':profile,'impacto_neto_hipotetico':impact,'propulsion':category,
                'base':original,'volumen_condicionado':value,'diferencia_unidades':value-original,
                'variacion_anual':value/original-1}
            annual.append(row)
            if category=='TOTAL':
                for fraction in insurer_config['fracciones_alcance']:
                    for group,weight in weights.items():
                        insurance.append({'escenario':name,'perfil':profile,'impacto_neto_hipotetico':impact,
                            'fraccion_alcance':fraction,'grupo':group,'peso_historico_primas':weight,
                            'oportunidades_base':scenario(original,fraction,weight),
                            'oportunidades_condicionadas':scenario(value,fraction,weight),
                            'naturaleza':'oportunidades_no_ventas_observadas'})
        electrified=[r for r in annual if r['escenario']==name and r['perfil']==profile and r['impacto_neto_hipotetico']==impact and r['propulsion'] in insurer_config['linea_directa_segmento_2024']['categorias_aplicadas']]
        for fraction in insurer_config['fracciones_alcance']:
            value=sum(r['volumen_condicionado'] for r in electrified)
            direct.append({'escenario':name,'perfil':profile,'impacto_neto_hipotetico':impact,
                'fraccion_alcance':fraction,'oportunidades_hipoteticas_no_agregar':scenario(value,fraction,insurer_config['linea_directa_segmento_2024']['referencia_nuevas_matriculaciones_segmento'])})
    output.mkdir(parents=True,exist_ok=True)
    for name,rows in [('matriculaciones_mensuales.csv',monthly),('matriculaciones_anuales.csv',annual),('oportunidades_grupos.csv',insurance),('linea_directa_no_agregar.csv',direct)]:write_csv(output/name,rows)
    result={'autora':'Araceli Fradejas Muñoz','fecha':'2026-12-05','hipotesis':config,
        'sha256_base':hashlib.sha256(base_path.read_bytes()).hexdigest(),
        'sha256_configuracion':hashlib.sha256(config_path.read_bytes()).hexdigest(),
        'sha256_codigo':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'totales_anuales':[r for r in annual if r['propulsion']=='TOTAL'],
        'por_propulsion':annual,'grupos':insurance,'linea_directa_separada':direct,
        'impacto_politico_estimado':None,'cambio_metricas_backtest':False,
        'interpretacion':'Conservo mi previsión original y calculo sensibilidades deterministas no calibradas. No selecciono un porcentaje como efecto electoral ni intervalo probabilístico.'}
    (output/'resumen.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result['totales_anuales'],ensure_ascii=False,indent=2))
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'results/escenario_postelectoral_v1')
    parser.add_argument('--config',type=Path,default=ROOT/'docs/hipotesis_escenario_postelectoral_v1.json')
    args=parser.parse_args()
    run(args.output,args.config)

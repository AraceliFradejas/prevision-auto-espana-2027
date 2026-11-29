"""Genero un informe local de resultados para documentar mis evidencias visuales."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
STYLE='<style>body{margin:0;background:#f3f5f6;color:#173248;font:16px/1.5 system-ui,sans-serif}main{max-width:1120px;margin:auto;padding:28px 32px}header{border-bottom:1px solid #c9d3db;padding-bottom:18px}h1{font-size:30px;line-height:1.2;margin:8px 0 12px}h2{font-size:20px}.eyebrow{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#49687c}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:22px 0}.card{background:white;border:1px solid #d8e0e5;padding:14px 18px;border-radius:8px}.value{font-size:28px;font-weight:700}.label,figcaption{font-size:13px;color:#496173}figure{margin:0;background:white;padding:16px;border:1px solid #d8e0e5;border-radius:8px}img{display:block;max-width:100%;margin:auto;max-height:430px}.note{background:#fff5e7;border-left:4px solid #d8913c;padding:12px 16px;font-size:14px;margin-top:18px}footer{font-size:12px;margin-top:14px;color:#496173}table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:8px;border-bottom:1px solid #d8e0e5}</style>'
data=json.loads((ROOT/'docs/resultados_modelos_v1.json').read_text())
rows={r['sistema']:r for r in data['metricas_reserva'] if r['propulsion']=='TOTAL'}
a=rows['seleccion_congelada'];b=rows['ingenuo_estacional_12']
title='Previsión de turismos nuevos para 2027'
cards=[(f"{a['WAPE']*100:.2f} %",'WAPE total de mi selección en reserva'),(f"{b['WAPE']*100:.2f} %",'WAPE total de mi referencia estacional'),('70 meses','Enero de 2021 a octubre de 2026')]
image='../figures/reserva_memoria.png'
caption='Comparo observaciones y previsiones en enero–octubre de 2026, con origen en octubre de 2025.'
note='Mi selección mejora el error del desglose por propulsión un 7,48 %, pero empeora el total frente a la referencia estacional. No interpreto las matriculaciones como pólizas vendidas.'
html='<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+title+'</title>'+STYLE+'<main><header><div class="eyebrow">Máster de Data Science con IA · BIG school · 29 noviembre 2026</div><h1>'+title+'</h1><div>Araceli Fradejas Muñoz · Informe local de resultados</div></header><section class="cards">'+''.join('<div class="card"><div class="value">'+v+'</div><div class="label">'+label+'</div></div>' for v,label in cards)+'</section><figure><img src="'+image+'" alt="Visualización de mis resultados registrados"><figcaption>'+caption+'</figcaption></figure><div class="note">'+note+'</div><footer>Documento de evidencia de solo lectura. No es una aplicación publicada ni una comparación comercial de seguros.</footer></main></html>'
output=ROOT/'docs/evidencias/informe_local.html'
output.parent.mkdir(exist_ok=True)
output.write_text(html)
print(output)

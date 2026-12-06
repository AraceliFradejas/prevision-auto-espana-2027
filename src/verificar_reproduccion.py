"""Regenero mi análisis y contrasto sus resultados con la versión documentada.

No modifico la selección congelada ni los datos de referencia de docs/.
Utilizo tolerancias explícitas para diferencias numéricas entre plataformas.
"""
import csv
import json
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / name).read_text())


def compare_numbers(expected, actual, path="", differences=None):
    differences = {} if differences is None else differences
    if isinstance(expected, dict):
        for key, value in expected.items():
            if key == "sha256_entradas":
                continue  # Comparo valores; los CSV pueden diferir en sus últimos decimales.
            compare_numbers(value, actual[key], path + "/" + key, differences)
    elif isinstance(expected, list):
        if len(expected) != len(actual):
            raise ValueError(f"Longitud incompatible: {path}")
        for i, (left, right) in enumerate(zip(expected, actual)):
            compare_numbers(left, right, path + f"/{i}", differences)
    elif isinstance(expected, (int, float)) and not isinstance(expected, bool):
        tolerance = 1e-6 if path.endswith(("/WAPE", "/cobertura_observada")) else 0.1
        delta = abs(expected - actual)
        if not math.isfinite(actual) or delta > tolerance:
            raise ValueError(f"Resultado incompatible: {path}; diferencia {delta}, tolerancia {tolerance}")
        differences[path] = delta
    elif expected != actual:
        raise ValueError(f"Dato incompatible: {path}")
    return differences


def verify():
    for script in ["prevision_auto.py", "comparar_modelos.py", "evaluar_seleccion.py",
                   "incertidumbre.py", "escenarios_aseguradores.py", "escenarios_politicas.py"]:
        subprocess.run([sys.executable, str(ROOT / "src" / script)], cwd=ROOT, check=True,
                       stdout=subprocess.DEVNULL)
    test_run=subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
                            cwd=ROOT, check=True, capture_output=True, text=True)
    sys.stderr.write(test_run.stderr)
    count=re.search(r'Ran (\d+) tests?',test_run.stderr)
    if not count:raise ValueError('No puedo identificar cuántas pruebas he ejecutado')
    reference = read("docs/resultados_modelos_v1.json")
    checks = {}
    selection = read("results/modelos_v1/seleccion_congelada.json")
    if selection["modelos_por_propulsion"] != read("docs/seleccion_modelos_v1.json")["modelos_por_propulsion"]:
        raise ValueError("La selección regenerada no coincide; no la sustituyo automáticamente")
    checks["metricas_reserva"] = compare_numbers(reference["metricas_reserva"],
                                                read("results/seleccion_v1/metricas_reserva.json"))
    with (ROOT / "results/seleccion_v1/prevision_2027.csv").open() as f:
        rows = list(csv.DictReader(f))
    annual = {category: sum(float(r["prediccion"]) for r in rows if r["propulsion"] == category)
              for category in reference["prevision_2027_anual"]}
    checks["prevision_anual"] = compare_numbers(reference["prevision_2027_anual"], annual)
    monthly = {r["mes"]: {"mes": r["mes"]} for r in rows}
    for row in rows:
        monthly[row["mes"]][row["propulsion"]] = float(row["prediccion"])
    checks["prevision_mensual"] = compare_numbers(reference["prevision_2027_mensual"],
                                                  [monthly[m] for m in sorted(monthly)])
    extra = read("docs/resultados_bandas_escenarios_v1.json")
    checks["bandas"] = compare_numbers(extra["bandas"], read("results/incertidumbre_v1/diagnostico_bandas.json"))
    checks["escenarios"] = compare_numbers(extra["escenarios"], read("results/escenarios_v1/resumen_escenarios.json"))
    political = read("docs/resultados_escenario_postelectoral_v1.json")
    generated = read("results/escenario_postelectoral_v1/resumen.json")
    checks["sensibilidad_economica"] = compare_numbers(
        {k: political[k] for k in ("totales_anuales", "por_propulsion", "grupos", "linea_directa_separada")},
        {k: generated[k] for k in ("totales_anuales", "por_propulsion", "grupos", "linea_directa_separada")})
    report = {"autora": "Araceli Fradejas Muñoz", "resultado": "compatible",
              "seleccion_identica": True, "pruebas": int(count.group(1)),
              "tolerancias": {"recuentos_y_metricas_en_turismos": 0.1, "WAPE_y_cobertura": 1e-6},
              "diferencia_maxima_por_bloque": {k: max(v.values(), default=0) for k, v in checks.items()},
              "total_anual_2027": annual["TOTAL"],
              "criterio": "Compruebo compatibilidad numérica; no una nueva validación estadística ni ventas de pólizas."}
    output = ROOT / "results/validacion_final"
    output.mkdir(parents=True, exist_ok=True)
    (output / "reproduccion.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return report


if __name__ == "__main__":
    verify()

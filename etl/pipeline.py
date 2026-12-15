import argparse
import json
from pathlib import Path
from unidecode import unidecode

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "raw"
GEO_DIR = BASE_DIR / "geo"
OUT_DIR = BASE_DIR / "processed"

POPULACAO_ROO_2025 = 263_708

# Dados oficiais consolidados — SINAN/DVE/SMS Rondonópolis (Plano de Contingência 2027-2028)
SERIE_OFICIAL_MUNICIPAL = {
    "municipio": "Rondonópolis",
    "uf": "MT",
    "codigo_ibge": "5107602",
    "populacao_2025": POPULACAO_ROO_2025,
    "anual": [
        {"ano": 2020, "dengue": 1259, "chikungunya": 0,    "zika": 1, "obitos_dengue": 2, "obitos_chik": 0, "iip_medio": 0.97},
        {"ano": 2021, "dengue": 82,   "chikungunya": 0,    "zika": 0, "obitos_dengue": 1, "obitos_chik": 0, "iip_medio": 0.69},
        {"ano": 2022, "dengue": 321,  "chikungunya": 0,    "zika": 0, "obitos_dengue": 0, "obitos_chik": 0, "iip_medio": 0.70},
        {"ano": 2023, "dengue": 2337, "chikungunya": 5,    "zika": 3, "obitos_dengue": 4, "obitos_chik": 0, "iip_medio": 1.01},
        {"ano": 2024, "dengue": 563,  "chikungunya": 733,  "zika": 2, "obitos_dengue": 0, "obitos_chik": 0, "iip_medio": 1.35},
        {"ano": 2025, "dengue": 2150, "chikungunya": 6144, "zika": 4, "obitos_dengue": 0, "obitos_chik": 2, "iip_medio": 1.12},
    ],
    "parcial_2026_se34": {"dengue": 34, "chikungunya": 10, "zika": 0, "iip_medio": 0.77},
}

UNIDADES_REDE = [
    {"id": "upa-24h", "nome": "UPA 24h Dr. Bolívar Amâncio de Carvalho", "tipo": "UPA", "posto_coleta": True, "coords": [-16.4672, -54.6371]},
    {"id": "hosp-regional", "nome": "Hospital Regional Irmã Elza Giovanella", "tipo": "Hospital", "posto_coleta": False, "coords": [-16.4731, -54.6219]},
    {"id": "hosp-municipal", "nome": "Hospital Municipal Antônio Muniz", "tipo": "Hospital", "posto_coleta": False, "coords": [-16.4690, -54.6315]},
    {"id": "pa-infantil", "nome": "Hospital da Criança (PA Infantil)", "tipo": "PA", "posto_coleta": False, "coords": [-16.4665, -54.6358]},
]


def normalizar_texto(valor: str) -> str:
    return " ".join(unidecode(str(valor)).upper().strip().split())


def classificar_iip(iip: float) -> str:
    if iip < 1.0:
        return "satisfatorio"
    if iip < 4.0:
        return "alerta"
    return "risco"


def gerar_mock_territorios() -> dict:
    # Polígonos simplificados provisórios até a inserção da malha real em etl/geo/
    bairros_mock = [
        ("Vila Operária",        1, 2.9, 310, 890, [-54.660, -16.450]),
        ("Centro",               2, 1.4, 240, 620, [-54.640, -16.465]),
        ("Jardim Atlântico",     3, 3.8, 280, 950, [-54.620, -16.480]),
        ("Parque Universitário", 4, 2.1, 190, 540, [-54.605, -16.460]),
        ("Jardim Primavera",     5, 0.8, 120, 310, [-54.645, -16.485]),
    ]

    features = []
    for nome, estrato, iip, dengue_25, chik_25, (lng, lat) in bairros_mock:
        d = 0.008
        features.append({
            "type": "Feature",
            "properties": {
                "bairro_key": normalizar_texto(nome),
                "nome": nome,
                "estrato_liraa": estrato,
                "iip": iip,
                "risco_iip": classificar_iip(iip),
                "casos_2025": {"dengue": dengue_25, "chikungunya": chik_25, "zika": 0},
                "mock": True,
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [lng - d, lat - d], [lng + d, lat - d],
                    [lng + d, lat + d], [lng - d, lat + d],
                    [lng - d, lat - d],
                ]],
            },
        })

    return {"type": "FeatureCollection", "features": features}


def main():
    parser = argparse.ArgumentParser(description="ETL de arboviroses — Rondonópolis/MT")
    parser.add_argument("--mock", action="store_true", help="Gera territórios sintéticos para dev do front-end")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    (OUT_DIR / "serie_historica.json").write_text(
        json.dumps(SERIE_OFICIAL_MUNICIPAL, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT_DIR / "unidades_saude.json").write_text(
        json.dumps(UNIDADES_REDE, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    if args.mock:
        geojson = gerar_mock_territorios()
        (OUT_DIR / "territorios.geojson").write_text(
            json.dumps(geojson, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print("OK: arquivos gerados em etl/processed/ (modo mock).")
    else:
        print("Modo oficial: adicione as planilhas em etl/raw/ e a malha em etl/geo/ para implementar o merge real.")


if __name__ == "__main__":
    main()

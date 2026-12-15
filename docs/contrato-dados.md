# Contrato de Dados — Painel de Arboviroses (Rondonópolis/MT)

## Entradas esperadas (`etl/raw/` — apenas local, fora do Git)
- **SINAN (Casos):** `agravo` (dengue|chikungunya|zika), `dt_sintomas` ou `sem_epi`, `bairro`, `estrato` (opcional), `faixa_etaria`, `sexo`, `raca_cor`, `evolucao`. Sem nome, CPF, CNS ou endereço residencial.
- **LIRAa / IIP:** `ano`, `ciclo`, `estrato` ou `bairro`, `iip` (%).
- **Malha (`etl/geo/bairros_rondonopolis.geojson`):** polígonos em WGS84 (`EPSG:4326`) com propriedade `nome_bairro` ou `estrato_id`.

## Saídas geradas (`etl/processed/` — versionadas e anonimizadas)
1. **`serie_historica.json`**: totais anuais/mensais municipais (dengue, chikungunya, zika, óbitos, IIP médio e LIRAa) para KPIs e gráficos.
2. **`territorios.geojson`**: FeatureCollection com polígonos dos bairros/estratos + agregação de casos por ano/agravo, taxa de incidência (por 100 mil hab.) e classificação de risco IIP (`< 1%` satisfatório, `1–3,9%` alerta, `>= 4%` risco).
3. **`unidades_saude.json`**: lista de unidades da rede municipal (UBS, UPA, hospitais, laboratório) com `nome`, `tipo`, `posto_coleta` (bool) e `[lat, lng]`.

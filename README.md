# Painel de Arboviroses — Rondonópolis/MT (PET-Saúde: Clima — GT4)

Plataforma web para visualização territorial e cruzamento de dados epidemiológicos (SINAN), entomológicos (LIRAa/IIP) e rede de atenção à saúde em Rondonópolis/MT.

## Stack
- **ETL / Geoprocessamento:** Python, Pandas, GeoPandas, QGIS
- **Front-end:** Next.js, TypeScript, Tailwind CSS, Leaflet

## Estrutura
- `etl/`: scripts de limpeza, anonimização, agregação por bairro/estrato e geração de GeoJSON.
- `web/`: aplicação web interativa (mapa coroplético, filtros e série histórica).
- `docs/`: documentação técnica e dicionário de variáveis.

## Privacidade
Nenhum dado nominal ou endereço residencial é versionado ou exposto. Todas as saídas em `etl/processed/` são agregadas por território.

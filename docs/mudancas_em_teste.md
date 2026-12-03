# Mudanças em teste (o Augustus pode pedir para retirar)

| Data | Mudança | Onde | Como retirar |
|---|---|---|---|
| 01/12/2026 | Projeções das médias nos Logs (cruzamento em X velas com preço parado, preço que força o cruzamento, MA7 do próximo fechamento) | raicher/analyze.py (bloco "Projeções das médias") + seção em prompts/modo_dollynho.md | Apagar a seção "Projeções das médias" do modo_dollynho.md (os Logs param de citar). Para tirar o cálculo também: git revert 62d6d3f |
| 01/12/2026 | Bloco "📣 Versão X" em cada Log (post autoral para o X + gráfico do projeto) | seção "📣 Versão X" em prompts/modo_dollynho.md | Apagar essa seção do modo_dollynho.md |
| 01/12/2026 | Stop de entrada nova na MA21 (MA7 só no lucro) e plano do próximo trade seguindo 686/Diário | seção "Stop de entrada nova e plano do próximo trade" em prompts/modo_dollynho.md; estudo em calibracao/estudo_alvos_stops.md | Apagar essa seção do modo_dollynho.md (volta às regras anteriores) |
| 02/12/2026 | Stop que aperta candle a candle na média perdida (MA7/MA21 do 343, só aperta, a partir do 2º fechamento após a entrada) | seção "Stop que aperta candle a candle na média perdida" em prompts/modo_dollynho.md | Apagar essa seção do modo_dollynho.md (volta à regra de 01/12 09:25: MA7 só com ≥ 0,5% de lucro) — suspensa 02/12 ~20:10 ("pode manter o stop dele por enquanto"); **REATIVADA 02/12 ~22:00** ("pode seguir a regra dele então"), com o stop declarado pelo Dollynho prevalecendo |

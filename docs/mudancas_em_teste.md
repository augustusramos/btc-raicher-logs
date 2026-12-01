# Mudanças em teste (o Augustus pode pedir para retirar)

| Data | Mudança | Onde | Como retirar |
|---|---|---|---|
| 01/12/2026 | Projeções das médias nos Logs (cruzamento em X velas com preço parado, preço que força o cruzamento, MA7 do próximo fechamento) | raicher/analyze.py (bloco "Projeções das médias") + seção em prompts/modo_dollynho.md | Apagar a seção "Projeções das médias" do modo_dollynho.md (os Logs param de citar). Para tirar o cálculo também: git revert 62d6d3f |

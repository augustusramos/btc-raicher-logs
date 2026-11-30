# Placar histórico (dez/2025 – nov/2026) — leitura dele x nossos dados

Gerado por tools/placar_historico.py (30/11/2026). Para cada post de 343, 686 ou Diário do Dollynho,
pega as afirmações "ACIMA/ABAIXO da MAx/EMAx" e "ACIMA/ABAIXO da Média no RSI" (frases de leitura,
sem condicionais/planos) e confere com o nosso fechamento correspondente (Bitstamp).

- 654 posts conferidos, 970 afirmações: **94,4% iguais** (343: 94,8%; 686: 93,3%; Diário: 94,9%).
- 54 divergências; 24 delas com a média a menos de 0,3% do preço (fechamento colado na média).
- Divergências mais comuns: MA7 e MA21 (fechamentos colados), Média do RSI.
- Detalhe linha a linha: calibracao/placar_historico.csv.

Limites: posts "686 e 343" (mistos) ficaram fora; set–nov têm poucos posts com cabeçalho de timeframe no começo.
Este placar mede a LEITURA (dados iguais aos dele). A comparação de DECISÕES (entrar/sair) continua no placar.md, desde 09/11.

# Placar histórico (dez/2025 – nov/2026) — leitura dele x nossos dados

Gerado por tools/placar_historico.py (30/11/2026). Para cada post de 343, 686 ou Diário do Dollynho,
pega as afirmações "ACIMA/ABAIXO da MAx/EMAx" e "ACIMA/ABAIXO da Média no RSI" (frases de leitura,
sem condicionais/planos) e confere com o nosso fechamento correspondente (Bitstamp).

- 689 posts conferidos (inclui os mistos "686 e 343", separados pela 1ª menção ao 343), 1.060 afirmações: **94,0% iguais** (343: 94,8%; 686: 91,8%; Diário: 94,9%).
- 64 divergências; 29 delas com a média a menos de 0,3% do preço (fechamento colado na média).
- Divergências mais comuns: MA7 e MA21 (fechamentos colados), Média do RSI.
- Detalhe linha a linha: calibracao/placar_historico.csv.

Limites: em set–nov muitos posts não trazem o timeframe no começo (continuações de fio) e ficaram fora, para não chutar o timeframe.
Este placar mede a LEITURA (dados iguais aos dele). A comparação de DECISÕES (entrar/sair) continua no placar.md, desde 09/11.

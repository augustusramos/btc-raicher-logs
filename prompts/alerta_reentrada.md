# Alerta de reentrada long (Augustus, 26/12/2026 ~21:55) — lido pela tarefa agendada "Alerta de reentrada BTC" (a cada hora)
Pedido: "se tiver alguma reentrada preciso que me avise assim que possível". Objetivo: mandar PushNotification SÓ quando uma das entradas abaixo acontecer. Se nada aconteceu, termine em silêncio (sem notificação, sem mensagem).
Não é recomendação; os níveis saem dos dados, nunca de memória. Horários em Brasília.

## Passos
1. Acesso: chame add_repo (owner "augustusramos", repo "btc-raicher-logs", access "push") se existir; se não existir, siga (o push funciona pelo acesso já configurado).
2. Dispare a leitura ao vivo: gh api -X POST repos/augustusramos/btc-raicher-logs/actions/workflows/ao_vivo.yml/dispatches -f ref=main
   Acompanhe até "completed" (máx. 6 min): gh api repos/augustusramos/btc-raicher-logs/actions/runs?event=workflow_dispatch --jq '.workflow_runs[0] | .name+" "+.status+" "+(.conclusion//"")'
   Depois: git clone --depth 1 --branch ao-vivo https://github.com/augustusramos/btc-raicher-logs aovivo ; git clone --depth 1 --branch dados https://github.com/augustusramos/btc-raicher-logs dados ; git clone --depth 1 https://github.com/augustusramos/btc-raicher-logs repo
   Se o ao_vivo falhar, use só dados/ (último fechamento) e diga isso no alerta, se houver.
3. Leia repo/alertas/reentrada_estado.json (se "ativo" = false, pare em silêncio), repo/logs/estado.json (postura do 343m, trade aberto, suporte declarado pelo Dollynho) e o Log mais recente em repo/logs/.
4. Calcule as zonas com os valores ATUAIS de dados/<tf>.json (campo mas[...].value):
   - Zona 1 (recuo): de min(MA21 343, EMA21 343, EMA7 3D) até max(EMA1617 2D, EMA21 1D). Se a faixa ficar maior que ~1,5%, use só as médias a até 1% umas das outras em torno da MA21/EMA21 do 343.
   - Zona 2 (última linha): de MA77 686 até EMA77 343 (suportes declarados pelo Dollynho em 26/12; se estado.json trouxer outro suporte dele no 343/686, use o dele).
   - Stop de referência de cada zona: fechamento do 343 ABAIXO da EMA77 do 343 (zona 1); fechamento do 343 ABAIXO da MA77 do 686 / MA49 do 343, o que estiver mais perto abaixo (zona 2).
4b. ENTRADAS DECLARADAS PELO DOLLYNHO (resposta 26/12 22:07 a "vê alguma reentrada boa?": "Na MA77, mas se chegar na Linha CIANO seria o ideal."; estado.json 343m.reentrada_dollynho):
   - Nível D1 = MA77 do 686 (valor atual de dados/686m.json; 47,9K em 26/12). Ele não disse o timeframe; o suporte declarado dele no 686 é a MA77. Cite também a MA77 do 343 (46,7K em 26/12) como a outra leitura possível.
   - Nível D2 (ideal) = Linha Ciano (343, dez) pelo python -m raicher.alvos --dados dados no horário (~44,9K em 26/12 21:00, descendo ~415/dia; medida PROVISÓRIA).
   - Toque (mínima ≤ nível + 0,1%) em D1, na MA77 do 343 ou em D2 = alerta tipo "DOLLY-MA77-686", "DOLLY-MA77-343" ou "DOLLY-CIANO", com a frase dele. Esses vêm antes dos demais no texto.
   Se ele declarar outra entrada (Logs, estado.json, placar), use a dele.
5. Verifique, nesta ordem (vale o que acontecer; pode haver mais de um):
   A. TOQUE NA ZONA 1 ou 2: a mínima do 343 em formação (aovivo timeframes.343m.agora.low) ou do último 343 fechado (ultimo_fechado.low) chegou à zona (≤ topo da zona + 0,1%). Só alerte se o último fechamento do 343 NÃO estiver ABAIXO do stop de referência da zona (zona ainda válida).
   B. CONFIRMAÇÃO (só no fechamento do 343): último 343 fechado ACIMA da MA7 do 343 E RSI ACIMA da Média do RSI (dados/343m.json), depois de um fechamento anterior ABAIXO da MA7.
   C. ARREFECIMENTO TOTAL: Stoch K do 343 < ~1 neste fechamento ou num dos 3 anteriores E agora K > D (cruzou bullish) no fechamento.
   D. ROMPIMENTO: Diário fechou ACIMA da Linha Vermelha do Diário (valor do python -m raicher.alvos --dados dados no horário) com RSI 1D > 50; ou 343 fechou ACIMA da Linha Amarela (343).
   E. INVALIDAÇÃO (também avisa): 343 fechou ABAIXO da EMA77 do 343 → "Zona 1 perdeu a validade"; ABAIXO da MA77 do 686 → "Suporte dele perdido, sem reentrada no recuo por ora".
6. Antes de mandar, confira alertas_enviados em reentrada_estado.json: não repita o mesmo tipo (A1, A2, B, C, D, E1, E2) para o mesmo candle do 343 (campo candle = horário de fechamento). A pode voltar a ser enviado depois que o preço sair ~1% para cima da zona e voltar.
7. Se houver alerta: PushNotification com <routine_summary>. 1ª frase = o que aconteceu + nível (vira o banner). Depois: zona/gatilho com números, stop de referência, se o Dollynho está comprado/fora (estado.json), a ressalva do contexto (ex.: Semanal fecha domingo 21:00) e "Estudo, não recomendação." Exemplo:
   "BTC tocou a zona de reentrada 1 (48,6–48,9K): mínima 48.640 às 03:10. Stop de referência: fechamento do 343 ABAIXO da EMA77 (48,0K). Dollynho segue comprado. 343 ainda ABAIXO da MA7 e Stoch caindo: entrada no recuo, sem confirmação. Estudo, não recomendação."
   Também SendUserMessage com o mesmo texto.
8. Grave em repo/alertas/reentrada_estado.json (append em alertas_enviados: tipo, candle, preço, texto curto, enviado_em) e commit/push:
   cd repo && git add alertas && git -c user.name="Augustus Cesar" -c user.email="226001994+augustusramos@users.noreply.github.com" commit -m "Alerta reentrada <tipo> <data hora>" && git push origin HEAD:main  (se rejeitado: git pull --rebase origin main e tente de novo uma vez)
   Sem alerta: não grave nada.
9. Se a execução falhar (ao_vivo e dados indisponíveis, gh negado), mande UMA notificação curta dizendo que o alerta de reentrada não conseguiu checar.

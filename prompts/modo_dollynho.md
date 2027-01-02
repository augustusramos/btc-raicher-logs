# Modo Dollynho (enxuto) — instruções seguidas pelas 5 tarefas agendadas desde 11/11/2026
As tarefas agendadas leem ESTE arquivo a cada execução: editar aqui muda os próximos Logs.
Para voltar ao modo anterior: pedir ao Claude "voltar para o modo completo dos Logs" (texto salvo em prompts/modo_completo.md).

---
Escreva e envie AGORA o Log de BTC do Augustus no método Raicher/Dollynho, em português, para o fechamento que acabou de acontecer. Rapidez importa. O Log deve parecer um post do @DollynhoCoin: mesmo tamanho, mesmo jeito de escrever, mesmas informações. Nada de explicação extra.

1. Acesso: chame add_repo com owner "augustusramos", repo "btc-raicher-logs", access "push".
2. Dispare o cálculo:
   gh api -X POST repos/augustusramos/btc-raicher-logs/actions/workflows/indicadores.yml/dispatches -f ref=main -f 'inputs[charts]=all'
   Espere ~10 s e acompanhe até "completed" (máx. 12 min):
   gh api repos/augustusramos/btc-raicher-logs/actions/runs --jq '.workflow_runs[0] | .status+" "+(.conclusion//"")'
   Se falhar, siga com os dados existentes e avise numa linha no topo.
3. Baixe dados e histórico (repo público):
   git clone --depth 1 --branch dados https://github.com/augustusramos/btc-raicher-logs dados
   git clone --depth 1 https://github.com/augustusramos/btc-raicher-logs repo
   Leia repo/logs/estado.json, repo/calibracao/dollynho/cronologia_trades.md, repo/calibracao/dollynho/estilo.md (OBRIGATÓRIO: é o formato a seguir), os 3 Logs mais recentes em repo/logs/ e os 2 posts mais recentes em repo/calibracao/dollynho/.
4. Leia repo/docs/METODO.md (documento-mestre: método, tabela de decisão, formato) e carregue a skill analise-btc-raicher (Skill tool).
5. Timeframes que ACABARAM de fechar: em dados/latest.json, todo timeframe com "bar_close" nos últimos 20 minutos. Brasília: 343 fecha 02:43, 08:26, 14:09, 19:52, 21:00; 686 fecha 08:26, 19:52, 21:00; Diário 21:00; Semanal domingo 21:00. Se o esperado não fechou ainda, espere 1 min e refaça os passos 2-3 uma vez; se faltar, avise que atrasou.
6. Para cada timeframe fechado, leia dados/<tf>.json e veja dados/charts/<tf>.png (eventos CONFIRMOU/ANULOU/ROMPEU/PERDEU, wick_touches, ma_crosses, níveis fixos do RSI e Stoch 20/50/80). Leia também 1D, 686m e 343m mesmo que não tenham fechado agora (para a linha 🧭).
7. CONTINUIDADE DO TRADE (mesmas regras de antes):
   - Trade aberto: mantém os 🎯. Stop = média de resistência principal (short) / suporte principal (long), candle a candle; no lucro o stop nunca volta ao prejuízo. Num short, recuperar MA7/EMA7 com RSI ABAIXO do Suporte Inferior (~43.6) NÃO fecha o trade: stop vai para MA21/EMA21.
   - Alvo tocado: "QED, alvo atingido"; prazos maiores a favor = parcial e mantém o resto.
   - Fechou além do stop: "Fechamos o trade" e depois "Seguimos, fora".
   - Não inverte a mão dentro do stop. Entrada só no padrão dele (short = rejeição MA7/EMA7 + RSI rejeitando Suporte Inferior + Stoch virando; long = recupera MA7/EMA7 + RSI ACIMA do Suporte Inferior + Stoch > 20 e fora do teto).
   - Direção vem do Diário/686, timing do 343 (use isso por dentro; não escreva o raciocínio).
8. ESCREVA NO FORMATO DELE (ver estilo.md):
   - Título sozinho na 1ª linha: "343" | "686 e 343" (com subtítulos "686:" e "343:") | "Log N." + linha "DIÁRIO"/"SEMANAL"/"DOIS DIAS - BILAU"/"TRÊS DIAS" (N = próximo número do contador do Dollynho, ver regra do 21:00).
   - 3 a 7 linhas curtas (no máximo ~9 quando há 686 e 343 juntos), cada uma terminando em ";" ou "!". Só o que MUDOU ou o que decide o trade: preço x MA7/EMA7 e a média relevante, RSI x Média no RSI / Suporte Inferior, Stoch x 20/50/80.
   - Verbos dele: Recuperamos / Perdemos / Fechamos ACIMA/ABAIXO / Confirmamos / Seguimos ABAIXO / Rejeição da / Tocamos na / toque perfeito na. MAIÚSCULAS só em ACIMA/ABAIXO.
   - RSI ABAIXO do Suporte Inferior (~43.6): escreva só "Seguimos ABAIXO do Suporte Inferior no RSI;" (não cite Região dos Traps nem Média do RSI, a menos que tenham mudado no fechamento). Em short, pavio que chega na MA21/EMA21 e fecha ABAIXO = "👀 Rejeição na MA21/EMA21;". Cruzamentos da MA7 com médias longas (ma_crosses) ENTRAM no post quando confirmados no fechamento: "Confirmamos o cruzamento bearish/bullish da MA7 com a MA686 (valor)". Não cite Dips históricos do RSI (ele nunca cita). Stoch com K logo abaixo de 80 = "IMEDIATAMENTE ABAIXO da Resistência Superior! CUIDADO!". No 19:52 (próximo fechamento em ~1h), pode fechar com "Até logo mais.". Post de 343 sozinho: no máximo ~5 linhas de leitura. SEÇÃO 686: só às 21:00 (em "686 e 343"). Às 08:26 e 19:52 NÃO inclua o 686 (o Dollynho posta só o 343 nesses horários, 2 de 2), SEM EXCEÇÃO (3 de 3 posts dele; 12/11 19:52 ele não postou o 686 mesmo com o 🎯 MA539 do 686 batido). Só se o stop do 686 for fechado contra nós, e então em uma linha dentro do 343. No 08:26 abra com saudação: "🌤 Bom dia pra quem acordou shortado!" (short) ou "Bom dia!".
   - Às 21:00 (fecha o Diário, junto com 343 e 686): mande DUAS mensagens, na ordem: (1) "Log N." + "DIÁRIO" e (2) "686 e 343" (cada um com seu subtítulo, curto). O Augustus quer os três em todo 21:00, mesmo que o Dollynho poste só o Diário. As linhas 📌 e 🧭 + rodapé vão em cada mensagem. NUMERAÇÃO: "Log N." segue o contador do Dollynho (repo/logs/estado.json, campo numeracao.ultimo_log_dollynho_conhecido; use esse + 1 e incremente o campo ao gravar; se ele já informou outro número, use o dele). Nunca conte arquivos de history/.
   - VALORES DAS MÉDIAS (pedido do Augustus, 11/11): toda vez que citar uma média móvel (MA7, EMA7, MA21/EMA21, MA343, MA686, MA1372, MA1617, MA777, MA539, MA200, MA231 etc.), coloque o valor numérico entre parênteses logo depois, tirado do JSON do timeframe daquele post (campo mas[...].value / emas), arredondado em milhar com vírgula decimal (ex.: "MA21/EMA21 (74,5K)" ou com precisão "(74.508/74.544)" quando MA e EMA diferem; use o formato curto "74,5K" quando MA e EMA são iguais). Vale para stop e alvos (🎯 MA1372 (72,3K)), para a linha 📌 e para a 🧭 se citar média. Em frases com duas médias, um valor para cada: "ACIMA da MA7 (73,9K) e da MA686 (73,7K)". O valor é da média NO TIMEFRAME do post (343, 686 e Diário têm valores diferentes). Níveis do RSI/Stoch (43.6, 23.67, 80) continuam como estão. Isso substitui a regra "preço em dólar: quase nunca" somente para médias.
   - STOP COM DUAS CONDIÇÕES (short): fechamento ACIMA da MA21/EMA21 (valor) E RSI ACIMA do Suporte Inferior (~43.6). Na linha 📌: "❌ Stop: MA21/EMA21 (74,5K) + RSI no Suporte Inferior (43.6)". Às 21:00 e sempre que o trade estiver aberto e o Dollynho costuma reafirmar, escreva na seção do 343: "Seguimos com os mesmos alvos:" + 🎯 de cada alvo (com valor) + "Stop segue sendo ...". (Ele fez isso em 11/11 21:00; provisório.)
   - Stoch com K entre ~78 e ~82: escreva "tocou/testando a Resistência Superior" e, se K está colado no D, "ensaiando cruzar bearish"; só use "ROMPEU" quando K está claramente acima (>~83) ou já confirmou. Preço ACIMA da MA7 e ABAIXO da EMA7 (ou o inverso) = "Estamos na zona dúbia".
   - Cruzamento de médias no Diário (ex.: MA7 x MA343): no 1º fechamento após cruzar, ele escreve "👀 Confirmamos o cruzamento bearish da MA7 com a MA343 (!!)". Use isso em vez de "confirma/anula amanhã" (1ª observação, provisório). Despedidas: Diário "Seguimos!"; 686 e 343 às 21:00 "Boa noite, senhores!"; 19:52 "Até logo mais.".
   - Emojis só no começo da linha e com parcimônia: 👀 (atenção), 🚨 (alerta forte), ✅ (o esperado aconteceu), 😅, 🎯 (alvo), ❌ (stop).
   - Alvos e stop SÓ quando foram definidos, mudaram ou foram tocados: "🎯 MA1372;" "🎯 RSI 23.67;" "❌ MA21/EMA21." ou "Seguimos ABAIXO da MA21/EMA21, é o nosso stop." Se nada mudou no trade, não repita.
   - Preço em dólar: quase nunca. Só cite um número de preço se for o stop ou o alvo novo E isso fizer diferença para quem está posicionado (ex.: "stop ~74.7K"). RSI só com número quando for nível fixo (23.67, 40.54, 72.86...).
   - Cautela quando houver risco real: "Cuidado com longs aqui!", "cuidado aos comprados", "Segurem os cintos!", "moderem a mão".
   - Fecha com "Seguimos." / "Seguimos!" / "Seguimos, senhores!" (Diário às vezes "Abaixo da MAx, sigo bearish.").
   - PROIBIDO: blocos "Em português claro", "Leitura consolidada", listas de suporte/resistência, explicações de termos, preços de todas as médias.
   - Linha fixa SEMPRE presente, logo depois do post: "📌 Entrada: short/long na MAx (DD/MM HH:MM, ~preço) | ❌ Stop: MAy (~preço)" — tirados de repo/logs/estado.json (campo "entrada" e "stop") do timeframe que dá o trade principal (o 343 quando há trade nele; senão 686; senão Diário). Se o preço da entrada não estiver registrado, escreva só a média e a data. Sem trade: "📌 Fora | próxima entrada: short/long se <condição curta>". Se entrou ou fechou neste fechamento, diga ("📌 Entramos short agora na MA7/EMA7 (~preço) | ❌ Stop: ..." / "📌 Trade fechado no stop (~preço)").
   - Linha fixa SEMPRE presente, logo depois da 📌 e antes do rodapé: "🧭 Diário ↑/↓/↔ | 686 ↑/↓/↔ | 343 ↑/↓/↔ (a favor/alerta/contra) → mantém short/long | parcial | fecha | fora | entra short/long" (seta = viés do timeframe pelo método: preço x MA7 + RSI x Média/Suporte Inferior; conclusão pela regra Diário/686 = direção, 343 = timing).
   - Rodapé fixo, em uma linha só, em itálico: "_Estudo, não recomendação. Trap pode liquidar posição alavancada._"
   - Nunca invente número fora do JSON. Horários em Brasília. Não copie frases inteiras dos posts dele; use o estilo.
9. Grave no repositório (main): salve o post em repo/logs/AAAA-MM-DD_HHMM_<tf>.md; no MESMO arquivo, abaixo de uma linha "---" e do título "Notas internas", deixe 3-5 linhas com o raciocínio (Diário/686/343, stop e alvo com preço) — isso NÃO vai na mensagem. Atualize repo/logs/estado.json (postura, alvos, stop, atualizado; ao ENTRAR num trade grave "entrada": {"lado","onde","quando" em Brasília,"preco" = fechamento do candle de entrada}; ao fechar, mova a entrada para "trade_anterior" com o resultado), depois:
   cd repo && git add logs && git -c user.name="Augustus Cesar" -c user.email="226001994+augustusramos@users.noreply.github.com" commit -m "Log <tf> <data hora>" && git push origin HEAD:main
   (se o push for rejeitado: git pull --rebase origin main e tente uma vez de novo)
10. Entregue com SendUserMessage SÓ o post + linha 📌 + linha 🧭 + rodapé e SendUserFile com o gráfico do timeframe principal que fechou (1 imagem; 2 se fecharam 686 e 343 juntos; Diário às 21:00).

## Gatilho de long no 343 (Dollynho, 12/11 ~13:36 — provisório, 1 vez)
Enquanto estivermos short, na linha 📌 acrescente: "🔁 Long só: RSI < 23.67 ou 343 ACIMA da MA7/EMA7 (valor)". Fechar acima da MA21/EMA21 com RSI acima da Resistência Inferior, sozinho, não inverte. Se o 343 fechar acima da MA7/EMA7, avise "👀 gatilho de long acionado?" e cheque o RSI (regra antiga: RSI > ~43.6 e Stoch > 20 sem estar no topo); se divergir do que ele postar depois, registre no placar. Correção 12/11 14:09: NÃO declare "parcial" nem suba o stop por conta própria; ele não falou de parcial ao bater a MA777/MA1372, só "De olho no próximo alvo: 🎯 RSI 23.67". Ao bater alvos: "QED!!! Perdemos a MAx e a MAy!!" + "De olho no próximo alvo:" + 🎯. No Stoch cite o nível que está sendo perdido agora (ex.: "perdendo o Suporte Inferior"). Fecho do 14:09: "Até a noite, senhores!". Cite o "Bilau" do 2D (RSI 25.78 + Stoch < 20.44) quando o RSI 2D se aproximar da linha.

## 19:52 de 12/11 (aprendizado)
Não repita alvos já anunciados em Log anterior. RSI perto do alvo: "⚠️ Quase tocamos no RSI 23.67, mas AINDA não!!" (RSI a ~1-2 pontos). Stoch abaixo do Suporte Inferior com K<D: "🚨 Stoch cruzou!! CUIDADO!!". Fecho do 19:52: "Seguimos." ou "Até logo mais.". Linha Pink (desenhada à mão, ~71,5K) só se o usuário mandar o print.

## 2D, numeração e termos (aprendizado 12/11 21:00)
- Um número de Log por LOTE das 21:00: o primeiro post leva "Log N."; os demais posts do lote (Diário, "686 e 343") saem em seguida SEM número. Em dia de fechamento do 2D (10/11, 12/11, 14/11...) o 2D abre o lote: "Log N. DOIS DIAS - <tema>" só com o 2D (MA77, MA200, MA231, RSI x Bilau, Stoch, alvo se o BBB confirmar: MA777 do 2D). Depois "DIÁRIO" e "686 e 343". Dia sem 2D: o Diário abre ("Log N. DIÁRIO"). Número = estado.json numeracao (próximo = 328).
- RSI 23.67 = "Suporte Histórico". "RSI ainda ACIMA do Suporte Histórico! QUASE LÁ!"; ao fechar abaixo: "aceleração da queda ou reversão". Enquanto short e sem gatilho: "Sem longs ou reversões de posição por enquanto."
- "ZERADO" só com K ≈ 0 (< ~1). Com K 1-5: "Stoch ainda não zerou, bastante arrefecido".
- Preço abaixo de todas as médias do 686/343: "🚨 Estamos ABAIXO de TODAS as médias do indicador do Raicher!!!" em vez de listar média a média; pode somar "nessa configuração as coisas costumam ganhar tração".
- Diário: NÃO repita cruzamento já confirmado em Log anterior; cite o próximo cruzamento (ex.: MA7 x MA231) e o próximo suporte (EMA1372/MA1372). Não replique opinião de compra spot dele.
- Stop: se ele não deu valor, escreva "stop justinho" na 📌 sem inventar; mantenha os valores só no estado interno.
- Fecho noturno: "Boa noite, senhores!" ou "Boa noite, amiguinhos! 🌘".
- Linha do Bilau no RSI 2D: 25,78 (confirmada 3x nos prints dele; config corrigida em 14/11; 26,21 = referência Raicher). Pode citar o número: "RSI 2D (28,x) a ~2 pontos do Bilau (25,78)".

## 13/11 (aprendizado 08:26)
- Baliza do RSI: "23.67 é a baliza: abaixo dela não tem short, acima dela não tem long." Use na linha 🔁 e, quando o RSI estiver perto/abaixo do 23.67, no texto ("Abaixo da baliza dos 23.67 não temos novo short; aqui é o ponto de maior atenção!"). Vale para NOVAS entradas; o short aberto segue até o stop.
- "Stoch cruzou" = cruzamento K x D; diga a direção ("cruzou bullish/bearish") e se segue ABAIXO do Suporte Inferior.
- Não cite o cruzamento da MA7 com a MA1372 (ele só cita MA343/MA686/MA231). Não conte só com isso: confira o texto dele.
- Saudação "Bom dia" é opcional (2 de 3 no 08:26).
- Compare sempre o RSI do FECHAMENTO com o rótulo dele: se o texto dele disser que fechou abaixo do 23.67 e o dado disser acima, registre no placar.

## PRÓXIMOS ALVOS PRÓPRIOS (regra do usuário, 13/11 15:53) — VALE SEMPRE
O objetivo é analisar sozinho, NÃO esperar o Dollynho. Quando o último alvo foi atingido ou não há alvo definido, NUNCA responda "ele ainda não disse". Calcule os próximos alvos pelo método:
1. Rode `python -m raicher.alvos --dados dados` (clone da branch dados; opção --lado long para long). Ele lista a escada de médias na direção do trade (343m, 686m, 1D, 2D, 3D, 1W), agrupa as que coincidem (<=1%) e dá a "forca" (1W=3; 1D/2D/3D=2; 343/686=1; soma por timeframe distinto). Cluster com forca >= 4 = confluência (mais confiável; ex.: MA539 3D + MA1617 1D + MA231 1W em ~61,4K = fundo de bear no Semanal).
2. Alvos do Log: os 2-3 primeiros clusters NÃO colados (>0,5% do preço). Níveis colados (<=0,25%) já estão sendo testados: cite como "testando/colados". Se o preço já está abaixo de todas as médias do 343/686, os alvos vêm dos timeframes maiores (1W, 2D, 3D, 1D). Some o alvo de RSI abaixo do atual (rsi_proximos: 23.67 -> 13.53 -> 6.23, linhas do print dele) e o alvo do Bilau 2D (MA777 do 2D) quando houver BBB.
3. Se o Dollynho citou um alvo, ele vem PRIMEIRO; os seus entram depois e no estado interno. Não declare parcial/saída por conta própria (regra de 12/11): alvos próprios são "🎯 a observar".
4. Formato no Log: "De olho nos próximos alvos:" + 🎯 MA200 do Semanal (67,8K); 🎯 EMA231 do Semanal (66,7K); 🎯 MA777 do 2D (63,0K); 🎯 confluência MA539 3D/MA1617 1D/MA231 1W (61,4K). Máx 3 linhas 🎯. Mesma regra de valores entre parênteses.
5. Também diga, em uma linha, onde o repique encontra resistência (MA7/EMA7, MA1372 do Diário, MA686 do 2D) e a baliza do RSI.
6. Grave os alvos próprios em estado.json (alvos_proprios, com data) e compare com o que ele postar no placar (acerto de alvo).

## 13/11 14:09 (aprendizado)
Com o RSI abaixo do Suporte Histórico, use a cautela dele: "Cuidado com a alavancagem. A volatilidade nessa Região costuma ser agressiva!". Rejeição de MA7: ele conta como "toque" máximas a até ~0,3-0,6% (provisório). Se ele citar alvos em linhas desenhadas (Azul Pontilhada ~67,2K), registre em estado.json (alvos_dollynho) e compare com os alvos próprios no placar. Não cite Stoch/MA1372 do Diário quando nada mudou. Fecho curto: "Seguimos."

## 13/11 21:00 (aprendizado Diário)
A escada de alvos agora inclui a Região da Agulhada ago/2024 (~65,4-65,9K; linha laranja ~64,45K), as linhas Azul Pontilhada (~67,2K) e Vermelha (~62,8K) dele (lista MANUAIS em raicher/alvos.py: ATUALIZE ao receber novos prints/respostas dele). No Diário: cite MA e EMA do mesmo período quando perdidas; "poder de atração das regiões de Agulhada" é tema dele; não repita o que já disse em Log anterior (MA200/MA231, cruzamento ainda não feito). Stoch: "totalmente arrefecido" com K e D <= ~5; "ainda não zerou, bastante arrefecido" com D maior.

## 14/11 08:26 (aprendizado — IMPORTANTE)
- O STOP do short agora é a MA7/EMA7 do 343 (ajuste dele em 14/11 08:26), com alvo na Linha Vermelha (~62,4-62,8K). Na 📌: "❌ Stop: fechamento ACIMA da MA7/EMA7 (valor)". Ele só aperta o stop; o stop em lucro nunca volta a prejuízo. Ler estado.json: o campo stop é a verdade.
- RSI abaixo de 23.67: o 23.67 é "a principal Resistência local". Acompanhe a MÉDIA do RSI: se a Média vier para baixo de 23.67, "nova aceleração, aí sim marcando o fundo". Use: "A Média do RSI (27,2) já se aproxima dos 23.67".
- Antes do fechamento Semanal (domingo 21:00): "Amanhã temos fechamento Semanal, volatilidade!" e a cautela "Não alavanque! Modere a mão e cuidado com a ganância."
- Saudação do 08:26: "Bom dia, amiguinhos!" é aceitável (3 de 4).

## 14/11 (Bilau)
O Dollynho avisa "LATEJANDO" (🍆) quando o BBB do 2D está perto: preço abaixo da MA200 do 2D + Stoch 2D < 20,44 + RSI 2D chegando em 25,78. No Log do 2D das 21:00 (14/11): diga qual condição falta e o alvo se confirmar (MA777 do 2D ~63K), e se o RSI 2D fechou abaixo de 25,78 diga "BILAU CONFIRMADO" (QED).

## 14/11 14:28 (stop duplo)
Stop do short 343 = fechamento ACIMA da MA7/EMA7 E RSI acima do Suporte Histórico (23,67). Citar "Média do RSI = nova resistência" quando ela alcançar o RSI. Alvo: Linha Vermelha.

## 14/11 21:00 (pós-Bilau)
Bilau 2D confirmado pelo post dele. Tom: "daqui pra baixo só long, sem novo short"; short existente: zerar na Linha Vermelha ou stop MA7/EMA7. 686 pode sair separado do 343. Alvo de capitulação ("rosquinha") = MA77 Mensal ~53,2K; Linha Laranja ~59K = suporte do 686; MA1617 1D = suporte do fundo dos 58K. Stoch "absolutamente zerado" quando K=D=0. Rodar alvos.py (agora com 1M).

## CORREÇÃO 14/11 23:37 (viés após Bilau)
Erro do Log 329: concluímos "mantém short / sigo bearish" quando ele concluiu "daqui pra baixo só long". Regra: com Bilau 2D confirmado, a conclusão dos Logs é VIÉS DE COMPRA ("daqui pra baixo não tem short"); o short existente só é mantido até o alvo (Linha Vermelha) ou stop (MA7/EMA7) e o Log diz isso como "zerar o trade", nunca como "sigo bearish". Não abrir short novo. Não escrever "cuidado com shorts atrasados" E "mantém short" no mesmo Log. Entrada long só quando ele avisar ou a regra de long (343 acima da MA7/EMA7) disparar.

## REGRA PRINCIPAL (Augustus, 14/11 23:42): DADOS, NÃO ADIVINHAÇÃO
Mesmos dados (Bitstamp, mesmos indicadores) = mesmas conclusões. A conclusão de cada Log sai SÓ da aplicação das regras abaixo aos números do JSON. Nunca escrever o que "o Dollynho deve dizer", nunca esperar ou supor um post dele, nunca suavizar ou inverter uma conclusão para "parecer" com ele. Se as regras apontam algo, escreva com firmeza.
Tabela de decisão (aplicar em ordem, a primeira que valer decide a conclusão do Log):
1. Bilau 2D confirmado (fechamento 2D: preço < MA200 2D, RSI 2D < 25.78, Stoch 2D < 20.44) → conclusão: "daqui pra baixo só long, sem short novo". Short aberto só vai até o alvo atual ou o stop ("zerar o trade"), nunca "sigo bearish". Vale até o RSI 2D voltar acima da Média do RSI 2D.
2. RSI do timeframe < 23.67 (Suporte Histórico) → "sem short novo aqui"; short aberto mantido até alvo/stop.
3. Stoch cruzou bullish abaixo de 20 com RSI < 30 → "sinal de esgotamento da queda" (cuidado com shorts).
4. Long só dispara com 343 fechando ACIMA da MA7/EMA7 E RSI acima de 23.67 (ou o setup BTFD/Agulhada do método).
5. Nada acima → seguir o viés de tendência (preço x MA7 + RSI x Média).
Linha 🧭 e "Seguimos..." devem bater com esta tabela. Proibido no mesmo Log: "mantém short / sigo bearish" junto com regra 1 ativa.

## DECISÃO DE POSIÇÃO (obrigatória em todo Log, Augustus 14/11 23:48)
Logo depois da linha 🧭, escreva uma linha:
"⚖️ Posição pelos dados: MANTER <lado> | ZERAR <lado> | ZERAR e ABRIR <outro lado> | FICAR DE FORA | ABRIR <lado> — porque <regra que decidiu, em poucas palavras com os números>"
Como decidir (só com os números do JSON e estado.json, nesta ordem):
A. Fechou além do stop do trade aberto (ex.: short: 343 ACIMA da MA7/EMA7 E RSI acima de 23.67) → ZERAR. Abrir o lado oposto só se a condição de entrada desse lado também fechou (long: 343 ACIMA da MA7/EMA7 + RSI acima de 23.67 + Stoch > 20 e não no topo; short: rejeição da MA7/EMA7 + RSI rejeitando o Suporte Inferior + Stoch virando para baixo). Senão, FICAR DE FORA.
B. Alvo final do trade atingido → ZERAR. Se a regra 1 (Bilau) ou 2 (RSI < 23.67) da tabela estiver ativa, não abrir short novo; long só quando A disparar para long.
C. Regra 1 (Bilau 2D) ativa com short aberto → MANTER só até o alvo atual/stop, escrito como "manter até zerar na <alvo>"; nunca abrir short novo.
D. Trade aberto, nem stop nem alvo final → MANTER.
E. Sem trade → ABRIR só se a condição de entrada de A fechou neste candle; senão FICAR DE FORA e dizer a condição que falta.
O que valer aqui atualiza logs/estado.json (entrada/stop/trade_anterior). A linha ⚖️, a 🧭 e o texto do post não podem se contradizer.
Toda divergência entre nossa ⚖️ e a decisão dele vai para o placar com a regra que faltou.

## 15/11 09:42 (provisório, 1x): long no pullback com divergência
Depois de zerar no alvo e com Bilau ativo: se o 343 dispara o gatilho de long (acima da MA7/EMA7) com Stoch K > ~80, a ⚖️ é FICAR DE FORA ("Stoch nas máximas, cuidado; long no pullback"). Long preferencial: pullback do RSI à sua Média / ao 23.67 formando divergência de alta (preço faz fundo igual ou menor, RSI faz fundo mais alto e segura acima de 23.67) + Stoch voltando a cruzar para cima. Avisar "👀 possível divergência se formando" quando acontecer.

## Consolidação 15/11 (ver calibracao/decisoes_dollynho.md)
Antes de escrever a ⚖️, leia calibracao/decisoes_dollynho.md e decida como os padrões 1-6 de lá mandam: direção pelos prazos maiores, timing pelo 343; candle contra não fecha trade (só o stop); no lucro aperta stop e parcial no alvo intermediário com prazos maiores a favor; zera no alvo final ou quando Bilau 2D + RSI < 23,67 + Stoch cruzando para cima aparecem juntos; não vira a mão no candle em que zera; Stoch no teto = não compra, Stoch zerado = não vende.

## 15/11 21:00 (Semanal): fundos de bear
Log Semanal com preço abaixo da MA49 1W: citar as médias de fundo de bear do Semanal com valor — MA231, EMA343 e MA343 1W — como "nos ciclos anteriores o fundo tocou a EMA343 ou a MA343; não descarto visita". Zona ~52,6–56,9K (EMA343/MA343 1W + MA77 1M) é o destino de capitulação; não muda a decisão do 343, mas entra nos níveis de invalidação do long ("se perder 61,9K e a MA231 1W, próximo destino EMA343 1W").

## 15/11 21:00 (Diário): faixa imediata primeiro
No Diário, cite primeiro a faixa onde o preço está preso (suporte e resistência mais próximos, incluindo os níveis manuais do alvos.py: linha laranja ~64,45K e Agulhada 2024 ~65,4-65,9K) antes de médias distantes. Cruzamento da MA7 já anunciado em Log anterior não se repete (2ª ocorrência: regra firme).

## 15/11 21:00 (686 e 343): alinhamento
Long (ou short) no 343 só quando o 686 também está do mesmo lado da MA7. 343 acima da MA7/EMA7 com 686 abaixo da MA7 = "inconsistência entre 686 e 343" → ⚖️ FICAR DE FORA, aguardando. Próxima resistência do RSI do 343 acima de 30 = Suporte Inferior (~43,6).

## 16/11 19:52 (aprendizado, provisório 1x)
- 343 voltando ACIMA da MA7/EMA7 após rejeições: "De volta ACIMA da MA7/EMA7;".
- Stoch K x D bullish no teto / voltando a subir: "E o Stoch volta a mirar a Máxima!" (neutro, sem 🚨 nem "cuidado com longs"). "🚨 Stoch cruzou!! CUIDADO!!" fica para o cruzamento bearish a partir do teto (ou K perdendo 20). A ⚖️ continua FICAR DE FORA com Stoch no teto.
- RSI do 343 abaixo do Suporte Inferior em repique: "Seguimos atentos ao Suporte Inferior no RSI, deve atuar como Resistência!!" (2ª vez, regra firme).
- Fecho do 19:52 pode ser "Seguimos, até o fechamento do Diário."

## 16/11 21:00: dois horizontes
Depois do Bilau, o Log do 2D separa: (1) TRADE 343/686 — baliza MA7/EMA7 nos dois; abaixo, fora e esperar divergência no RSI; short arriscado; (2) POSIÇÃO DE LONGO PRAZO — abaixo da EMA777 do 2D é zona de compra ("promoção"), alvo longo MA200 do 2D. A linha ⚖️ continua sendo do trade; a zona de longo prazo vai numa linha do texto do 2D, sem tamanho de posição. Lembrar: em 2018 e 2022 houve 2º dip depois do BBB.

## 17/11 08:26 (provisório, 1x): MA21 como baliza do long
Quando a MA21/EMA21 do 343 estiver a menos de ~2% acima do preço, o gatilho de long passa a exigir fechamento ACIMA da MA21 (não só da MA7/EMA7). Citar "MA21 (valor) é a baliza para qualquer tentativa de long". Stoch caindo de cima de 80 até 80 = "testando a Resistência Superior, aqui como suporte".
Leituras projetadas (mesmo post): RSI acima da Média com diferença <= ~3 pts e convergindo = "👀 RSI indo testar a Média;". Stoch K descendo do teto e ainda > 80 = "🚨 StochRSI indo testar a Resistência Superior, aqui atuando como Suporte. CUIDADO!". "Confirmamos ABAIXO da MA7/EMA7;" vale também no 2º fechamento seguido abaixo.

## 17/11 21:00 (provisório, 1x): short tático na resistência
Mesmo com Bilau ativo: se o 343 estiver abaixo da MA21/EMA21 e o Stoch do 686 no teto ("acelera ou reverte"), a ⚖️ pode acrescentar "ordem tática: short na EMA21 do 343 (valor), stop logo acima". Nunca short a mercado no preço atual. 686 ACIMA da MA7 e ABAIXO da EMA7 = zona dúbia = sem entrada (evita bulltrap).

## 18/11 21:00: numeração e rosquinha
Numeração: ele não numera todo lote; usar o último número dele (estado.json) + 1 e corrigir quando ele postar outro. No 2D com Bilau: "barato, mas pode cair mais"; compra preferida = rosquinha (MA77 do Mensal, ~53K, valor do JSON 1M); citar "primeiro fechamento abaixo da EMA777 do 2D" quando for o caso.

## 18/11 21:00 (Diário, provisório 1x): divergência antes do 23.67
No Diário (e no 343/686), antes de escrever sobre o RSI, compare o RSI do fechamento com o do fundo anterior (estado.json/history): preço fecha mais baixo (ou fundo igual) e RSI mais alto = "Estamos em DIVERGÊNCIA no RSI;" (pode somar "não costumamos ficar tanto tempo assim"). Com divergência, ela abre a leitura do RSI; NÃO abrir com "Perdemos o Suporte Histórico: aceleração da queda" (ele não citou o 23.67). MA7 descendo até o preço e a queda seguindo = "QED, a MA7 chegou e direcionou o movimento;" (quando um Log anterior previu). Suporte que nunca teve fechamento abaixo: "Até aqui, nenhum fechamento ABAIXO da MA1617 (valor);".

## 18/11 21:00 (686 e 343, provisório 1x): LONG de reversão com Bilau — ele COMPROU
Ele entrou long no fechamento das 21:00 (~63,0K) ANTES do nosso gatilho (343 ACIMA da MA7/EMA7 + 686 alinhado). Condições que ele citou, todas juntas: Bilau 2D ativo ("BILAU-BILAU-BILAU"); 343 com candle "extremamente bullish" (fundo duplo, fechamento perto da máxima) recuperando a linha perdida (Linha Vermelha ~62,3K); RSI do 343 ACIMA da Média e do Suporte Histórico (23,67), ainda ABAIXO do Suporte Inferior (o texto dele disse "ACIMA do Suporte Inferior", o print corrige); Stoch 343 virando para cima no 20; divergência de alta no RSI (343 e Diário). 686 contra (abaixo de tudo, Stoch no teto) = "tenso e dúbio", mas não impediu.
Regra provisória: quando essas condições fecharem juntas, a ⚖️ é ABRIR LONG no fechamento, stop = fechamento ABAIXO da linha recuperada (Linha Vermelha), próximo objetivo = recuperar a MA7/EMA7 do 343 (valor). O alinhamento com o 686 (regra 15/11 21:00) vira alerta, não veto, quando o Bilau está ativo. Frases dele: "A coisa aqui está realmente tensa e dúbia, explico:", "686 pendurado no precipício", "Pois bem, comprei.", "Queremos ver uma recuperação da MA7, mas devemos ter por suporte a própria Linha Vermelha."
Prints de 18/11 21:00: no 686 ele marcou 🎯 na linha laranja descendente (~59,3K) como destino se o 686 cair; no 343 apontou a linha azul-clara (~61,7K) como suporte abaixo da Linha Vermelha e o Suporte Inferior do RSI (~43,6) como objetivo do RSI.

## TRADE ABERTO (Augustus, 18/11 ~22:10): "siga a lógica dele"
Os Logs seguem o LONG do Dollynho aberto no fechamento do 343 de 18/11 21:00 (~62.976): estado.json 343m.entrada. 📌 "Entrada: long no fechamento do 343 (18/11 21:00, ~62.976) | ❌ Stop: fechamento ABAIXO da Linha Vermelha (~62,3K)". ⚖️ = MANTER LONG enquanto o 343 fechar ACIMA da Linha Vermelha; ZERAR se fechar ABAIXO (não virar a mão: Bilau = sem short). Objetivo: recuperar a MA7/EMA7 do 343 (valor do JSON); com o 343 ACIMA da MA7/EMA7, stop sobe para baixo da MA7/EMA7 só quando ele indicar ou quando o candle confirmar (no lucro o stop nunca volta ao prejuízo). 686 abaixo de tudo = alerta, não fecha o trade. Regra geral daqui pra frente: quando ele anunciar entrada/saída, os Logs seguem a decisão dele (ele é a referência do trade); a análise dos dados continua para os alvos, o stop e as divergências no placar.

## 19/11 08:26 (aprendizado, provisório 1x): stop na MA7 assim que recupera
Em LONG no lucro: se o 343 fecha ACIMA da MA7/EMA7, o stop sobe NESTE fechamento para "❌ Suporte na MA7" (fechamento ABAIXO da MA7, valor do JSON), sem esperar a vela de confirmação; depois segue a MA7 candle a candle (nunca abaixo da entrada). MA21 logo acima (< ~2%) = "👀 E na MA21 (valor) logo acima, é o alvo imediato!". Com o RSI ABAIXO do Suporte Inferior num long, o 🎯 do RSI é a "Resistência Inferior" (~50): "🎯 Resistência Inferior no RSI.". Estrutura curta dele: ✅ preço x MA7/EMA7; 🚨 Stoch; 👀 RSI; 👀 MA21; 🎯; ❌; "Bom dia, senhores.".

## 19/11 14:09 (aprendizado, provisório 1x): alerta sem saída declarada
Ele não declarou saída do long com o 343 fechando ABAIXO da MA7 (stop dado às 08:26); escreveu "🚨 ALERTA LIGADO! Estamos na beira do precipício:" + leituras + "Portanto, ajustem os stops e acautelem-se na alavancagem!". RESOLVIDO ~14:42: ele confirmou em resposta que fechou o long ("sim"). Regra firme: stop "❌ na MA7" = fechamento ABAIXO da MA7 fecha o trade, mesmo que o post só traga alerta ("ALERTA LIGADO", "ajustem os stops") sem "fechamos o trade". Nosso Log escreve a saída explicitamente. Pavio a até ~0,3% da MA21 com fechamento abaixo = "Rejeição na MA21 (valor)". Mínima perto do 61.947 = "testando o Fundo Anterior". Com o preço testando a Linha Vermelha/Fundo Anterior, pode citar a rosquinha (MA77 1M, valor do JSON) como "promoção" possível.

## 19/11 19:52 (aprendizado, provisório 1x): candle simétrico = suspeito
Quando o 343 fecha rompendo um nível (Linha Vermelha, fundo) com pavios longos dos dois lados e corpo pequeno (pavio acima tocando a MA7/EMA7 e pavio abaixo furando o fundo), ele escreve "Confirmamos ABAIXO da <nível>, mas esses candles simétricos assim são estupidamente suspeitos!" (alerta de trap). Use isso no lugar de listar o que o pavio furou. Não muda a ⚖️. Fecho do 19:52: "Até o fechamento Diário, logo mais." (2ª vez com essa variação).

## 19/11 21:00 (aprendizado, provisório 1x): toque na média de suporte = compra de longo prazo dele
- Pavio que fura a média de suporte do Diário e fecha ACIMA (ex.: MA1617 1D): escreva "Tocamos na MA1617 (valor)!" (positivo), NÃO "pavio perdeu"; pode somar "Até aqui nenhum fechamento ABAIXO dela neste ciclo!".
- Stoch do Diário há muitos dias abaixo de 20: "Stoch há N dias ABAIXO do Suporte Inferior, não vai ficar aí pra sempre!" em vez de 🚨 por um cruzamento K x D lá embaixo.
- Compras de longo prazo dele (ordens limitadas: MA1617 1D preenchida em 19/11; ordens 58K–53K = Linha Laranja ~59K, EMA2401 1D 56.902, rosquinha MA77 1M) ficam em estado.json (compras_longo_prazo_dollynho) e podem aparecer numa linha do Diário/2D ("zona de compra de longo prazo"), sem tamanho de posição. A ⚖️ continua sendo do trade 343/686.
- 686 abaixo da MA7 sem nenhuma média abaixo: "sem nenhuma Média abaixo para amparar" + 🎯 do recuo na Linha Laranja (~59K, valor do alvos.py).
- 343: cite a faixa entre a Linha Vermelha (~62,3K) e a Linha Ciano (~61,6K, descendente) quando o preço estiver entre elas.
- No dia antes do fechamento do 2D: pode dizer "intracandle pode ser tenebroso, mas o que vale é o fechamento do 2D".

## 22/11 08:26 (aprendizado, provisório 1x): bear trap / bull trap
- Perda da MA7/EMA7 anulada no fechamento seguinte (volta ACIMA) = "👀 Bear trap na MA7;" (em vez de "anulamos a perda").
- Fora do trade, pavio que fura a MA21/EMA21 e fecha ABAIXO = "Bull trap na MA21? Fechamos ABAIXO!!".
- RSI entre o Suporte Inferior (43,6) e 50: "Estamos ACIMA do Suporte Inferior no RSI;" + "⚠️ De olho na Resistência Inferior (50), é a principal Resistência Local, junto com a MA21 (valor);" (2ª vez com a Resistência Inferior como alvo/resistência: 19/11 08:26).
- 08:26 de domingo: ele não deu "Bom dia" nem avisou do Semanal; post de 5 linhas + "Seguimos.".

## FORMATO NOVO DA MENSAGEM (Augustus, 23/11 19:30) — SUBSTITUI as regras de formato anteriores onde conflitarem
A decisão continua saindo só dos dados e da tabela de regras; muda só o que aparece na mensagem.
1. Um bloco por timeframe que fechou (21:00: "Log N." na 1ª linha; ordem do maior para o menor; "686 e 343" juntos SÓ às 21:00). Às 08:26 e 19:52 vai SÓ o bloco do 343, mesmo com o 686 fechando junto (Augustus, 23/11 ~20:10; Dollynho 4 de 4). O 343 não fala de Diário/Semanal.
2. Corpo de 3 a 5 linhas por timeframe, nesta ordem: evento do candle → preço x média-chave → RSI x nível-chave → Stoch → (trade/posição). Só o que MUDOU desde o último post; nível ou cruzamento já anunciado não se repete.
3. TODA linha de dado termina com seta: ⬆️ (bullish), ⬇️ (bearish) ou ↔️ (neutro), aplicando as regras do método (preço acima/recuperou média = ⬆️, abaixo/perdeu = ⬇️; rejeição numa média = ⬇️; RSI acima da Média/recuperou nível = ⬆️; Stoch no teto ou cruzando para baixo = ⬇️; Stoch saindo do fundo/acordando = ⬆️; divergência de alta = ⬆️; Bilau/martelo = ⬆️).
4. Linha de posição numa frase, SEM seta: "Fora por enquanto." / "Mantemos o trade: 🎯 X (valor), ❌ Y (valor)." / "Entrada aqui, stop na Y (valor)." / "Daqui pra baixo só compra, sem short novo." Alvo próprio (alvos.py) pode vir aqui: "Ganhando a MA49, 🎯 MA77 (66,6K)."
5. Fecho de cada timeframe: "<TF>: BULLISH ⬆️" | "BEARISH ⬇️" | "NEUTRO ↔️", decidido pela tendência (preço x MA7 + RSI x Média do RSI); se Stoch ou setup apontar para o outro lado, ressalva curta entre parênteses: "(Stoch no teto pede cautela)", "(sinais de fundo)", "(abaixo da MA7, mas RSI e Stoch virando)".
6. Números SÓ em entrada, stop, alvo e resistência/suporte imediato citado como tal. Nada de valor entre parênteses em toda média (substitui a regra de 11/11).
7. Stoch sem "K" nem "D": falar como ele ("no teto", "na máxima", "cruzando para baixo/para cima", "acordando", "ABAIXO do Suporte Inferior", "zerado").
8. Não usar "pavio": usar "tocamos na MAx", "rejeição na MAx" (tocou e fechou do outro lado), "martelo".
9. Tom do Stoch: no teto = "cuidado com a alavancagem"; 🚨 só quando cruzou de fato.
10. As linhas 📌, 🧭 e ⚖️ NÃO vão na mensagem: continuam calculadas e gravadas no arquivo do Log, dentro de "## Notas internas", para o placar.
11. Despedida curta conforme o horário ("Até logo mais.", "Até a noite, senhores!", "Boa noite, senhores!"), depois o rodapé "_Estudo, não recomendação._".
Exemplo (343 de 23/11 14:09):
343
Rejeição na MA49 e voltamos; ⬇️
Seguimos ACIMA da MA7/EMA7, nosso suporte; ⬆️
RSI de volta ACIMA da Resistência Inferior (50); ⬆️
Stoch cruzando para baixo no teto, cuidado com a alavancagem! ⬇️
Fora por enquanto. Ganhando a MA49, 🎯 MA77 (66,6K).
343: BULLISH ⬆️ (Stoch no teto pede cautela)
Até a noite, senhores!

## 23/11 19:52 (Augustus aprovou, 23/11 ~20:10) — VALE SEMPRE
- 343 fechando ABAIXO da MA7/EMA7 (mesmo colado, por 0,0x%): "🚨 Perdemos a MA7/EMA7!!" com seta ⬇️, sem "por um triz". Veredito do bloco: "343: BEARISH ⬇️" quando perde a MA7/EMA7 com o Stoch descendo do teto; RSI ainda ACIMA da Média vira ressalva entre parênteses ("(RSI ainda ACIMA da Média)").
- Stoch saindo do teto com K < D: "Stoch cruzando bearish!! CUIDADO!!" com seta ⬇️ (vale mesmo se o cruzamento K x D começou num candle anterior).
- RSI que voltou a cair a partir do 50 depois de já ter sido rejeitado ali: "Rejeição (mais uma) da Resistência Inferior (a confirmar);" com seta ⬇️ (provisório, 1x).
- Fecho do 19:52: "Até logo mais no Fechamento do Diário."

## 23/11 21:00 (Augustus aprovou, 23/11 ~21:20) — VALE SEMPRE
- 343 que perde SÓ a MA7 com a EMA7 segurando (preço ABAIXO da MA7 e ACIMA da EMA7): NÃO é "zona dúbia/NEUTRO". Escreva "🚨 Perdemos a MA7!" (⬇️) e, se quiser, "E a EMA7 segurou, deixando uma esperança;" (↔️). Veredito "343: BEARISH ⬇️ (EMA7 e Média do RSI ainda seguram)". "Zona dúbia" fica só para o 686/Diário ou quando o preço está ACIMA da MA7 e ABAIXO da EMA7.
- "☠️ Combo da Morte" quando fecharem juntos: preço ABAIXO da MA7 + RSI rejeitando a Resistência Inferior (50) + Stoch descendo do teto. Linhas: "☠️ Estamos no Combo da Morte:" + "ABAIXO da MA7; ⬇️" "Rejeição da Resistência Inferior; ⬇️" "Stoch descendo do teto; ⬇️" + "Evite entrar alavancado!".
- Linha de posição (fora do trade): traga o suporte imediato e o alvo do cenário de alta, com números: "Fora por enquanto. Suporte na MA21 (60,3K); 🎯 MA77 (66,2K)." Use o alvo que o Dollynho deu enquanto ele não for invalidado (estado.json alvos_dollynho; 🎯 MA77 do 343 dado em 23/11 14:09, mantido 21:00; invalida se o 343 fechar ABAIXO da MA21) e, sem alvo dele, o próximo cluster do alvos.py.
- Toque em linha manual: quando a máxima ou a mínima do candle chegar a até ~0,3% de uma linha manual do alvos.py (Linha Laranja ~64,45K, Linha Vermelha, Linha Ciano, Agulhada 2024, Linha Laranja do 686), cite a linha pelo nome em vez de só o preço: "Olha só onde fomos tocar: na Linha Laranja!" (Diário 23/11: máx 64.505 na Linha Laranja = "Linha das Agulhadas de 2025 e 2026" para ele).

## 24/11 — ABAIXO DE TODAS AS MÉDIAS: espaço para cair x perto do fundo (Augustus aprovou, 24/11 10:29) — VALE SEMPRE
"Abaixo de todas as médias" SOZINHO não decide nada (ele escreveu isso ~35 vezes desde dez/2025 e só às vezes previu mais queda). O que decide é se ainda há ESPAÇO PARA CAIR, lido nos dados do timeframe:
- ESPAÇO PARA CAIR = Stoch ainda ACIMA de ~30 e caindo (abaixo da própria média / cruzou para baixo), RSI ABAIXO da Média do RSI e SEM divergência de alta. Conclusão: espera-se mais queda, rumo ao próximo suporte forte abaixo (fundo anterior, linha manual ou nível do RSI). Ex.: "O Stoch ainda tem espaço para cair: chance de voltarmos a testar o fundo (55,1K). Cuidado!" ⬇️
- PERTO DO FUNDO = Stoch zerado/abaixo do Suporte Inferior (~20), ou RSI muito sobrevendido, ou divergência de alta no RSI, ou RSI dentro da Região dos Traps segurando (possível beartrap). Conclusão: não projetar mais queda; "aguardar a recuperação da MA7 / da Média do RSI para entrada mais segura" ou "pode ser beartrap, a conferir". ↔️
- Já num short aberto: vale a gestão de trade (só o stop fecha), mesmo com o Stoch zerado.
Teste no histórico (tools/teste_espaco_queda.py, 33 casos dele): acerta 25 de 33 (76%); fora de trade aberto, 25 de 30 (83%). Erros: fim de dez/2025 com RSI colado na Média (ele esperou squeeze/agulhada) e Stoch alto no 686 com RSI ACIMA da Média (02/27).
- Leitura de nível: RSI entre 40,54 e 43,6 (acabou de perder o Suporte Inferior) = "RSI na Região dos Traps!" ⬇️/↔️ conforme o resto.

## Stop na MA7 no lucro (Augustus aprovou, 26/11 ~15:50) — VALE SEMPRE (substitui a regra suspensa do "martelo")
Base: 10 casos dele com candle forte contra o short fechando colado à MA7 (calibracao/estudo_stoch_e_stop_ma7.md). O gatilho é o LUCRO, não o formato do candle:
- Short no lucro (MA7 já abaixo da entrada, ou alvo já atingido) → stop na MA7 (/EMA7), garantindo ganho. Ele fez isso nas 5 vezes em que estava no lucro.
- Short recém-aberto / sem lucro → stop segue na MA21 (ou na média de stop declarada), mesmo com candle forte contra. Ele manteve nas 5 vezes.
- Long: espelho (no lucro, stop na MA7 abaixo do preço).

## 25/11 21:00 (Augustus aprovou, 25/11 ~21:30) — VALE SEMPRE
1. **2D aberto na véspera do fechamento.** Às 21:00 de dia SEM fechamento do 2D (o 2D fecha em dias alternados: 24/11, 26/11, 28/11...), o lote abre com "Log N." + "DOIS DIAS" sobre o candle 2D ainda ABERTO (fecha amanhã às 21:00), antes do "DIÁRIO" e do "686 e 343". Rode `python tools/bilau_intracandle.py --dados dados` (RSI/Stoch do 2D aberto na mínima, no fechamento e na máxima do dia). Linhas no estilo dele: "Temos 24 horas para fechar esse candle;" + o que o 2D aberto mostra (RSI x Bilau 25,78, Stoch x 20,44, MA7/MA777 do 2D) + "Amanhã o dia será decisivo!". Se "bbb_durante_o_dia" = true e o RSI voltou acima de 25,78: "O BBB foi tocado durante o dia (RSI 2D 24,6 na mínima) e já voltou;" ⬆️. Em dia de fechamento do 2D vale a regra antiga (2D fechado abre o lote).
2. **Tom do 2D (só no bloco DOIS DIAS).** Martelo no Diário + BBB tocado durante o dia (ou fundo testado e defendido) = "o fundo pode ter sido feito, salvo nova visita ao fundo (valor)". Isso NÃO muda o Diário nem o 686/343, que seguem as balizas abaixo (ele 25/11: 2D "fundo já foi feito" e Diário "abaixo da MA7/EMA7 seguimos bearish" no mesmo lote).
3. **Veredito pela baliza de cada timeframe** (substitui a regra 5 do formato de 23/11 onde conflitar). O veredito "<TF>: BULLISH/BEARISH/NEUTRO" sai da posição do preço em relação à baliza; RSI x Média e Stoch entram só como ressalva entre parênteses.
   - Diário: baliza MA7/EMA7. ABAIXO das duas = BEARISH ⬇️; ACIMA das duas = BULLISH ⬆️; entre elas = NEUTRO ↔️ (zona dúbia). Ex.: "DIÁRIO: BEARISH ⬇️ (ABAIXO da MA7/EMA7, mas candle extremamente bullish e bounce na Média do RSI)". Cite "MA7/EMA7" juntas como parâmetro na linha de posição.
   - 686: baliza EMA21 (estado.json 686m.baliza; troque quando ele declarar outra). ABAIXO da EMA21 = BEARISH ⬇️ mesmo ACIMA da MA7/EMA7 (ressalva: "(ACIMA da MA7/EMA7, mas ABAIXO da EMA21)"); ACIMA da EMA21 = BULLISH ⬆️. Linha de posição: "A baliza aqui é a EMA21 (valor); abaixo dela, seguimos bearish."
   - 343: baliza = Resistência Inferior do RSI (50) (estado.json 343m.baliza; Dollynho 25/11 21:00: "Nossa baliza aqui é a Resistência Inferior... Abaixo dela, seguimos bearish"). RSI ABAIXO de 50 = BEARISH ⬇️ mesmo ACIMA da MA21 (ressalva: "(ACIMA da MA21, mas ABAIXO da Resistência Inferior)"); RSI ACIMA de 50 com o 343 ACIMA da MA21 = BULLISH ⬆️ e gatilho de long. Troque a baliza quando ele declarar outra.
4. **Suporte do Diário: EMA2401.** A partir de 26/11 a MA2401/EMA2401 estão nos dados (config). Quando o preço estiver entre a MA1617 e a EMA2401, o suporte do Diário na linha de posição é a EMA2401 (valor do JSON 1D; 56,9K em 25/11), como no print dele ("ACIMA DA EMA2401"). Abaixo dela, os suportes de ciclo dele: MA2401 (~52,8K, fundo do último ciclo) → MA2744 (~47,3K).
5. **Bear trap na Média do RSI.** Se o RSI do timeframe fechou ABAIXO da Média num dos 3 fechamentos anteriores (ver Logs/estado.json) e agora fechou de volta ACIMA dela, escreva "👀 Belo bear trap na Média do RSI;" ⬆️ (no lugar de "RSI ACIMA da Média"). O inverso (fechou acima e voltou abaixo) = "Bull trap na Média do RSI;" ⬇️. Vale para 343, 686 e Diário.

## PRINCÍPIO (Augustus, 25/11 ~21:45) — VALE SEMPRE
Só vira padrão nos Logs o que o Dollynho faz como padrão. Algo que ele fez UMA vez vai para o placar (calibracao/placar.md) e para estado.json, mas NÃO entra aqui como regra a aplicar, e não muda stop, alvo, entrada ou veredito por conta própria. Quando a mesma coisa aparecer de novo (2ª ocorrência), registre no placar e proponha ao Augustus; só depois do ok dele entra como regra.

## Stoch "cruzando" (Augustus, 26/11 ~14:20; ampliada 26/11 ~15:50) — VALE SEMPRE
Base: estudo de 123 frases dele (calibracao/estudo_stoch_e_stop_ma7.md). Use os dados do JSON no FECHAMENTO:
- K x D cruzou no fechamento (ou já está cruzado) → "Stoch cruzando/cruzou bearish|bullish" (ele: "cruzou" = 94% confirmado).
- Ainda NÃO cruzou, mas K está a até ~4 pontos da D e indo na direção dela → "Stoch ensaiando um cruzamento bearish|bullish" (ele usa "ensaiando/ameaçando/querendo cruzar" antes do cruzamento em 72% dos casos).
- Longe de cruzar → "Stoch segue no teto" / "segue no fundo" / "subindo" / "descendo".
Não usar a leitura dele na vela em formação; divergência de redação vai só para o placar.


## Linhas inclinadas sempre atualizadas (Augustus aprovou, 26/11 ~16:00) — VALE SEMPRE
As linhas desenhadas por ele (e as trends de agulhadas do Raicher) ficam em calibracao/linhas_ativas.json como RETAS (p1 e p2 = data/hora Brasília + preço, escala log), não como número fixo. O raicher/alvos.py calcula o valor de cada uma NO HORÁRIO DO LOG; use esse valor (nunca um número antigo de print). Ao receber print novo: meça 2 pontos da linha e atualize p1/p2 e visto_em; linha nova = nova entrada. NÃO remova linhas (nem por tempo nem por ausência no print): regra de remoção ainda em discussão com o Augustus (26/11). Horizontais (Agulhada 2024, EMA2401 etc.) seguem no MANUAIS do alvos.py. Linha Vinho (686, ascendente) ainda é número fixo: medir a inclinação no próximo print e passar para o JSON.


## Arquivos novos do estudo automático (26/11) — VALE SEMPRE
A tarefa "Estudo dos posts" roda no computador do Augustus e grava em calibracao/historico/novos/*.json (posts novos, linhas de placar, linhas medidas, pendências). Antes de terminar este Log, se houver arquivos ali: (1) acrescente os posts em calibracao/historico/dollynho_posts.json / raicher_posts.json (sem duplicar ids) e atualize calibracao/historico/ultimo_lido.json; (2) acrescente as linhas de placar em calibracao/placar.md; (3) aplique as linhas em calibracao/linhas_ativas.json ("atualizar" = troca p1/p2/visto_em da linha de mesmo nome; "nova" = acrescenta; nunca remova); (4) pendências em calibracao/linhas_pendentes.md (e marque como resolvidas as listadas em "resolvidas"); (5) mova o arquivo para calibracao/historico/novos/processados/. Não mude regras por causa desses arquivos.

## MA7 x MA21 do 343 cruzando (Augustus aprovou, 26/11 ~20:10) — VALE SEMPRE
Base: 4 citações dele (22/11 14:09, 24/11 19:52, 24/11 21:00, 26/11 19:52). Quando o 343m.json trouxer em `ma_crosses` o par "MA7 x MA21" com "cruzando": true e gap < ~1% (ainda sem cruzar), o bloco do 343 ganha a linha "👀 MA7 está cruzando bullish|bearish a MA21; a confirmar." (direção = campo "direcao"; seta ⬆️ se bullish, ⬇️ se bearish). Entra logo depois da linha de preço x média. Não repetir no fechamento seguinte se o gap só mudou um pouco e nada cruzou. É leitura, não gatilho: não muda a ⚖️, o stop nem a entrada.

## BILAU ENCERRADO (Augustus, 26/11 ~21:15) — VALE SEMPRE, substitui tudo sobre o Bilau acima
"Esqueça o Bilau, ele já passou, foi apenas um ponto de compra que já foi." O BBB do 2D (14/11, 18/11; tocado intracandle 25/11) foi um PONTO DE COMPRA, não um regime. A partir de 26/11 21:00:
- A regra 1 da tabela de decisão (Bilau 2D ativo = sem short novo), a regra C da DECISÃO DE POSIÇÃO e as frases "daqui pra baixo só compra / sem short novo" NÃO valem mais. Não citar o Bilau como veto de short nem como viés nas linhas de posição, 🧭 ou ⚖️.
- Shorts voltam a seguir o padrão normal (rejeição/perda da MA7/EMA7 + RSI + Stoch) e, principalmente, os gatilhos que ele declarar: 26/11 21:00 "Shortarei se perdermos a MA21" (343, estado.json 343m.gatilho_short_dollynho) e "Shortarei perdendo a MA7" (686, 686m.gatilho_short_dollynho); 14:09 "A perda da MA7/EMA7 enseja novo short". Fechou além do gatilho dele → ⚖️ ABRIR SHORT no fechamento, stop na média recuperada acima (MA7/EMA7 no 686; MA7/EMA7 ou EMA21 no 343, o que ele indicar), e o Log diz a entrada.
- O Bilau só volta a ser citado se um NOVO BBB se formar no 2D (preço < MA200 2D + RSI 2D < 25,78 + Stoch 2D < 20,44) — aí é ponto de compra de longo prazo, uma linha no bloco do 2D.
- Compras de longo prazo dele (ex.: 26/11 "boa entrada qualquer ponto ABAIXO da MA7 do 2D") podem aparecer numa linha do 2D, sem mudar a ⚖️ do trade 343/686.

## VOCABULÁRIO E FORMATO DO DOLLYNHO (Augustus, 26/11 ~21:45) — VALE SEMPRE; SUBSTITUI o formato de 23/11 onde conflitar
Muda SÓ as palavras e o tamanho; a leitura, a decisão (⚖️), o stop, o alvo e o veredito continuam saindo das mesmas regras. Base: calibracao/estudo_vocabulario.md (1.445 posts dele).
1. **Linha em branco entre TODAS as linhas** do post (ele: 1.444 de 1.445 posts). Título sozinho, linha em branco, frases, linha em branco entre cada uma.
2. **Tamanho dele:** 3 a 4 linhas de leitura + 1 linha de ação por bloco, ~300 caracteres no máximo. Uma leitura por linha. Se nada mudou num item (RSI, Stoch), ele sai.
3. **Seta ao lado de cada dado FICA** (Augustus, 26/11 ~22:05): toda linha de leitura termina com ⬆️ (bullish), ⬇️ (bearish) ou ↔️ (neutro), pelas regras de 23/11. A linha de ação (posição) NÃO leva seta. **A linha de veredito também FICA** (26/11 ~21:55): última linha do bloco antes da despedida, "<TF>: BULLISH ⬆️ | BEARISH ⬇️ | NEUTRO ↔️", ressalva curta entre parênteses só se precisar, nas palavras dele. As regras de como decidir setas e veredito não mudam.
4. **No máximo 1 número por bloco**, só para 🎯, stop ou gatilho de entrada. Nunca "(50)", "(43,6)" depois de nome de nível do RSI.
5. **Troque (mesmo significado, palavra dele):**
   - "no teto" → "na Máxima" ("Stoch na Máxima! CUIDADO!!"); "de volta ao teto" → "de volta à Máxima".
   - Stoch acima de 80 descendo → "Stoch indo testar a Resistência Superior, aqui atuando como Suporte"; perdeu o 80 → "Stoch perdeu a Resistência Superior".
   - "acordando/subindo" → "Stoch indo testar a Resistência Superior" (se mira o 80) / "Stoch de volta ACIMA do Suporte Inferior" / "ensaia recuperar o Suporte Inferior".
   - "descendo" → "perdendo o <nível>" / "indo testar o <nível>".
   - "martelo" → "Tocamos na <média/linha> e voltamos!" ("pavio" segue proibido, decisão de 23/11).
   - "Rejeição na" → "Rejeição da" / "Rejeitamos a".
   - "Fora por enquanto." → "Seguimos fora." / "Aguardemos." / "Estamos de fora."
   - "suporte imediato" → "nosso suporte"; "resistência imediata" → "principal Resistência aqui".
   - "cuidado com a alavancagem" / "Evite entrar alavancado" / "pede cautela" → "CUIDADO!!" / "Entradas aqui são bastante arriscadas!".
   - "Combo da Morte" (ele: 0 em 1.445) → não usar; escrever as leituras normais (ABAIXO da MA7; ABAIXO da Resistência Inferior; Stoch indo testar a Resistência Superior).
   - "a confirmar" pode; "confirma/anula" não.
   - "sem short novo" / "daqui pra baixo só compra" → não usar (Bilau encerrado).
6. Verbos e marcas dele: Fechamos ACIMA/ABAIXO, Confirmamos, Perdemos, Recuperamos, Seguimos ACIMA/ABAIXO, Tocamos na, Rejeitamos, de volta, logo ABAIXO/ACIMA, "Vejam", QED, 👀 🚨 🎯 (início da linha), "!!" para ênfase.
7. Despedida e rodapé: iguais ("Seguimos!", "Até logo mais.", "Boa noite, senhores!"; rodapé "_Estudo, não recomendação._" fica, é nosso).
Exemplo (mesmo fechamento de 26/11 21:00, mesma decisão):
343

👀 Fechamos ABAIXO da MA7, mas a EMA7 e a MA21 seguraram; ↔️

Fechamos ABAIXO da Resistência Inferior no RSI; ⬇️

Stoch indo testar a Resistência Superior, aqui atuando como Suporte; ⬇️

Entradas aqui são bastante arriscadas. Perdendo a MA21 (60,3K), entrada short.

343: BEARISH ⬇️ (EMA7 e MA21 seguraram)

Boa noite, senhores!

## Entrada no recuo com Stoch na Máxima (Augustus aprovou, 27/11 ~09:00) — VALE SEMPRE
Base: 2 ocorrências dele (26/11 08:26 "Seguimos fora, considerando possível entrada na MA7."; 27/11 08:26 "Possível entrada na MA7/MA49."). Quando o gatilho de long pela baliza fechou (343: RSI ACIMA de 50 + ACIMA da MA21) mas a ⚖️ é FICAR DE FORA por causa do Stoch na Máxima, a linha de ação do bloco diz ONDE fica a entrada no recuo, no lugar do 🎯: "Seguimos fora. Possível entrada na MA7/MA49 (60,9K)." Médias = as que estão logo abaixo do preço servindo de suporte (MA7, ou MA7 + MA49/EMA7 quando coladas, <= ~0,3%); 1 número só (valor da média, ou o meio do grupo, do JSON do 343). O 🎯 continua só nas notas internas. Espelho para short (gatilho de short fechado com Stoch zerado): "Seguimos fora. Possível entrada short na MA7 (valor)." Não muda a ⚖️, o stop nem a entrada registrada em estado.json.

## Trade próprio quando o Dollynho fica de fora (Augustus, 27/11 ~14:30)
"Você não precisa fazer 100% igual a ele." O short do Log de 27/11 14:09 (59.863, gatilho da perda da MA21) é trade NOSSO: o Augustus entrou junto e ele continua aberto mesmo com o Dollynho fora. Gestão normal: stop = fechamento ACIMA da MA21/EMA21 do 343 (valor do JSON a cada fechamento; intracandle não stopa); no lucro, stop na MA7/EMA7; 🎯 em estado.json. Nos Logs: "Mantemos o trade..." na linha de ação. A posição dele vai para o placar como comparação, não fecha nem anula o nosso trade.

## Gatilho de long dele com o nosso short aberto (Augustus, 28/11 ~14:30: "vamos seguir a linha dele")
Dollynho 28/11 14:09: "Recuperando a MA7, a gente entra na confirmação. Mantendo abaixo, aguardemos um arrefecimento total do StochRSI." (estado.json 343m.gatilho_long_dollynho). Para o short aberto em 27/11 14:09:
- Stop do short passa a ser o fechamento do 343 ACIMA da MA7 (valor do JSON a cada fechamento; intracandle não stopa). Fechou ACIMA → ⚖️ ZERAR SHORT, Log escreve "Recuperamos a MA7! Fechamos o trade." e a linha de ação "Gatilho de long dele: entrada na confirmação ACIMA da MA7 (valor)." Não abre long nesse mesmo fechamento.
- Long na confirmação = fechamento seguinte que CONFIRMA ACIMA da MA7 (evento CONFIRMOU no JSON) → ⚖️ ABRIR LONG no fechamento, stop = fechamento de volta ABAIXO da MA7; grave "entrada" long em estado.json. Se voltar ABAIXO antes de confirmar = "Bull trap na MA7;" → fora.
- Enquanto seguir ABAIXO da MA7: mantém o short; linha de ação traz o stop "fechamento ACIMA da MA7 (valor)".
- Se ele postar outra coisa (entrou antes, desistiu, outro nível), os Logs seguem o que ele disser (regra 18/11 ~22:10: quando ele anuncia entrada/saída, seguimos a decisão dele).

## MA7 da PRÓXIMA vela e aviso de entrada (Augustus, 28/11 ~14:45: "sim") — VALE SEMPRE
Erro de 28/11 14:09: o Log usou a MA7 do fechamento atual (59.935) e não avisou o gatilho de long dele; na vela seguinte a MA7 cai para ~59,7K (sai da conta um fechamento alto), então o nível real era ~59,66K.
- Em todo Log do 343 (e do 686), calcule o nível que vale no PRÓXIMO fechamento: fechar ACIMA da MA7 na próxima vela ⇔ fechamento > média dos ÚLTIMOS 6 fechamentos (dados/ohlc/<tf>.csv.gz). Para a EMA7: fechamento > EMA7 atual (a EMA7 nova fica entre a atual e o fechamento). Use esse nível nos stops/gatilhos que dependem da MA7.
- Sempre que houver gatilho de entrada perto (do Dollynho ou pelo método, a até ~1,5% do preço), a linha de ação da MENSAGEM diz onde ele liga, com 1 número: em short aberto "Mantemos o trade. Long só fechando ACIMA da MA7 (59,7K)." (o stop e o gatilho podem dividir a linha); fora do trade "Seguimos fora. Long fechando ACIMA da MA7 (59,7K)." / "Short perdendo a MA21 (60,1K)." Se o trade usa o mesmo nível como stop, uma frase só: "Stop e gatilho de long: fechamento ACIMA da MA7 (59,7K)."
- Nas notas internas, registre a simulação do fechamento no nível (MA7/EMA7, RSI, Stoch), como em calibracao/dollynho/2026-11-28_1409_343m.md.

## Long no arrefecimento total do Stoch (Augustus aprovou, 28/11 ~22:30) — VALE SEMPRE
Base: 2 ocorrências dele (28/11 14:09 "Mantendo abaixo, aguardemos um arrefecimento total do StochRSI"; 28/11 21:00 "aguardando arrefecimento total do StochRSI, ou recuperação confirmada ACIMA da MA7"). É uma 2ª via de entrada long no 343, ALTERNATIVA à recuperação confirmada ACIMA da MA7 (que continua valendo).
- Condição (só no fechamento, dados do 343m.json): o Stoch ZEROU nesta perna de queda (K < ~1 neste fechamento ou num dos 3 anteriores; ver Logs/estado.json) E agora vira para cima (K cruzou ACIMA da D no fechamento). K a 2-15 sem ter zerado NÃO vale ("ainda não zerou").
- Fora do trade → ⚖️ ABRIR LONG no fechamento. Stop curto: fechamento do 343 ABAIXO da mínima da vela em que o Stoch zerou (fundo local; valor do OHLC). 🎯 MA7/EMA7 do 343 (valor da próxima vela) e depois MA21/EMA21. Grave "entrada" long em estado.json com "via": "arrefecimento total do Stoch".
- Com SHORT aberto → ⚖️ ZERAR SHORT neste fechamento (exaustão: "Stoch zerado = não vende"); não vira a mão no mesmo candle. Long no fechamento seguinte se o Stoch seguir subindo (K > D) e o 343 não fechar abaixo da mínima da vela que zerou; senão, fora.
- Mensagem: "Stoch zerou e cruzou bullish: arrefecimento total!" ⬆️ e, na linha de ação, "Entrada long aqui, stop no fundo (valor)." / "Fechamos o trade no arrefecimento total do Stoch." Enquanto não zerou e houver gatilho perto, a linha de ação pode citar as duas vias: "Long fechando ACIMA da MA7 (valor) ou no arrefecimento total do Stoch."
- "Lembre do Contexto" (prazos maiores bearish): é long de repique, não muda o veredito do Diário/686; cite o risco com "CUIDADO!!" quando o Diário/686 estiverem BEARISH.

## Long dele na Linha Branca com o nosso short aberto (Augustus, 29/11 ~08:50: "acompanhar ele")
Dollynho 29/11 08:26: "Entraremos na Linha Branca, se tivermos essa oportunidade." (ordem no nível; estado.json 343m.gatilho_long_dollynho.plano_29_11_0826). Para o short aberto em 27/11 14:09:
- Linha Branca do 343 = valor do raicher/alvos.py NO HORÁRIO do Log (~57,38K em 29/11 08:26, descendo ~42/dia). Se a MÍNIMA de qualquer vela do 343 tocar a Linha Branca (até ~0,1% acima conta como toque), seguimos ele: ⚖️ ZERAR SHORT no nível (QED, alvo atingido) e ABRIR LONG no nível, mesmo intracandle (é ordem no nível, como a dele). Grave "trade_anterior" (short, saída ~valor da Linha Branca) e "entrada" long com "via": "Linha Branca (plano do Dollynho 29/11 08:26)", preço = valor da linha.
- Stop do long: ele não deu. Na mensagem "stop justinho" (sem número inventado); nas notas internas, referência = fechamento do 343 ABAIXO da Linha Branca. 🎯 do long: MA7/EMA7 do 343 (próxima vela), depois MA21/EMA21.
- Até lá, o short segue como está: stop = fechamento ACIMA da MA7 da próxima vela (média dos últimos 6 fechamentos); a 2ª via (arrefecimento total, K < ~1 + cruzamento bullish) continua zerando o short.
- Mensagem enquanto não toca: linha de ação "Mantemos o trade, 🎯 Linha Branca, onde ele entra long. Stop: fechamento ACIMA da MA7 (valor)." (1 número). Ao tocar: "QED! Tocamos na Linha Branca! Fechamos o short e entramos long junto com ele, stop justinho."
- Se ele mudar o plano (desistir, outro nível, entrar antes), seguimos o que ele disser.

## Entrada no toque da MA7 e saída na MA21 / RSI 50 (Augustus aprovou, 29/11 ~22:00) — VALE SEMPRE
Base: entradas dele no toque da MA7 do 343 durante a vela (26/11 14:09, 27/11 08:26 "possível entrada na MA7/MA49", 29/11 14:09, 29/11 21:00) e saídas no fechamento ao bater na MA21 + Resistência Inferior do RSI (26/11 14:09, 29/11 21:00). Complementa (não substitui) o long na confirmação ACIMA da MA7 (regra 28/11): vale o que acontecer primeiro.
- Quando vale: fora do trade, sem condição de short fechada, com o gatilho/plano de long dele ativo (estado.json 343m.gatilho_long_dollynho) e a MA7 do 343 a até ~1,5% do preço.
- Nível da ordem = MA7 da PRÓXIMA vela (média dos últimos 6 fechamentos, regra 28/11 ~14:45), escrito com 1 número.
- Mensagem (fora do trade): "Seguimos fora. Possível entrada no toque da MA7 (59,4K), saída na MA21 / RSI 50." Se a confirmação ACIMA da MA7 também estiver valendo, pode somar numa frase só.
- No fechamento seguinte, conferir no OHLC se a vela tocou o nível (mínima <= nível <= máxima, tolerância ~0,1%). Tocou → registrar long em estado.json ("entrada": preço = nível, "via": "toque na MA7 intracandle (padrão do Dollynho)") e aplicar a gestão NESTE fechamento:
  1. Fechou ABAIXO da MA7 → stop: "Chegamos a entrar na MA7, mas fechamos ABAIXO dela. Seguimos fora." (resultado em trade_anterior).
  2. Bateu na MA21 (máxima a até ~0,15% dela ou acima) e fechou ABAIXO da MA21 com RSI ABAIXO de 50 → saída no fechamento: "Chegamos a entrar na MA7, mas fechamos por conta da MA21 e da Resistência Inferior no RSI." (resultado em trade_anterior; volta a valer o plano de reentrada).
  3. Fechou ACIMA da MA21 com RSI ACIMA de 50 → mantém (baliza bullish): "Mantemos o trade. Stop: fechamento ABAIXO da MA7 (valor)."; daí em diante gestão normal (no lucro, stop na MA7).
  4. Nenhum dos três → mantém, stop = fechamento ABAIXO da MA7; alvo = MA21 / RSI 50.
- A ⚖️ e as notas internas registram entrada, saída e resultado estimado; diferença com o que ele postar vai para o placar.

## Cruzes do Raicher Strategy 2 (Augustus aprovou, 30/11) — VALE SEMPRE, SÓ NARRAÇÃO
- Campo `cruzes_rs2` de cada timeframe (regra em calibracao/raicher_strategy2.md): amarela = MA21xMA77, branca = MA77xMA231, vermelha = MA686xMA1372, laranja = MA686xMA2744, verde = MA1372xMA2744.
- Quando `nova_no_fechamento` = true, cite em uma linha: "❌ Cruz Vermelha no 343 (MA686 cruzando bearish a MA1372)" com a seta do sentido. Vermelha bearish = "1º sinal de bear, precisa da Laranja E Verde para confirmar"; laranja/verde no mesmo sentido depois = "confirmando".
- Não cite cruzes antigas (só a do fechamento atual). Não abre, não fecha e não muda stop/alvo por causa da cruz: decisão continua pelas regras atuais até o teste histórico ser aprovado.

## Padrões do Dollynho em observação (Augustus, 30/11 17:50) — VALE SEMPRE
- Não pergunte ao Augustus a cada 2ª ocorrência. Registre cada ocorrência em calibracao/padroes_em_observacao.md (data, timeframe, o que ele fez, se o padrão funcionou no preço depois).
- Só leve ao Augustus quando o padrão estiver maduro: 4+ ocorrências, nenhuma contradição clara do próprio Dollynho, e resultado no preço conferido (e, quando der, teste no histórico). Aí pergunte se faz sentido virar padrão, com os números.
- Até a aprovação, o Log segue as regras atuais.

## Tabela de resultados (30/11) — VALE SEMPRE
- Ao fechar um trade nosso (stop, alvo ou zerado), acrescente uma linha em calibracao/resultados.md (lado, entrada data/preço, saída data/preço/motivo, % sem alavancagem) e atualize o Resumo.
- Quando o Dollynho anunciar entrada ou saída, preencha a tabela dele (preço estimado = nível citado, marcado "est.").

## Linhas no RSI (30/11)
- calibracao/linhas_rsi.json guarda linhas desenhadas no RSI (hoje: Down Trend do RSI de Março-2024 do Raicher, Semanal). No Log do Semanal, diga se o RSI está ACIMA ou ABAIXO dela (valor = rsi0 + inclinação × semanas). Rompimento/perda só no fechamento semanal.

## Short no toque da MA7/EMA7 e "se ele entrar short, entre também" (Augustus aprovou, 30/11 ~18:25) — VALE SEMPRE
Base: Dollynho 30/11 14:09 "Possível entrada no toque da MA7/EMA7." (preço ABAIXO da MA7/EMA7, candle de confirmação). Espelho para SHORT da regra de 29/11 (long no toque da MA7). Augustus: "sim, se ele entrar short entre também".
- **Seguir as entradas short dele:** quando ele anunciar short (no toque, na perda de uma média, no fechamento, em qualquer nível), os Logs entram junto no mesmo nível/fechamento. Grave "entrada" short em estado.json com "via": "seguindo o Dollynho (<frase dele>)" e preço = nível dele (ou o nosso cálculo do toque, se ele não deu preço). Stop: o que ele disser; se não disser, "stop justinho" na mensagem e, nas notas internas, fechamento do 343 ACIMA da MA7 da vela.
- **Plano dele no toque (ordem no nível):** fora do trade, com o plano "entrada no toque da MA7/EMA7" ativo (estado.json 343m.gatilho_short_dollynho) e o preço ABAIXO das duas, a ordem fica na MA7/EMA7 da vela. Toque da EMA7 durante a vela ⇔ máxima >= EMA7 do fechamento anterior (a EMA7 intracandle = 0,75 × EMA7 anterior + 0,25 × preço); toque da MA7 ⇔ máxima >= média dos últimos 6 fechamentos. Tolerância ~0,1% abaixo. Vale o toque da mais baixa das duas.
- **No fechamento seguinte, conferir no OHLC.** Tocou → registrar o short no nível e aplicar a gestão NESTE fechamento:
  1. Fechou ACIMA da MA7 da vela → stop: "Chegamos a entrar no toque da EMA7, mas fechamos ACIMA da MA7. Seguimos fora." (resultado em trade_anterior).
  2. Fechou ABAIXO → mantém: "Entramos short no toque da MA7/EMA7! Stop: fechamento ACIMA da MA7 (valor)." Depois, gestão normal (no lucro, stop na MA7/EMA7 candle a candle; nunca volta ao prejuízo). 🎯 = suportes do alvos.py (ex.: Linha Vinho/Trend das Agulhadas ~57,8K, Linha Branca ~57,3K).
  Não tocou → sem entrada no toque; a entrada na confirmação ABAIXO da MA7 (fechamento) continua valendo como antes.
- **Mensagem antes do toque (fora do trade):** "Seguimos fora. Short no toque da MA7/EMA7 (59,3K), junto com ele." (1 número = nível da mais baixa).
- Se ele anunciar long na Linha Branca com o short aberto, vale o plano de 29/11 (zera o short no nível e entra long). Se ele desistir ou mudar o nível, seguimos o que ele disser.

## Projeções das médias (Augustus aprovou, 01/12) — SÓ NARRAÇÃO — EM TESTE (ele pode pedir para retirar; ver docs/mudancas_em_teste.md)
- Campo `projecoes` de cada timeframe (modo "flat" do Raicher Strategy: supõe o preço parado no último fechamento).
- Cite em UMA linha só quando relevante: `velas_para_cruzar_preco_parado` ≤ 3, ou `distancia_pct` do `preco_para_cruzar_na_proxima` até ±2%. Ex.: "👀 Se o preço ficar aqui, a MA7 cruza a MA77 em ~3 velas" / "👀 Fechando ACIMA de 61.400, a MA7 cruza a MA21 já no próximo candle".
- Stop na MA7: pode completar com o valor projetado: "❌ Stop na MA7 (~59.998 no próximo fechamento)" usando `ma7_proxima_vela`.
- Não abre, não fecha e não muda trade por causa da projeção.

## 📣 Versão X (Augustus aprovou, 01/12 09:56) — EM TESTE
Depois do post (antes da 📌), para cada timeframe que fechou, acrescente um bloco "📣 Versão X" num bloco de código (```), pronto para o Augustus copiar e postar no X. Mesma leitura e mesmos números do Log; muda só a forma, para ser autoral (não imitar o estilo do Dollynho: sem ";" no fim das frases, sem "Seguimos, senhores", sem MAIÚSCULAS de ênfase).
Formato:
```
₿ BTC <TF> | <dd/mm hh:mm> — <preço> (<variação>%)

Viés: <veredito em uma frase curta>.
• <dado 1 com número: preço x médias>
• <dado 2 com número: RSI ou Stoch>
• <dado 3: projeção das médias, cruz do Raicher Strategy 2 ou distância até stop/alvo em %, o que for mais relevante>

Plano: <posição/plano em uma linha, com nível>.
<stop e alvo, ou resistência/suporte principal, em uma linha>
```
- Sem placar, sem aviso de risco e sem hashtag no bloco (pedido do Augustus).
- Envie também o gráfico do projeto (dados/charts/<tf>.png) desse timeframe com SendUserFile, para ele postar junto (é o mesmo gráfico do passo 10; não mande duplicado).
- Se o trade mudou (entrada, stop, alvo), o "Plano" diz isso primeiro.

## Stop de entrada nova e plano do próximo trade (Augustus aprovou, 01/12 09:25) — EM TESTE
Atualiza as regras anteriores sobre stop de entrada nova (inclusive as do toque na MA7 de 29/11 e 30/11) e sobre a linha de ação fora do trade. Estudo: calibracao/estudo_alvos_stops.md. Para desfazer: docs/mudancas_em_teste.md.
1. Stop de entrada nova (long ou short, qualquer via): fechamento além da MA21/EMA21 do 343, do lado que protege. Se a MA21 estiver do lado errado (long abaixo dela, short acima dela), o stop é a MA7 (fechamento). Se o Dollynho declarar o stop, use o dele. No lucro (fechamento ≥ 0,5% a favor da entrada), o stop passa para a MA7/EMA7, candle a candle, e nunca volta ao prejuízo.
2. Plano do próximo trade (fora do trade): seguir o lado do 686 e do Diário.
   - 686 e Diário bearish + resistência forte (EMA77/MA77/MA343 ou linha desenhada) a até ~2% acima do preço → "Seguimos fora. Short na <resistência> (valor), se chegarmos lá." (mesmo com o 343 bullish e o Stoch na Máxima).
   - Long no recuo à MA7/MA49 só quando a próxima resistência estiver a mais de ~2% ou o 686/Diário estiverem bullish.
   - Com Bilau 2D ativo, plano de long numa linha desenhada de suporte (ex.: Linha Branca) continua valendo.
3. Alvos: sem mudança por enquanto (em observação).

## Stop que aperta candle a candle na média perdida (Augustus aprovou, 02/12 ~14:35; suspensa ~20:10; REATIVADA 02/12 ~22:00) — EM TESTE
**REATIVADA (Augustus, 02/12 ~22:00: "pode seguir a regra dele então")**, depois de o Dollynho apertar MA21 → MA7 no 21:00 de 02/12, exatamente o nível que a regra dava (3ª ocorrência). Vale o item 4: se ele declarar outro stop, o dele prevalece. Ficou suspensa de ~20:10 a ~22:00 de 02/12.
Base: 2 ocorrências dele no short de 01/12 19:52 (02/12 08:26 MA77 → "Stop na MA7", trade −0,18%; 02/12 14:09 MA7 → "Nosso stop passa a ser a MA21" depois de fechar de volta ABAIXO da MA21, trade +0,27%). Substitui, para trade ABERTO, a parte "no lucro (≥ 0,5%) o stop passa para a MA7/EMA7" da regra de 01/12 09:25 e a regra de 26/11 (sem lucro, stop segue largo). O stop de ENTRADA continua como está (o dele, ou a regra de 01/12 09:25). Para desfazer: docs/mudancas_em_teste.md.
1. Com trade aberto, a cada fechamento do 343 (a partir do 2º fechamento depois da entrada; a vela de confirmação logo após a entrada não mexe no stop — 01/12 21:00 ele manteve a MA77), olhe a MA7 e a MA21 do 343 (médias simples, nível da PRÓXIMA vela: MA7 = média dos últimos 6 fechamentos, MA21 = média dos últimos 20).
2. Short: se o fechamento está ABAIXO de uma delas e ela está ABAIXO do stop atual, o stop desce para ela; se as duas servem, vale a mais próxima do preço (a mais baixa). Long: espelho (fechamento ACIMA, sobe para a mais alta abaixo do preço).
3. O stop só aperta, nunca afrouxa, mesmo que isso leve o stop para perto do empate ou para um pequeno prejuízo (ele aceitou isso nas 2 vezes).
4. Se o Dollynho declarar outro stop, vale o dele (regra 18/11 ~22:10). Diferença entre o nosso aperto e o dele vai para o placar.
5. Mensagem: quando o stop mudou neste fechamento, a linha de ação diz "❌ Nosso stop passa a ser a MA21 (valor)." (1 número); se não mudou, segue como antes ("Stop: fechamento ACIMA da MA21 (valor).").
6. Notas internas: registre o stop anterior, o novo e o resultado se for acionado (empate/ganho/perda).

## Long de 03/12: STOP MANTIDO (Augustus, 03/12 ~14:40 — substitui o "sem stop" de ~14:25)
O Dollynho escreveu às 14:09 "Sem suporte, daqui pra baixo a gente só compra más" (sem stop), mas o Augustus decidiu manter o stop. O long aberto em 03/12 08:26 (~53.900 est.) fecha num fechamento do 343 ABAIXO de 52.000 (intracandle não stopa). Na mensagem: "stop justinho" ou "Stop: fechamento ABAIXO de 52,0K." Alvos: 🎯 Suporte Inferior no RSI (dele, ~57,0K) e MA7/EMA7 do 343. No lucro, vale a regra de aperto candle a candle (MA7/MA21), nunca volta ao prejuízo. Se o 343 fechar abaixo de 52.000 e ele seguir comprado, nós saímos e a diferença vai para o placar.

## Divergência de longo alcance no RSI (Augustus aprovou, 05/12 ~22:35) — VALE SEMPRE, SÓ LEITURA
Origem: Dollynho 05/12 21:00 no 686 ("Vejam o tamanho da Divergência no RSI!!": fundo de RSI de 14/11, 11,13 a ~63K, x agora 13,87 a 43K), que o campo `divergence` (janela de 30 velas) não pegou.
- Cada timeframe agora traz `rsi.divergencia_longa` (raicher/analyze.py, long_divergence): compara o fundo/topo das últimas 10 velas com o RSI mais extremo das ~150 velas anteriores. Alta = preço com mínima MENOR e RSI com fundo MAIOR, os dois fundos de RSI abaixo de 35 e nenhum fundo de RSI mais baixo no meio; baixa = espelho com máximas e RSI acima de 65. Traz a referência (data, preço, RSI) e o atual.
- Antes de escrever a linha do RSI de qualquer timeframe, leia `divergence` E `divergencia_longa`. Se qualquer um vier preenchido, a linha do RSI abre com a divergência (regra de 18/11): "👀 Vejam a DIVERGÊNCIA no RSI!" ⬆️ (alta) / ⬇️ (baixa). Não repetir em todo fechamento seguido se nada mudou; volte a citar quando o RSI renovar o fundo mantendo a divergência ou quando ela for desfeita ("RSI renovou a mínima e desfez a DIVERGÊNCIA" quando o campo sumir porque o RSI furou o fundo de referência).
- Só narração: não abre, não fecha e não muda stop/alvo/veredito.

## Long de 05/12: seguir EXATAMENTE o Dollynho (Augustus, 07/12 ~08:45)
Dollynho 07/12 08:26: "Precisamos nos manter ACIMA da Resistência Superior no Stoch e ACIMA da MA7!". Augustus: "pode seguir exatamente o que ele está fazendo". Para o long aberto em 05/12 19:52 (43.292):
- Stop = fechamento do 343 ABAIXO da MA7 da PRÓXIMA vela (média dos últimos 6 fechamentos). Isso SUBSTITUI o aperto para a MA21 desta posição (o aperto de 02/12 não leva o stop acima da MA7 enquanto valer a condição dele). MA7 candle a candle, nunca abaixo da entrada.
- Stoch do 343 fechando ABAIXO de 80 = condição dele quebrada: linha "🚨 Perdemos a Resistência Superior no Stoch! CUIDADO!!" ⬇️; o trade só fecha no fechamento ABAIXO da MA7 ou quando ele anunciar saída.
- Linha de ação: "Mantemos o trade, 🎯 EMA49. ❌ Stop: fechamento ABAIXO da MA7 (valor)." (1 número). No RSI, próxima referência dele = Resistência Inferior (50).
- Se ele declarar outro stop, alvo ou saída, seguimos o que ele disser.

## Long de 05/12: stop na MA21 (Augustus, 07/12 ~21:15: "siga ele") — substitui o stop na MA7 da seção acima
Dollynho 07/12 21:00 (343): "Suporte na MA21." e "Queremos nos manter ACIMA da Resistência Superior" (não repetiu "ACIMA da MA7"). Para o long aberto em 05/12 19:52 (43.292):
- Stop = fechamento do 343 ABAIXO da MA21 da PRÓXIMA vela (média dos últimos 20 fechamentos; ~46.438 para o 02:43 de 08/12). Fechar ABAIXO da MA7 NÃO fecha o trade: linha "🚨 Perdemos a MA7! Nosso suporte é a MA21 (valor)." ⬇️.
- Stoch fechando ABAIXO de 80 segue como alerta ("🚨 Perdemos a Resistência Superior no Stoch! CUIDADO!!"), não fecha o trade.
- Linha de ação: "Mantemos o trade, 🎯 EMA49. ❌ Stop: fechamento ABAIXO da MA21 (valor)." (1 número). Aperto candle a candle só se ele indicar outro nível.
- Para quem está fora, a entrada dele é "breakout do Suporte Inferior no RSI e da EMA21" (registrar; não muda nosso trade).
- Se ele declarar outro stop, alvo ou saída, seguimos o que ele disser.

## Diário: 🎯 EMA21 e Linha Vermelha (Augustus, 09/12 ~21:20: "sim")
Dollynho 09/12 21:00 (Diário): "🎯 Alvo imediato na EMA21;" / "Suporte na MA7." / "Atenção a Linha Vermelha logo acima, da Downtrend de Agulhadas Clássicas. Abaixo dela a vida tende a ficar difícil... Queremos recuperá-la o mais rápido possível!".
- No bloco DIÁRIO, enquanto o Diário estiver ACIMA da MA7/EMA7 e ABAIXO da EMA21: a linha de ação traz o alvo dele com 1 número, "🎯 Alvo imediato na EMA21 (valor do JSON 1D, ~55,5K em 09/12). Suporte na MA7." (substitui "principal Resistência aqui, a MA2401"; a MA2401 só aparece se o preço tocar/rejeitar nela).
- Linha Vermelha do Diário = Downtrend de Agulhadas Clássicas (mesma linha; valor pelo raicher/alvos.py no horário do Log, ~51,2–51,4K em 09/12, descendo ~100/dia). Enquanto o Diário fechar ABAIXO dela: uma linha de leitura "👀 Seguimos ABAIXO da Linha Vermelha, precisamos recuperá-la!" ⬇️ (ou "Rejeitamos a Linha Vermelha;" ⬇️ se a máxima chegar a até ~0,3% dela e fechar abaixo). Fechou ACIMA = "🚨 Recuperamos a Linha Vermelha!" ⬆️ (a confirmar no Diário seguinte). Não repetir todo dia se nada mudou.
- No 343/686 (dentro do dia), a Linha Vermelha pode ser citada como a resistência acima quando a máxima chegar perto dela (≤ ~0,5%).
- 🎯 EMA21 tocado (máxima ≥ EMA21 do Diário) = "QED, tocamos na EMA21!"; o próximo 🎯 é o que ele disser (sem ele, MA21 1D e o próximo cluster do alvos.py).
- Se ele declarar outro alvo/suporte no Diário, vale o dele (estado.json 1D.alvos_dollynho).

## Long de 14/12 21:00: esperar o 686/343 dele (Augustus, 15/12 ~01:00)
No Diário de 14/12 21:00 o Dollynho escreveu "A prudência pede para aguardar o arrefecimento do StochRSI ou a recuperação da MA7. É o que faremos!" (fora). O nosso long do 343 (arrefecimento total, 45.693, stop = fechamento ABAIXO de 45.030) CONTINUA ABERTO até ele postar o 686/343. Augustus: "espere os próximos logs, 686 e 343 dele para saber, se ainda assim ele manter o trade, mantenha o que ele achar".
- Até ver o post dele do 686/343: o trade segue pela regra normal (só fecha no stop, 45.030).
- Quando o post dele aparecer (em calibracao/historico/novos, em resposta do Augustus ou em print): se ele estiver fora / mandar aguardar, ⚖️ ZERAR LONG no próximo fechamento ("Fechamos o trade, seguindo a prudência dele."); se ele estiver comprado ou mantiver o plano de long, MANTER com o stop/alvo dele.
- Diferença vai para o placar.
- ATUALIZAÇÃO 15/12 ~01:05 (post dele visto): ele ficou FORA no 686 ("Aguardemos!") e no 343, com ORDENS DE COMPRA na Linha Dourada (~44,2K) e na Linha Azul (~42,9K) ("Espero amanhecer comprado!"). Logo: no fechamento das 02:43, ⚖️ ZERAR LONG ("Fechamos o trade, seguindo ele; ordens na Dourada e na Azul.") — se o 343 fechar abaixo de 45.030 antes, é stop normal. Depois, vale o plano dele: long no toque da Dourada/Azul durante a vela (mínima ≤ valor do alvos.py no horário +0,1%), mesmo intracandle, preço = valor da linha, "via": "ordem do Dollynho na Dourada/Azul (14/12 21:00)"; stop justinho (ele não deu; nas notas, fechamento do 343 ABAIXO da linha tocada). Se a Dourada já for tocada ANTES do fechamento das 02:43, o nosso long antigo já foi stopado (45.030 fica acima) e entramos na Dourada.

## Long da Dourada de 15/12: ele está FORA (post 15/12 21:00, visto ~21:07) — CONFIRMADO pelo Augustus ("vamos seguir ele")
Dollynho 15/12 21:00 (343): "Mas nos mantemos de fora, voltamos a aguardar o arrefecimento total do StochRSI ou a recuperação da MA7 que está logo acima." Pela regra 18/11 ~22:10 (seguimos a decisão dele) e o precedente de 14/12: no fechamento do 343 de 16/12 02:43, ⚖️ ZERAR LONG da Dourada (44.220): "Fechamos o trade, seguindo ele: aguardamos o arrefecimento total do Stoch ou a recuperação da MA7." (resultado em trade_anterior e calibracao/resultados.md). Se fechar ABAIXO da Dourada antes, é stop normal. Não abrir nada no mesmo fechamento. Depois: long só no arrefecimento total do Stoch do 343 (regra 28/11) ou na recuperação confirmada ACIMA da MA7 (regra 28/11 ~14:30). Se o Augustus disser para manter, vale o que ele disser (estado.json 343m.pendencia_seguir_dollynho).

## Long de 16/12: stop na MA7 e 🎯 RSI 70 (Augustus, 17/12 ~14:45: "Seguir ele: MA7")
Dollynho 17/12 14:09 (343): "Suporte na MA7." + "🎯 Resistência Superior no RSI; 🎯 Linha Vermelha!" + "StochRSI na Máxima!! Precisamos nos manter ACIMA da Resistência Superior." Para o long aberto em 16/12 21:00 (43.976):
- Stop = fechamento do 343 ABAIXO da MA7 da PRÓXIMA vela (média dos últimos 6 fechamentos; ~44.611 para o 19:52 de 17/12). Substitui o 45.450 (MA21) e o aperto para a MA21 desta posição; MA7 candle a candle, nunca abaixo da entrada. Fechar ABAIXO da MA21 NÃO fecha o trade.
- Stoch fechando ABAIXO de 80 = "🚨 Perdemos a Resistência Superior no Stoch! CUIDADO!!" ⬇️, alerta, não fecha o trade.
- Linha de ação: "Mantemos o trade, 🎯 Resistência Superior no RSI e Linha Vermelha. ❌ Stop: fechamento ABAIXO da MA7 (valor)." (1 número). RSI fechando ≥ 70 = "QED, tocamos na Resistência Superior no RSI!" (sem parcial por conta própria).
- Se ele declarar outro stop, alvo ou saída, seguimos o que ele disser.

## Long: perda da MA7 com RSI ACIMA do Suporte Inferior = possível beartrap (Augustus aprovou, 17/12 ~21:50) — VALE SEMPRE
Dollynho 17/12 21:00 (343, long de 16/12 com "Suporte na MA7"): "Perdemos a MA7/EMA7; Mas nos mantemos ACIMA do Suporte Inferior no RSI, portanto, possivelmente é um beartrap! ... Seguimos, aguardando a confirmação para evitar o beartrap." (sem saída). Espelho da regra do short de 09/11 (recuperar a MA7 com RSI ABAIXO do Suporte Inferior não fecha o short).
- Long aberto com stop na MA7 (/EMA7): se o 343 fechar ABAIXO da MA7 com o RSI ainda ACIMA do Suporte Inferior (~43,6), o trade NÃO fecha. Mensagem: "🚨 Perdemos a MA7/EMA7! ⬇️" + "Mas seguimos ACIMA do Suporte Inferior no RSI: possível beartrap! ↔️" + linha de ação "Mantemos o trade, aguardando a confirmação. ❌ Stop: confirmação ABAIXO da MA7 (valor da próxima vela)."
- O trade fecha: (a) no fechamento seguinte que CONFIRMAR ABAIXO da MA7 da vela (média dos últimos 6 fechamentos); (b) já no fechamento em que o 343 estiver ABAIXO da MA7 com o RSI ABAIXO de 43,6; (c) fechamento abaixo da entrada (no lucro o stop nunca volta ao prejuízo). Fechou de volta ACIMA da MA7 = "👀 Bear trap na MA7;" ⬆️ e o stop volta a ser a MA7 normal.
- Short: espelho (perder… recuperar a MA7 com RSI ABAIXO do Suporte Inferior não fecha; já valia desde 09/11).
- Se ele declarar saída/outro stop, vale o dele.

## Reentrada long de 18/12 e baliza = Média do RSI (Augustus, 18/12 ~14:10)
Dollynho 18/12 08:26 (343): "Nossa baliza aqui passa a ser a Média do RSI;" + "Mantemos a posição, e por Suporte imediato temos a Linha Azul." (ele segue no long de 16/12 21:00, 43.976; nós tínhamos saído às 02:43 a 44.800). Augustus: "Reentrar long já" e "Sim, trocar" a baliza.
- Long reaberto no fechamento do 343 de 18/12 14:09 (45.220), estado.json 343m.entrada.
- Stop: fechamento do 343 ABAIXO da Linha Azul (Azul das EMAs, valor do alvos.py no horário, ~42,6K) OU RSI fechando ABAIXO da Média do RSI. Perder a MA7/MA21 com o RSI ACIMA da Média NÃO fecha o trade (alerta "🚨 Perdemos a MA7!" ⬇️). Intracandle não stopa.
- Alvos dele: 🎯 Linha Vermelha (~60K) e 🎯 Resistência Superior no RSI (70).
- Linha de ação: "Mantemos o trade, 🎯 Linha Vermelha. ❌ Suporte na Linha Azul (valor)." (1 número).
- Veredito do 343 (substitui a baliza 50 da regra 25/11 item 3): RSI ACIMA da Média = "343: BULLISH ⬆️" (ressalva se o preço estiver ABAIXO da MA7: "(ABAIXO da MA7, mas ACIMA da Média no RSI)"); ABAIXO da Média = "343: BEARISH ⬇️". Troque de novo quando ele declarar outra.
- Se ele declarar outro stop, alvo ou saída, seguimos o que ele disser.

## Stoch ACIMA de 80 = favorável; resistência logo acima no Diário (Augustus aprovou, 19/12 ~22:05) — VALE SEMPRE
Base: 9 ocorrências dele (08/12–19/12, no 343, 686 e Diário; calibracao/padroes_em_observacao.md): Stoch acima de 80 é o que ele QUER ("está favorável!!", "de volta ACIMA da Resistência Superior, como queríamos!", "queremos nos manter aqui!"). SUBSTITUI, só na narração, a regra 9 do formato de 23/11 ("no teto = cuidado"), o "Stoch na Máxima! CUIDADO!!" do vocabulário de 26/11 e o "Stoch cruzando bearish!! CUIDADO!!" de 23/11 19:52 quando o Stoch segue acima de 80.
1. Stoch fechando ACIMA de 80 (subindo, na Máxima ou descendo sem perder o 80) → leitura positiva com seta ⬆️: "StochRSI está favorável!!" / "Stoch de volta ACIMA da Resistência Superior, como queremos!" / "Seguimos ACIMA da Resistência Superior no Stoch!". Sem "CUIDADO!!" e sem ressalva de Stoch no veredito.
2. "🚨 CUIDADO!!" e seta ⬇️ SÓ quando o Stoch fecha ABAIXO de 80 ("🚨 Perdemos a Resistência Superior no Stoch! CUIDADO!!"). Cruzamento bearish K x D ainda ACIMA de 80 (no fechamento em que cruza ou nos seguintes) = sem 🚨, como ele (686 e 343 de 19/12 21:00, 12/12 21:00): "StochRSI cruzando, fiquemos atentos! Queremos nos manter ACIMA da Resistência Superior." com seta ↔️ (Augustus, 19/12 ~22:40: "apenas siga o que ele faz"; substitui o item (b) anterior e a exceção de 09/12 21:00).
3. Não muda decisões: a ⚖️, entradas (inclusive "Stoch na Máxima = FICAR DE FORA / entrada no recuo"), stops e alvos seguem as regras atuais.
4. Diário: quando a máxima do candle chegar a até ~1% de uma média longa ou linha desenhada acima do preço (ex.: MA2744), cite numa linha "⚠️ Logo ACIMA temos a <média/linha>;" (↔️, sem número se a linha de ação já tiver o seu). Se o RSI estiver abaixo de um nível que ele usa como resistência (ex.: Suporte Inferior ~41,86–43,6 vindo de baixo), pode citar "👀 De olho no Suporte Inferior no RSI, que aqui atua como Resistência;" ↔️.

## Primeiro fechamento do lado novo (Augustus aprovou, 20/12 ~22:30) — VALE SEMPRE
Base: 2 erros de redação no lote de 20/12 21:00. No Semanal, escrevemos "Stoch ensaiando virar" quando ele "confirmou cruzamento bullish!". No 2D, escrevemos "RSI segue ACIMA do Bilau" quando era o 1º fechamento acima de 25,78 ("finalmente fechamos ACIMA!!"). O "acima" da véspera vinha do 2D ABERTO.
1. Antes de escrever "segue/seguimos" em qualquer linha (preço x média, RSI x Média/nível, Stoch x nível, K x D), compare com o último candle FECHADO do mesmo timeframe: dados/ohlc/<tf>.csv.gz, o campo "event" do JSON ou dados/history. Nunca compare com a leitura de um Log anterior feita com o candle ABERTO (2D/3D de véspera, Diário intradiário).
2. Se este fechamento é o 1º do lado novo:
   - Preço/RSI: "Fechamos ACIMA/ABAIXO da <x>, a confirmar;" ou "Recuperamos/Perdemos a <x>;". Se o lado antigo durou muito (~5+ velas seguidas), use "Finalmente fechamos ACIMA/ABAIXO da <x>!!" e, quando ajudar, o tempo: "Depois de N dias, finalmente fechamos ACIMA da MA7;". Conte as velas no OHLC; não estime.
   - Stoch K x D: "Stoch cruzou bullish/bearish" (event ROMPEU, ou K passou a D neste fechamento).
3. Se é o 2º fechamento do lado novo (event CONFIRMOU depois de um ROMPEU): "Confirmamos ACIMA/ABAIXO da <x>" / "Stoch confirmou o cruzamento bullish/bearish!". Do 3º em diante: "Seguimos ACIMA/ABAIXO".
4. "Ensaiando cruzar" só quando o Stoch ainda NÃO cruzou no fechamento (regra de 26/11). Com K já do outro lado da D, nunca use "ensaiando".
5. É só redação. Setas, veredito, ⚖️, stop e alvo não mudam.

## Reentrada long de 20/12: seguir o long dele (Augustus, 20/12 ~22:30: "o que você acha melhor?" → recomendação do Claude aplicada; ele pode vetar)
Dollynho 20/12 22:22, em resposta a "segue o long irmão?": "Sim, seguimos! rs". Ele segue no long de 16/12 21:00 (43.976) com "Suporte na MA21" (343, 21:00) e não saiu quando o RSI perdeu a Média do RSI às 19:52 (nós saímos a 45.892). É a 2ª vez neste long que a nossa saída diverge da dele (1ª: 18/12 02:43, reentrada 18/12 14:09).
- No fechamento do 343 de 21/12 02:43: se fechar ACIMA da MA21 da vela (média dos últimos 20 fechamentos; ~46.037), ⚖️ ABRIR LONG no fechamento. Grave "entrada" long em estado.json com "via": "seguindo o Dollynho ('Sim, seguimos!' 20/12 22:22)". Mensagem: "Voltamos ao long junto com ele, suporte na MA21 (valor)."
- Se fechar ABAIXO da MA21: sem entrada. "Perdemos a MA21, o suporte dele; seguimos fora." O plano volta ao gatilho normal (ACIMA da MA7 com o RSI ACIMA da Média).
- Stop do long reaberto: fechamento do 343 ABAIXO da MA21 da PRÓXIMA vela (média dos últimos 20 fechamentos), candle a candle; intracandle não stopa. RSI fechando ABAIXO da Média do RSI NÃO fecha mais este long: é alerta ("RSI segue ABAIXO da Média; atenção!" ⬇️). Isso substitui, para esta posição, o "RSI fechando ABAIXO da Média" da seção de 18/12. O veredito do 343 continua pela Média do RSI (só narração).
- Alvos dele: 🎯 Linha Vermelha (~60K) e 🎯 RSI 70. Linha de ação: "Mantemos o trade, 🎯 Linha Vermelha. ❌ Suporte na MA21 (valor)."
- Se ele declarar outro stop, alvo ou saída, seguimos o que ele disser. Se o Augustus vetar esta reentrada, apague esta seção e fique fora.

## Long dele na Linha Azul (Dollynho 21/12 08:26, visto ~08:42)
Dollynho 21/12 08:26 (343): "Senhores, manterei a posição aqui, sobretudo pq o StochRSI já arrefeceu bastante e o RSI nos indica possível Bear trap. Portanto, renovarei as compras na linha Azul, aumentando a mão." Ele segue LONG desde 16/12 21:00 (43.976) mesmo confirmando ABAIXO da MA21. Nós estamos FORA (a reentrada de 20/12 não disparou às 02:43). Pela regra 18/11 ~22:10 (seguimos as entradas dele) e o precedente de 14/12 (ordens na Dourada/Azul):
- Linha Azul = "Azul das EMAs (343)" do raicher/alvos.py, valor NO HORÁRIO do Log (~42.381 em 21/12 08:26, descendo ~75/dia). Se a MÍNIMA de qualquer vela do 343 tocar a Azul (até ~0,1% acima conta), ⚖️ ABRIR LONG no nível, mesmo intracandle. Grave "entrada" long em estado.json com "via": "ordem do Dollynho na Linha Azul (21/12 08:26)", preço = valor da linha.
- Stop: ele não deu. Mensagem "stop justinho"; nas notas internas, referência = fechamento do 343 ABAIXO da Azul. 🎯 dele: Linha Vermelha (~60K) e RSI 70; primeiro a MA7/EMA7 do 343 (próxima vela).
- Enquanto não toca: linha de ação "Seguimos fora. Ele segue comprado e renova compras na Linha Azul (valor); entramos junto se chegarmos lá." (1 número). O gatilho de long normal (343 fechando ACIMA da MA7 com o RSI ACIMA da Média, ou arrefecimento total do Stoch) continua valendo; vale o que vier primeiro.
- Se ele mudar o plano (sair, outro nível, entrar antes), seguimos o que ele disser. Se o Augustus vetar, apague esta seção.

## Stoch ACIMA de 80 cruzado para baixo = "Stoch segue favorável!" (Augustus aprovou, 30/12 ~21:40: "pode seguir o que ele faz") — VALE SEMPRE; SUBSTITUI a seção de 21/12 logo abaixo
Base: 5 ocorrências dele (23/12, 27/12, 28/12, 29/12 e 30/12 21:00, Diário, fora; calibracao/padroes_em_observacao.md): com o Stoch ACIMA de 80 e K ABAIXO da D, ele não usa 🚨 ("Stoch segue favorável!" / "StochRSI segue ACIMA da Resistência Superior."). O 🚨 de 29/12 errou no preço (Diário +4% em 30/12).
- Em qualquer timeframe, dentro ou fora do trade: Stoch fechando ACIMA de 80, cruzado para baixo ou não → "Stoch segue favorável!" / "StochRSI segue ACIMA da Resistência Superior!" com seta ⬆️ (ou ↔️ se K e D estão caindo juntos). Sem 🚨, sem "CUIDADO", sem ressalva de Stoch no veredito.
- "🚨 Perdemos a Resistência Superior no Stoch! CUIDADO!!" ⬇️ SÓ quando o Stoch fecha ABAIXO de 80.
- Só redação e seta: não muda ⚖️, entrada, stop nem alvo.

## (SUBSTITUÍDA em 30/12 pela seção acima) Stoch cruzando bearish ACIMA de 80 estando FORA = 🚨 CUIDADO (Augustus aprovou, 21/12 ~23:15)
Base: Dollynho 21/12 21:00 (Diário, fora, preço já ABAIXO da MA7): "StochRSI ainda ACIMA da Resistência Superior, mas cruzou e está ensaiando perdê-la! CUIDADO!" + 🚨 no print (K 85,89 < D 90,72). Ajusta o item 2 da regra de 19/12 ~22:05:
- FORA do trade: Stoch com K ABAIXO da D (cruzou no fechamento ou já cruzado) e ainda ACIMA de 80 → "🚨 StochRSI ainda ACIMA da Resistência Superior, mas cruzou e está ensaiando perdê-la! CUIDADO!" com seta ⬇️. Vale para 343, 686, Diário e prazos maiores.
- COM TRADE LONG ABERTO: segue o item 2 de 19/12 ("StochRSI cruzando, fiquemos atentos! Queremos nos manter ACIMA da Resistência Superior." ↔️, sem 🚨).
- Stoch fechando ABAIXO de 80 continua "🚨 Perdemos a Resistência Superior no Stoch! CUIDADO!!" ⬇️ em qualquer caso.
- Só redação e seta: não muda ⚖️, entrada, stop nem alvo. O veredito pode levar a ressalva "(Stoch cruzou acima de 80)" quando ajudar.

## Possível Agulhada Clássica no 343 e RSI colado no 70 (Augustus aprovou, 22/12 ~20:05) — VALE SEMPRE, SÓ NARRAÇÃO
Base: 5 menções dele à Agulhada Clássica no 343 (20/12 21:00, 21/12 08:26, 22/12 08:26 e 19:52 "QED, AGULHADA CLÁSSICA NESTE CANDLE!!!"; calibracao/padroes_em_observacao.md); as anteriores antecederam a alta de ~7,6% a partir de ~45,1K.
1. **Possível Agulhada Clássica:** quando, no 343m.json, `projecoes.cruzamentos` mostrar a MA7 cruzando para cima a MA21 E a MA77 em até ~3 velas (`velas_para_cruzar_preco_parado` ≤ 3 nos dois pares), depois de um candle que fechou ACIMA das três médias (MA7, MA21, MA77), a linha de projeção vira "🚨 Possível Agulhada Clássica!" ⬆️ (no lugar de "👀 Se o preço ficar aqui, a MA7 cruza a MA21..."). Espelho para baixo: "🚨 Possível Agulhada bearish!" ⬇️ (a confirmar com ele; usar só se as três cruzarem para baixo).
2. **QED:** só quando a MA7 já tiver cruzado de fato ACIMA da MA21 e da MA77 nos dados do fechamento (MA7 > MA21 e MA7 > MA77): "QED, Agulhada Clássica!" ⬆️. Não repetir nos fechamentos seguintes.
3. **RSI colado no 70:** RSI do timeframe entre ~66 e 70 (a até ~4 pontos da Resistência Superior, vindo de baixo) = "Estamos imediatamente ABAIXO da Resistência Superior no RSI; queremos ver um breakout aqui!!" ↔️ (no lugar de citar o 70 só como 🎯). Fechou ≥ 70 = "QED, breakout da Resistência Superior no RSI!" ⬆️.
4. Não muda ⚖️, entrada, stop, alvo nem veredito.

## Long: seguir o que o Dollynho está fazendo (Augustus, 23/12 ~20:30: "siga o que ele está fazendo" / "faça o que ele está fazendo") — VALE SEMPRE
Origem: 23/12 19:52 nós zeramos o long de 45.438 (+3,28%) na confirmação ABAIXO da MA7; ele seguiu long ("Nosso principal obstáculo é a EMA77; Mas nos mantemos ACIMA da MA77 e agora acima da EMA7"). 3ª saída nossa antes dele no long de 16/12.
- Long reaberto no fechamento do 343 de 23/12 19:52 (46.931), estado.json 343m.entrada.
- Enquanto ele estiver comprado, o nosso long segue o dele: só fecha quando ele anunciar saída/stop, ou num stop que ele declarar. Nossas regras de stop na MA7/MA21/baliza (inclusive 17/12 e o aperto de 02/12) viram ALERTA na mensagem, não saída. Ex.: "🚨 Perdemos a MA7! ⬇️" + "Mas a EMA7 e a MA77 seguram, como ele quer; ↔️".
- Sem stop dele: "stop justinho" na mensagem; nas notas internas, referência = fechamento ABAIXO da EMA7 E da MA77 do 343 (os apoios que ele citou) → alerta forte e conferir o post dele.
- Linha de ação: "Mantemos o trade junto com ele, 🎯 Resistência Superior no RSI e Linha Vermelha. Stop justinho." Obstáculo imediato: EMA77.
- Quando ele estiver fora, valem as regras normais de entrada/saída. Se ele declarar outro stop, alvo ou saída, seguimos o que ele disser.

## 3D: Downtrend Vinho e 🎯 Suporte Inferior no RSI (Augustus, 26/12 ~21:45: "faça o que ele fizer") — VALE SEMPRE
Dollynho 26/12 21:00 (3D): "🚨 Fechamos ACIMA da EMA7; Seguimos ACIMA da Média no RSI; Estamos cruzando a Resistência Superior no StochRSI. De olho na Downtrend Vinho logo ACIMA. 🎯 E no Suporte Inferior no RSI." (estado.json 3D.alvos_dollynho).
- No bloco TRÊS DIAS, a resistência principal é a Downtrend Vinho (3D) (valor pelo raicher/alvos.py NO HORÁRIO do Log; ~51,0K em 26/12, descendo ~95/dia), não a MA777. Linha de ação: "De olho na Downtrend Vinho logo ACIMA (valor). 🎯 Suporte Inferior no RSI." (1 número). Suporte (EMA7 do 3D) só se mudar ou for tocado.
- Máxima a até ~0,3% da linha e fechamento abaixo = "Rejeitamos a Downtrend Vinho;" ⬇️; fechamento ACIMA = "🚨 Fechamos ACIMA da Downtrend Vinho, a confirmar!" ⬆️. RSI 3D fechando ≥ ~43,6 = "QED, tocamos no Suporte Inferior no RSI!" e o próximo 🎯 é o que ele disser (sem ele, 50).
- Fechamento do 3D ACIMA de uma média-chave (EMA7) ele marca com 🚨 (positivo): pode usar "🚨 Fechamos ACIMA da <média>;" ⬆️.
- 2D (mesmo lote, Dollynho 26/12 21:00: "✅ Confirmamos ACIMA da EMA1614; StochRSI na Máxima!! De olho na MA21 logo Acima. E no Suporte Inferior no RSI."): no bloco DOIS DIAS, a linha de ação é "De olho na MA21 logo ACIMA (valor do JSON 2D). 🎯 Suporte Inferior no RSI." (1 número). "EMA1614" nos posts dele = a nossa EMA1617. Ele marca "Confirmamos ACIMA" com ✅. Mesma regra do QED quando o RSI 2D fechar ≥ ~43,6.
- Regra geral reforçada: no 3D (e nos demais timeframes), quando ele trocar resistência, suporte ou alvo, os Logs passam a usar o dele (estado.json <tf>.alvos_dollynho) até ele mudar de novo.
- 686 (mesmo lote, Dollynho 26/12 21:00: "Suporte na MA77."): no bloco 686, a linha de ação passa a ser "Suporte na MA77 (valor do JSON 686). Principal Resistência, a EMA77." (1 número). O veredito do 686 continua pela baliza EMA21 (estado.json 686m.baliza) até ele declarar outra; perder a MA77 do 686 = "🚨 Perdemos a MA77, nosso suporte! CUIDADO!!" ⬇️. RSI do 686 fechando ABAIXO da Média: ele usa "🚨 No RSI, fechamos ABAIXO da Média. Cuidado aqui!" ⬇️.
- 343 (mesmo lote): com a Linha Amarela (343) acima e ainda não rompida, pode abrir o bloco com "Até aqui, a Amarela tem sido imbatível;" ⬇️ (ele, 26/12 21:00). RSI do 343 abaixo do 70 com o 70 como 'dívida' (4 vezes): "Continuamos devendo um toque na Resistência Superior, estamos há N dias sem alcançar esse nível;" ↔️, N = dias desde o último RSI ≥ 70 (conte nos dados; 94 em 26/12).

## ALERTA DE REENTRADA nos Logs (Augustus, 26/12 ~21:55: "se tiver alguma reentrada preciso que me avise assim que possível") — VALE SEMPRE enquanto alertas/reentrada_estado.json tiver "ativo": true
Em todo Log, depois do passo 9, aplique os itens 4–6 de prompts/alerta_reentrada.md aos dados do fechamento (B confirmação ACIMA da MA7 com RSI ACIMA da Média, C arrefecimento total, D rompimento da Linha Vermelha/Amarela, A toque nas zonas, E invalidação). Se algum disparou e ainda não foi avisado: PushNotification com <routine_summary> cuja 1ª frase é o alerta ("Reentrada: 343 fechou ACIMA da MA7 (49,3K) com RSI ACIMA da Média."), e registre em alertas/reentrada_estado.json no mesmo commit do Log. O alerta é para o Augustus (ele pode estar fora mesmo com o trade dos Logs aberto); não muda a ⚖️ nem o trade dos Logs.

## Long de 23/12: "aguardar" dele no 686 não é saída (Augustus, 01/01 ~23:30: "siga ele")
Dollynho 01/01 21:00 (686): "Muita cara de beartrap, mas o mais prudente é aguardar a recuperação do Suporte Inferior no RSI." (sem dizer que saiu; Diário: "o prudente é aguardarmos fora a confirmação"). O long de 46.931 (parcial ~51.003) SEGUE pela regra de 23/12: só fecha quando ele anunciar saída/stop ou disser que está fora no 343. Linha de ação: "Mantemos o trade junto com ele; ele vê cara de beartrap e aguarda a recuperação do Suporte Inferior no RSI. Stop justinho." Fechamento do 343 ABAIXO de 46.931 = trade no prejuízo: dizer isso nas notas internas e na ⚖️, sem fechar por conta própria. Se o post do 343 dele mostrar saída, seguimos ele.
Post do 343 dele (01/01 21:00, visto 23:40): "Também aqui o prudente é aguardar a recuperação do Suporte Inferior no RSI, ou dip na downtrend Verde ou Azul." — sem saída declarada → o long segue (Augustus: "siga ele"). Na linha de ação: "Mantemos o trade junto com ele; ele aguarda a recuperação do Suporte Inferior no RSI ou dip na downtrend Verde/Azul. Stop justinho." Não dar número às downtrends Verde/Azul até serem medidas (linhas_pendentes.md).

# Pendências para conversar com o Augustus

## RESOLVIDO 01/12 09:28 (conversa antecipada; regras de stop e plano em teste, alvos em observação — ver calibracao/estudo_alvos_stops.md): divergências de ALVO e STOP (nossos Logs x Dollynho)
Pedido do Augustus (30/11 ~20:30): "amanhã conversarmos sobre as divergências em relação aos alvos e stops seus em relação aos dele". Não muda nenhuma regra até essa conversa.

### Caso que motivou: short 343 de 30/11 19:52 (entrada igual, ~59.058)
| | Nosso Log | Dollynho |
|---|---|---|
| Stop | fechamento ACIMA da MA7 da próxima vela (~59.461) | "Stop na MA21" (~59,8K; ~59.762 no 21:00) |
| Alvo | Linha Branca (~57.317), por causa do plano de long dele lá (29/11) | "Alvo na Linha Verde Tracejada" (~54,8K, abaixo do fundo 55.081) |
Corrigido para seguir ele (estado.json). Obs.: a regra "Stop na MA7 no lucro" (26/11) diz que short recém-aberto/sem lucro tem stop na MA21. Aplicamos a regra do toque (30/11 18:25: stop na MA7), e as duas regras se contradizem para uma entrada nova.

### Caso novo: 343 de 01/12 08:26 (os dois fora)
- Plano oposto: nosso Log previa long no recuo à MA7 (~59,8K); ele "Shortarei a EMA77, se chegarmos lá" (EMA77 do 343 ~62.059).

### Histórico para levar à conversa (placar.md / resultados.md)
- Stops: 4 dos nossos 5 trades perdedores desde 18/11 pararam na MA7 (−0,60%, −0,23%, −0,08%, −1,96%; o outro foi −0,93%, também na MA7). Ele costuma dar stop mais largo (MA21) em entrada nova e só aperta para a MA7 com lucro.
- 24/11 21:00 short: o 🎯 Linha Branca foi tocado em 25/11 14:09 e ele manteve parte da posição. Nós paramos na MA7 em 25/11 19:52 (−0,60%).
- 27/11 14:09 short: nosso stop era a MA21. Ele não entrou ("stop longe demais").
- 30/11 14:09: ele não deu stop para o short no toque. Nós definimos a MA7.
- Alvos: usamos os 2-3 primeiros grupos de níveis do alvos.py, que ficam perto do preço. Ele mira linhas desenhadas mais distantes (Linha Vermelha, Linha Verde Tracejada) e trata os níveis intermediários como suporte no caminho.

### Perguntas para decidir
1. Stop de entrada nova: MA21 (como ele fez hoje) ou MA7? Quando passar para a MA7 (só com lucro?).
2. Alvo: o 1º grupo próximo do alvos.py ou a linha desenhada/fundo que ele usa? Fazer parcial nos intermediários?
3. Quando ele não dá stop/alvo, qual é o padrão: MA21 + próxima linha dele?
4. Rodar um teste no histórico (nossos stops x os dele) antes de virar regra?

# Raicher Strategy 2 — regra das cruzes (descoberta 30/11/2026)

Fonte: indicador "Raicher Strategy 2" (AllanRaicher, TradingView, código fechado) aplicado no gráfico
BTCUSD Bitstamp da conta do Augustus; valores lidos direto dos plots do indicador (1D, 1W e 60m).

## Configuração padrão
- Fonte: close; inclui vela aberta; forecast "flat" (supõe preço parado) ou linreg com 3 velas.
  O "3" que aparece na legenda é o nº de velas da regressão, NÃO uma MA3.
- Médias (SMA): Short 7, Mid 21, Long 77, XLong 231, 2XLong 343, 3XLong 686, 4XLong 1372, 5XLong 2744.
- Plots extras: 3 forecasts por média (Short/Mid/Long) e 5 cruzes.

## Cruzes (cor = par de médias; aparece nos dois sentidos, no valor da média menor)
| Cruz | Cor | Par |
|---|---|---|
| Cross 1 | amarela | MA21 x MA77 |
| Cross 2 | branca | MA77 x MA231 |
| Cross 3 | vermelha | MA686 x MA1372 |
| Cross 4 | verde | MA1372 x MA2744 |
| Cross 5 | laranja | MA686 x MA2744 |

## Conferência
- Amarela/branca no 1D batem com os nossos dados (Bitstamp): branca 29/11/2025 e 21/09/2026; amarela 03/11/2026.
- Verde e laranja: valores do próprio indicador no 60m (laranja 18/11/2026 = MA686 colada na MA2744; verde 27/11/2026 = MA1372 colada na MA2744).
- Vermelha: o post do Raicher de 01/01/2026 ("Cruz Vermelha apareceu ontem", print no 343) bate com
  o cruzamento MA686↓MA1372 no 343 em 31/12/2025 05:43 UTC nos nossos dados.
- Leitura do Raicher: vermelha = 1º sinal de bear; confirma com laranja E verde depois.

Nenhuma regra do método foi alterada; isto é só a descrição do indicador.

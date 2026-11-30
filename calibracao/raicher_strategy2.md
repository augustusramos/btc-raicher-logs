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

## Teste histórico (30/11/2026) — % de vezes que o preço andou no sentido da cruz
```

== 343m (2021-01-01→2026-11-24, horizontes (28, 84, 252) velas)
  base: % de janelas em queda: ['49%', '49%', '46%']
  amarela  bearish n= 77 |  64% ok, med  -0.7% (n=77) |  51% ok, med  -0.1% (n=77) |  47% ok, med  +0.7% (n=75)
  amarela  bullish n= 76 |  55% ok, med  +0.8% (n=76) |  46% ok, med  -0.6% (n=76) |  52% ok, med  +2.3% (n=75)
  branca   bearish n= 28 |  46% ok, med  +0.1% (n=28) |  46% ok, med  +0.3% (n=28) |  44% ok, med  +1.6% (n=27)
  branca   bullish n= 27 |  56% ok, med  +0.9% (n=27) |  48% ok, med  -0.1% (n=27) |  48% ok, med  -2.1% (n=27)
  vermelha bearish n=  3 |   0% ok, med  +5.7% (n=3) |  33% ok, med  +7.3% (n=3) |  67% ok, med -24.7% (n=3)
  vermelha bullish n=  4 |  25% ok, med  -0.6% (n=4) |  50% ok, med  -4.4% (n=4) |  33% ok, med  -4.4% (n=3)
  laranja  bearish n=  1 | 100% ok, med  -4.0% (n=1) |   0% ok, med  +0.8% (n=1) |   0% ok, med  +7.3% (n=1)
  laranja  bullish n=  1 |   0% ok, med  -0.2% (n=1) |   0% ok, med  -3.5% (n=1) |   0% ok, med -14.3% (n=1)
  verde    bearish n=  1 |   0% ok, med  +0.1% (n=1) |   0% ok, med  +3.7% (n=1) | 100% ok, med -20.2% (n=1)
  verde    bullish n=  1 | 100% ok, med  +3.6% (n=1) | 100% ok, med  +3.0% (n=1) | 100% ok, med +30.3% (n=1)

== 686m (2021-01-01→2026-11-24, horizontes (14, 42, 126) velas)
  base: % de janelas em queda: ['49%', '49%', '47%']
  amarela  bearish n= 52 |  42% ok, med  +0.6% (n=52) |  37% ok, med  +1.9% (n=52) |  40% ok, med  +3.7% (n=52)
  amarela  bullish n= 52 |  52% ok, med  +0.0% (n=52) |  56% ok, med  +1.1% (n=52) |  50% ok, med  -0.2% (n=52)
  branca   bearish n= 16 |  62% ok, med  -2.8% (n=16) |  62% ok, med  -2.0% (n=16) |  67% ok, med  -2.7% (n=15)
  branca   bullish n= 15 |  67% ok, med  +1.1% (n=15) |  60% ok, med  +2.6% (n=15) |  47% ok, med  -2.5% (n=15)
  vermelha bearish n=  2 |  50% ok, med  +1.9% (n=2) |   0% ok, med  +4.2% (n=2) |  50% ok, med  -9.8% (n=2)
  vermelha bullish n=  1 |   0% ok, med  -0.5% (n=1) |   0% ok, med  -4.3% (n=1) |   0% ok, med -14.4% (n=1)
  laranja  bearish n=  1 |   0% ok, med  +8.0% (n=1) | 100% ok, med  -1.0% (n=1) |   0% ok, med  +7.5% (n=1)
  laranja  bullish n=  1 | 100% ok, med  +7.7% (n=1) | 100% ok, med  +9.5% (n=1) | 100% ok, med +59.8% (n=1)
  verde    bearish n=  1 | 100% ok, med  -3.0% (n=1) | 100% ok, med -18.5% (n=1) |   -  
  verde    bullish n=  1 |   0% ok, med  -1.1% (n=1) |   0% ok, med  -9.0% (n=1) |   0% ok, med  -9.7% (n=1)

== 1D (2011-08-18→2026-11-29, horizontes (7, 30, 90) velas)
  base: % de janelas em queda: ['45%', '43%', '40%']
  amarela  bearish n= 36 |  58% ok, med  -0.3% (n=36) |  51% ok, med  -2.1% (n=35) |  46% ok, med  +8.1% (n=35)
  amarela  bullish n= 36 |  50% ok, med  +0.1% (n=36) |  58% ok, med  +3.9% (n=36) |  61% ok, med +17.5% (n=36)
  branca   bearish n= 11 |  45% ok, med  +1.3% (n=11) |  27% ok, med  +5.6% (n=11) |  27% ok, med +28.1% (n=11)
  branca   bullish n= 11 |  55% ok, med  +0.4% (n=11) |  55% ok, med  +1.6% (n=11) |  70% ok, med  +9.3% (n=10)
  vermelha bearish n=  1 |   0% ok, med +11.4% (n=1) |   0% ok, med +35.9% (n=1) |   0% ok, med +59.3% (n=1)
  vermelha bullish n=  1 | 100% ok, med  +7.7% (n=1) | 100% ok, med  +8.9% (n=1) | 100% ok, med +68.5% (n=1)
```
Conclusão: amarela e branca não superam o acaso de forma consistente (variam entre ~40% e ~67% e trocam de sinal conforme o timeframe/horizonte). Vermelha/laranja/verde: 1 a 4 casos por timeframe, poucos demais para concluir. Uso aprovado: só narração nos Logs, não decisão.

## Strategy 1 e 3 (conferidos 30/11/2026 no gráfico, todos os plots lidos)
- Raicher Strategy (o 1): a versão atual carregada pelo TradingView é idêntica ao Strategy 2 (mesmos 22 plots e mesmas entradas; a atualização de 11/04/2019 do 1 = publicação do 2).
- Raicher Strategy 3: 13 médias (SMA/EMA/WMA, padrão SMA: 7, 21, 49, 77, 231, 343, 539, 686, 777, 1372, 1617, 2401, 2744) + projeções de cada média. Nenhuma cruz, seta, alerta ou sinal de compra/venda.
- Conclusão: nenhum dos três gera sinal de trade. As entradas/saídas do Raicher e do Dollynho são leitura manual das médias + RSI + Stoch (o que o método já faz).

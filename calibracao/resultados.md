# Resultados dos trades (343m) — nossos e do Dollynho

Resultado = % sobre o preço, sem alavancagem, sem taxas. Entrada/saída no fechamento da vela, salvo indicação.
"est." = estimado (ele não informou o preço, ou houve parciais).
Atualizar SEMPRE que um trade fechar (regra em prompts/modo_dollynho.md).

## Nossos trades (Logs)
| # | Lado | Entrada (data, preço) | Saída (data, preço, motivo) | Resultado | Obs. |
|---|---|---|---|---|---|
| 1 | short | 03/11 19:52, 77.345 | 15/11 02:43, ~62.400 (alvo final Linha Vermelha / MA777 2D) | ~+19,3% (est.) | parciais no caminho (MA777/MA1372 em 12/11); saída exata não registrada |
| 2 | long | 18/11 21:00, 62.976 | 19/11 14:09, 62.389 (stop: fechou ABAIXO da MA7) | −0,93% | |
| — | long | 21/11 14:09, 60.020 | anulado no mesmo fechamento | 0 | Dollynho não entrou (RSI na Região dos Traps + Stoch disparando) |
| 3 | short | 24/11 21:00, 59.743 | 25/11 19:52, 60.101 (stop MA7) | −0,60% | Dollynho tocou o 🎯 Linha Branca em 25/11 14:09 |
| 4 | short | 27/11 14:09, 59.863 | 29/11 14:09, 59.998 (stop MA7) | −0,23% | Dollynho fora; 🎯 1 Linha Laranja 686 tocado em 29/11 |
| 5 | long | 29/11 14:09, ~59.295 (toque na MA7, est.) | 29/11 19:52, 59.250 (stop MA7) | −0,08% | seguindo o Dollynho |
| 6 | long | 30/11 02:43, 60.034 | 30/11 14:09, 58.856 (stop MA7) | −1,96% | gatilho dele (confirmação ACIMA da MA7) |

**Resumo (03/11–30/11):** 6 trades; 1 ganho, 5 perdas. Soma ~+15,5% (est.), quase toda do short de 03/11.
Sem o trade 1: −3,8% em 5 trades. Perda média −0,76%; maior perda −1,96%.

## Trades do Dollynho (343, pelos posts)
| Lado | Entrada | Saída | Resultado | Fonte |
|---|---|---|---|---|
| short | 25/10, EMA7 | 25/10, fechou ACIMA da MA343 | a confirmar | cronologia_trades.md |
| short | 25/10 noite, MA7 (stop MA343) | 28/10, 🎯 MA77 "alvo atingido e posição liquidada" | ganho (valor a confirmar) | cronologia_trades.md |
| short | 03/11 19:52 (686/343) | 15/11, alvo final (Linha Vermelha) | ~+19% (est., igual ao nosso) | posts |
| long | 18/11 | a confirmar (19/11 14:16 "ajustem os stops") | a confirmar | posts |
| short | 24/11 21:00 ("Estamos de volta ao short") | 25/11 14:09 tocou 🎯 Linha Branca; manteve parte | a confirmar | posts |
| long | 26/11, toque na MA7 ~60.056 | 26/11 14:09, 60.515 (RSI < 50) | ~+0,8% (est.) | estado.json |
| long | 29/11 14:09, toque na MA7 ~59.295 | a confirmar (reentrou depois) | a confirmar | posts |
| long | 29/11 19:52→21:00, toque na MA7 ~59.334 | 29/11 21:00, 59.942 (MA21 + RSI 50) | ~+1,0% (est.) | estado.json |

## Leitura honesta até aqui
- Amostra pequena (6 trades nossos). Ainda não dá para dizer se o método é lucrativo.
- Padrão visível: perdas pequenas e frequentes nos stops da MA7, um ganho grande quando o trade segue a tendência maior. Isso é típico de seguir tendência, mas precisa de mais semanas para confirmar.
- Diferença para o Dollynho: ele entra no toque da MA7 e sai cedo na resistência (ganhos pequenos e rápidos); nós entrávamos no fechamento. A regra aprovada em 29/11 aproxima os dois.

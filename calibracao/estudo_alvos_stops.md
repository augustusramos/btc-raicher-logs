# Estudo: por que nossos stops, alvos e planos divergem do Dollynho (01/12/2026)

Base: placar.md (26/11–01/12) + tabela de resultados. Posição (dentro/fora) quase sempre igual; as diferenças estão em stop, alvo e plano.

## 1. Stop de entrada nova — MA21 (dele) x MA7 (nosso)
Retroteste nos nossos trades, com stop = fechamento além da MA21 (MA7 se a MA21 estiver do lado errado), passando para a MA7 com lucro ≥ 0,5%:
| Trade | Real (stop MA7) | Com a regra nova |
|---|---|---|
| long 18/11 21:00 | −0,93% | +0,46% (MA21 acima da entrada: saiu no 1º fechamento abaixo dela) |
| short 24/11 21:00 | −0,60% | −0,60% (igual) |
| short 27/11 14:09 | −0,23% | −0,23% (igual; já era MA21) |
| long 30/11 02:43 | −1,96% | −0,68% |
| short 30/11 19:52 (dele) | ~−1,4% (MA7) | −2,44% (igual ao dele: stop MA21) |
Soma: regra antiga ~−5,1%; regra nova −3,5%. Amostra pequena; o ganho principal é ficar IGUAL a ele.

## 2. Plano do próximo trade
Regra: seguir 686/Diário; resistência forte a até ~2% acima com maiores bearish → plano short nela; senão long no recuo.
Bate em 5 de 6 casos (26/11 21:00 343 e 686; 27/11 08:26; 30/11 08:26; 01/12 08:26). Não bate em 29/11 08:26 (plano long na Linha Branca), que já é coberto pela regra do Bilau.

## 3. Alvos — sem regra nova
- 24/11 short: 🎯 Linha Branca dos dois (igual).
- 30/11 19:52 short: ele 🎯 Linha Verde Tracejada (54,8K), pulando a Linha Branca (57,3K), que era o nível do plano de long dele.
Uma regra "próxima linha desenhada" daria a Branca, errado neste caso. Fica em observação (padroes_em_observacao.md) até ter mais casos.

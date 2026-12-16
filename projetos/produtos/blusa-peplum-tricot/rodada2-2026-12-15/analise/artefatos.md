# Análise de artefatos — rodada 2 da blusa peplum (15/12/2026, 21:27)

5 clipes Veo 3.1 Lite (Flow gratuito, conta nº 2), 720x1280, 24 fps, 8 s. **Todos com primeiro
quadro** gerado no Nano Banana 3, que custou 0 crédito. O primeiro quadro partiu de um packshot sem
corpo, gerado da foto do vendedor. QC feito com as métricas, `detectar_reverso.py`, folhas a
4 quadros/s e revisão em 3 passadas.

> Nas folhas `quadros/*_folha.jpg` o carimbo de tempo começa em 2,0: subtraia 2 s.

## Placar

| Clipe | Críticos | Altos | Janela limpa | Produto | Nota | Piloto (modelo parecido) |
|---|---|---|---|---|---|---|
| 06 toque e elasticidade | 0 | 0 | 0,0–6,8 s | correto | **8/10** | 02 tour: 6/10 |
| 07 escala | 0 | 1 | 0,0–8,0 s (com ressalva) | correto | **6/10** | — |
| 08 peplum em movimento | 0 | 0 | 0,0–8,0 s | correto | **7/10** | — |
| 09 look do dia | 0 | 1 | 0,0–5,6 s | correto | **7/10** | — |
| 10 cabide de presilhas | 0 | 0 | 0,0–8,0 s | correto | **8/10** | 05 janela: 1/10 |

**Artefato crítico de produto: 0 de 5 clipes** (no piloto foram 3 de 5). Média 7,2 (piloto: 4,4).

## Métricas

| Clipe | Matiz médio (ref. −3,7°) | dp matiz | Altura da peça no quadro | Reverso | Áudio |
|---|---|---|---|---|---|
| 06 | −2,8° | 0,25 | 0,46–0,47 | não | −34,6 LUFS |
| 07 | −3,4° | 0,45 | 0,44–0,46 | não | −38,2 LUFS |
| 08 | −3,9° | 0,16 | 0,45–0,47 | não | mudo |
| 09 | −3,5° | 0,15 | 0,43 | não | −41,3 LUFS |
| 10 | −3,9° | 0,33 | 0,41–0,44 | não | mudo |

- **Cor:** dentro de 1° da referência em todos os clipes. No piloto, o desvio chegou a 3,6°.
- **Escala:** a altura da peça ficou estável em todos os clipes; nenhuma blusa esticou.
- **Saltos de correlação:** todos acima de 0,95. No piloto houve 0,81–0,88.

## Catálogo

| ID | Clipe | Tempo (s) | Tipo | Descrição | Gravidade | Detecção |
|---|---|---|---|---|---|---|
| F1 | 06 | 0,0–0,5 | alucinação de detalhe (leve) | sombreado sugere leve curva de busto no topo; sem bojo moldado | baixo | visual |
| F2 | 06 | 6,8–8,0 | ação não pedida | as duas mãos saem do quadro no fim (borrão de saída) | baixo | nitidez z<−3 em 6,9–7,4 |
| F3 | 06 | 1,0–6,5 | ação incompleta | a mão direita belisca e puxa o canelado várias vezes, mas o "esticar 3 cm e soltar" fica pouco visível | baixo | passada A |
| G1 | 07 | 0,7–2,3 | **ação diferente do pedido** | as mãos passam **por cima** da blusa (alisam o busto) em vez de deslizar ao lado dela; a regra "não tocar" foi ignorada. Causa provável: o quadro inicial já tinha as mãos encostadas na peça | alto | passada A/C |
| G2 | 07 | 7,0–8,0 | ação não pedida | as mãos saem do quadro no fim | baixo | visual |
| H1 | 08 | 1,0–1,8 | pegada solta | a mão esquerda levanta os dedos da borda e volta (a pegada "fixa" não ficou fixa) | baixo | passada C |
| H2 | 08 | 6,5–7,0 | repetição | a barra é erguida uma segunda vez; o peplum assenta mais aberto à direita | baixo | diff z=6 em 6,7 |
| J1 | 09 | 2,0–4,8 | ação diferente do pedido | as argolas são pousadas **sobre o peplum**, não no lençol ao lado da borda | médio | passada A |
| J2 | 09 | 5,7–6,1 | **salto da mão** | a mão direita "pula" da blusa para a calça em ~0,25 s | alto | diff z até 8,7; corr z −28 |
| J3 | 09 | 6,5–8,0 | deformação de objeto secundário | a calça dobrada muda de forma (gira e mostra o bolso) sem ação que explique | médio | visual (passada B) |
| K1 | 10 | 1,0–1,8 | ação extra | a mão direita toca o corpo da blusa antes de empurrar o peplum | baixo | visual |
| K2 | 10 | 6,5–7,0 | ação não pedida | a mão esquerda solta o gancho e sai; a blusa continua presa e estável (coerente) | baixo | visual |

**Contagem de mãos:** no máximo 2 em todos os quadros dos 5 clipes. **Não houve** mão extra,
reverso, objeto atravessado, recipiente fechado nem troca de identidade.

## Comparação com o piloto

| Falha do piloto | Rodada 2 | O que resolveu |
|---|---|---|
| troca de identidade (ombros, gola, bojo) | 0 ocorrências | primeiro quadro a partir de packshot sem corpo + invariantes |
| blusa esticando (vira vestido) | 0 | peça sempre apoiada ou presa; escala no prompt |
| mão extra | 0 | papel de cada mão + "exactly two hands" |
| reverso | 0 | nenhuma ação de virar |
| objetos atravessados (saco, papel, laço) | 0 | cenas sem obstáculos |
| deriva de cor (laranja, carmim) | 0 (desvio ≤ 1°) | cor nomeada pelo que não é + luz sem contraluz |
| falha de áudio | 2 de 5 mudos, 3 de 5 baixos (−35 a −41 LUFS) | segue sem solução: foley na montagem |

## Problemas que sobraram e ajustes

1. **O quadro inicial manda mais que o texto.** No 07 o quadro já tinha as mãos encostadas na
   blusa, e o vídeo seguiu o quadro, não o "não tocar" do prompt. Ajuste: o QC do quadro inicial
   deve conferir a **pose de partida** contra a ação pedida, não só produto, mãos e cor.
2. **Objeto secundário sem invariantes deforma** (calça do 09). Ajuste: objeto de apoio entra com
   uma linha de invariante ("the folded jeans stay exactly as they are") ou sai da cena.
3. **Mãos saindo no fim do clipe** (06, 07, 10) acontece sem ser pedido. É inofensivo, mas para
   emendar clipes peça "hands stay in frame until the end".
4. **Ação pequena pede ênfase.** O "esticar 3 cm" do 06 ficou tímido. Para gesto de detalhe,
   descreva o resultado visível ("the ribs visibly open, showing the gaps between them").
5. **Áudio:** continua sem solução no Flow gratuito. Normalizar para −14 LUFS ou fazer o foley na
   montagem.

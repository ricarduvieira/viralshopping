# Análise de artefatos — rodada 1 do fone (15/12/2026, 23:35)

5 clipes Veo 3.1 Lite (Flow gratuito, conta nº 3), 720x1280, 8 s.

**Pipeline:**
- Primeiro quadro gerado no Nano Banana 3 a partir de um packshot sem mãos, feito com as fotos do vendedor.
- QC com as métricas, `detectar_reverso.py`, folhas a 4 quadros/s, faixas ampliadas do início, meio e fim (`quadros/*_fim.jpg`, `*_meio.jpg`) e volume por segundo.

> Nas folhas `quadros/*_folha.jpg` o carimbo de tempo começa em 2,0: subtraia 2 s.

## Placar

| Clipe | Críticos | Altos | Janela limpa | Produto | Nota |
|---|---|---|---|---|---|
| 11 almofada | 0 | 0 | 0,0–6,8 s | correto | **7/10** |
| 12 ajuste da haste | 0 | 1 | 0,0–6,5 s (ação não lida) | correto | **6/10** |
| 13 metrô | 0 | 2 | 0,0–4,5 s | correto | **5/10** |
| 14 home office | 0 | 0 | 0,0–8,0 s | correto | **8/10** |
| 15 presente de Natal | 0 | 0 | 0,0–8,0 s | correto | **8/10** |

**Artefato crítico de produto: 0 de 5.** Média 6,8.

## Métricas

| Clipe | Matiz médio | dp matiz | Área do produto | Reverso | Áudio |
|---|---|---|---|---|---|
| 11 | 11,6° | 1,00 | 0,1–0,7% | não | −42,8 LUFS |
| 12 | 9,7° | 0,84 | 0,1–1,7% | não | mudo (regerado sem áudio) |
| 13 | 12,7° | 0,27 | 0,0–0,6% | alerta (ver M1) | −15,7 LUFS |
| 14 | 8,9° | 0,30 | 0,7–1,4% | não | mudo (regerado sem áudio) |
| 15 | 6,5° | 1,86 | 1,2–4,0% | não | −43,1 LUFS |

- Produto preto fosco: a máscara de saturação pega pouco do fone, então matiz e área servem mais de sinal de estabilidade que de cor absoluta.
- Nenhum salto de área maior que 15% por quadro.
- **Quedas de correlação.** Em 11, 12 e 14 coincidem com a movimentação das mãos, não com troca de objeto (conferido nas folhas). Em 13 vêm do fone saindo e voltando ao quadro.

## Catálogo

| ID | Clipe | Tempo (s) | Tipo | Descrição | Gravidade | Detecção |
|---|---|---|---|---|---|---|
| A1 | 11 | 6,8–8,0 | ação não pedida | as duas mãos saem rápido do quadro, com borrão de movimento; o pedido era "rest beside it" | médio | visual (`_fim`) |
| B1 | 12 | 0,8–3,3 | ação diferente do pedido | a mão gira a concha em vez de deslizá-la pela haste; a extensão nunca aparece | alto | visual (`_meio`) |
| B2 | 12 | 6,8–8,0 | ação não pedida | as duas mãos saem do quadro; uma ponta de dedo fica cortada na borda direita | médio | visual (`_fim`) |
| M1 | 13 | 4,5–5,0 | ação diferente do pedido | o fone sai por cima, volta descendo em direção à câmera e sai pela borda de baixo; `detectar_reverso` acusou movimento espelhado (pivô 1,6 s) | alto | métrica + visual |
| M2 | 13 | 0–8 | áudio não segue o roteiro | o ruído do metrô não abafa quando o fone sai; o nível fica plano entre −17,6 e −18,7 dB | alto | volume por segundo |
| H1 | 14 | — | — | sem artefatos; notebook, caneca e mão de apoio estáveis | — | — |
| N1 | 15 | — | — | sem artefatos; caixa, tampa e fita no lugar, forro estável | — | — |

## Aprendizados desta rodada

1. **A falha de geração no Flow gratuito parece vir do áudio, não da marca no prompt.**
   - Um dos blocos que falharam mostrava "Falha ao gerar áudio".
   - 12 e 14 falharam duas vezes com o áudio ligado e geraram ao primeiro pedido com "Retornar vídeos sem áudio".
   - Quando um vídeo falha, a regra é repetir uma vez com o áudio desligado.
2. **Ajuste pequeno de produto (deslizar a haste) não sai no Lite.**
   - O modelo troca por um gesto parecido (girar a concha).
   - Mostrar regulagem pede um quadro final ("Fim") com a haste já estendida, ou um plano mais fechado só da haste.
3. **Mudança de áudio como gancho (metrô abafando) não funcionou.**
   - O Veo gerou um ruído constante.
   - Esse efeito deve ser feito na edição: um filtro passa-baixa no corte, e não pedido no prompt.
4. **"Sair pela borda de cima" virou ida e volta.**
   - Para o gesto de pôr o fone, prefira terminar com o fone saindo de quadro e a câmera subindo levemente.
   - Ou corte na edição no ponto em que o fone some (≈4,5 s no clipe 13).
5. **Mãos saindo do quadro no fim (11 e 12) repetem o padrão da blusa.**
   - "Both hands stay in frame until the end" só funcionou quando a mão tinha algo para segurar (14 e 15).
   - Dê às mãos uma pose final com contato: segurar, apoiar.

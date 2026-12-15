# Análise — referência TikTok 7713307009818447124 (blusa vermelha)

Números completos em `metricas.yaml`. O vídeo original, os metadados e os quadros ficam só na
máquina (fora do git): o conteúdo é de terceiros e serve apenas como fonte de parâmetros.

## Em uma frase

Unboxing de roupa em **flat lay** (câmera de cima sobre a cama), com **12 cortes secos em 17 s**:
começa muito rápido no desembalar e vai desacelerando até parar num plano "hero" da peça
estendida, com uma mão alisando o babado.

## Linha do tempo

| Plano | Tempo (s) | Dur. | Enquadr. | O que acontece |
|---|---|---|---|---|
| 1 | 0,00–0,60 | 0,60 | geral, zenital | blusa embalada parada no centro da cama (sem mãos) |
| 2 | 0,60–1,27 | 0,67 | geral, zenital | mão direita entra e toca o pacote |
| 3 | 1,27–2,08 | 0,82 | close, inclinado | pacote erguido em direção à câmera (brilho do plástico) |
| 4 | 2,08–2,52 | 0,43 | close | tecido vermelho através do plástico |
| 5 | 2,52–3,13 | 0,62 | close | blusa saindo do plástico |
| 6 | 3,13–4,80 | 1,67 | médio, zenital | as duas mãos abrem a blusa amassada |
| 7 | 4,80–5,55 | 0,75 | médio, zenital | blusa esticada — **a forma aparece pela 1ª vez** |
| 8 | 5,55–6,33 | 0,78 | médio, zenital | ajustar a barra |
| 9 | 6,33–7,53 | 1,20 | close, zenital | esticar a parte de cima — textura do canelado |
| 10 | 7,53–10,30 | 2,77 | médio, zenital | alisar cintura e babado com a peça inteira no quadro |
| 11 | 10,30–13,97 | 3,67 | close lateral | levantar a ponta do babado (volume, caimento) + seta desenhada |
| 12 | 13,97–17,18 | 3,22 | hero, zenital | peça estendida, mão espalmada alisando até o fim |

**Ritmo:** média de 0,63 s por plano nos primeiros 3,1 s, 1,10 s no meio e 3,22 s no fim.
O corte rápido prende a atenção no começo; os planos longos no fim dão tempo de "desejar" a peça.

## O que funciona (copiar como parâmetro)

1. **Produto visível no quadro 0.** Nada de abertura vazia: o gancho é o próprio pacote + texto.
2. **Ritmo em funil:** cortes de ~0,5 s → ~1 s → ~3 s. Duração média de plano: 1,43 s.
3. **Câmera zenital (flat lay) em 75% dos planos**, a 40–60 cm da cama, na mão, com micro-tremor.
   Os closes inclinados são reservados para o momento tátil (plástico, babado).
4. **Produto ocupando cada vez mais a tela:** ~25% no 1º plano → ~75% no último (a saturação medida
   sobe de 12 para 37 e o brilho cai de 148 para 103 — o vermelho "toma conta").
5. **Paleta de 3 cores:** branco frio (cama) + creme (mangas) + produto saturado. O produto é a única
   cor forte do quadro.
6. **Mãos com identidade:** unhas longas nude, anel fino, manga de tricô creme larga cobrindo até os
   dedos — aconchego/inverno, combinando com a campanha de Natal.
7. **Detalhe-diferencial com tempo próprio:** o babado ganha o plano mais longo (3,67 s) e um
   adesivo de seta apontando para ele.
8. **Fecho com a mão parada no produto**, sem tirar a mão do quadro.

## O que não se aplica ao nosso piloto

- **Áudio:** é música de biblioteca do início ao fim (−16,5 LUFS, muito estável). No piloto usamos
  só foley e ambiente; o equivalente é um foley rico no desembalar (plástico) e mais suave no fim.
- **Texto fixo no centro:** fica por conta da edição/publicação, nunca do Veo.
- **Balanço de branco frio (~7000 K):** combina com Natal/inverno; num vídeo de verão seria quente.

## O que isso muda no nosso método (propostas)

1. **"Gerar longo, cortar curto".** O Veo gera clipes de 4–8 s, mas a referência usa planos de
   0,4–3,7 s. Cada clipe do Veo passa a render **vários planos** na edição: por exemplo, um clipe
   de 8 s do desembalar vira os planos 2–5 (cortes de ~0,6 s). A lista de planos ganha duas
   colunas: *clipe de origem* e *trecho usado (s)*.
2. **Novo eixo de variação "ritmo de montagem":** contemplativo (planos de 4–8 s) · funil (como esta
   referência) · constante rápido (~0,8 s).
3. **Modelo 1 (Unboxing) ganha a variante "ritmada em flat lay"**, com estes números como padrão:
   12 planos/17 s, câmera zenital, funil de ritmo, detalhe-diferencial no plano mais longo.
4. **Bíblia: campo `angulo_camera`** com a opção zenital/flat lay, além do POV a 30–45° atual.
5. **Métrica de controle "produto_area_pct"** por plano, subindo ao longo do vídeo, para revisar os
   clipes gerados.
6. **Ângulo zenital é bom para o Veo:** com câmera de cima o produto fica plano e sem perspectiva,
   o que tende a reduzir deformações. Vale testar primeiro no piloto da blusinha.

## Limites desta análise

- Não ouvi o áudio: volume e silêncios foram medidos; foley e fala não puderam ser confirmados.
- Lente, altura da câmera e temperatura de cor são estimativas a partir da imagem.
- Coincidência dos cortes com a batida da música não foi medida (precisaria de análise de batidas).
- É **uma** referência: os números são um ponto de partida, não uma regra. Analise mais 3–5 vídeos
  de bom desempenho antes de fixar padrões.

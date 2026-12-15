# Análise de artefatos — piloto blusa peplum (15/12/2026)

5 clipes Veo 3.1 Lite (Flow, plano gratuito), 720x1280, 24 fps, 8 s (192 quadros cada).
Método: métricas automáticas em todos os 192 quadros (`.claude/skills/veo-pov-produto/scripts/metricas_artefatos.py`,
CSVs nesta pasta) + inspeção visual a 4 quadros/s (`../quadros/*_folha.jpg`) e em quadros
de detalhe (`../quadros/detalhes.jpg`). Os tempos abaixo são do clipe (0–8 s).

## 1. Placar

| Clipe | Artefatos | Críticos | Usável (janela limpa) | Fidelidade do produto | Nota |
|---|---|---|---|---|---|
| 01 unboxing flat lay | 6 | 0 | 4,0–8,0 s | boa (leve ombro nos cantos) | 7/10 |
| 02 tour de detalhes | 2 | 0 (1 alto) | 0,0–8,0 s | **bojo inventado** | 6/10 |
| 03 presente Natal | 8 | 2 | 0,0–0,7 s | laço não desfeito, papel atravessado, 3 mãos, blusa errada | 2/10 |
| 04 escolha entre opções | 5 | 2 | 0,0–3,7 s | pegada troca de ponto; errada ao levantar | 3/10 |
| 05 prova na janela | 6 | 1 | nenhuma | errada o clipe todo; **reverso** no meio | 1/10 |

**Taxa de artefato crítico (produto errado): 3 de 5 clipes.** Nenhum clipe saiu 100% limpo.

## 2. Métricas por clipe

Referência de cor (foto do vendedor): matiz −3,7°, saturação 0,89.

| Métrica | 01 | 02 | 03 | 04 | 05 |
|---|---|---|---|---|---|
| Luma média / desvio | 137 / 6,6 | 116 / 6,0 | 94 / 15,7 | 114 / 5,6 | 125 / 13,2 |
| Movimento médio (diff) / pico | 3,7 / 13,5 | 3,2 / 8,5 | 5,3 / 11,9 | 5,6 / 13,1 | 3,7 / 9,9 |
| Nitidez média / mínima | 320 / 275 | 56 / 40 | 105 / 39 | 72 / 40 | 69 / 53 |
| Área do produto (% quadro) | 8–30 | 28–44 | 0–55 | 13–31 | 11–48 |
| Matiz do vermelho (média ± dp) | −2,3 ± 1,5 | −3,1 ± 0,3 | −0,1 ± 3,5 | −3,6 ± 0,6 | −5,0 ± 0,7 |
| Saturação do vermelho | 0,84 | 0,83 | 0,78 | 0,90 | 0,94 |
| Áudio (LUFS integrado / LRA) | −33,9 / 19,7 | −41,7 / 6,7 | mudo | mudo | mudo |

Leitura:
- **Cor é o ponto forte:** desvio de matiz ≤ 1,4° da referência em 4 clipes; o 03 varia por causa
  das luzinhas quentes, e o 05 puxa para carmim (−5,0°, sat 0,94) por causa do contraluz.
- **Saltos de quadro** (correlação com o quadro anterior < 0,92 ou pico de diferença > 5 desvios)
  caem exatamente nos artefatos de forma: 01 em 0,29–0,46 s e 2,13 s; 02 em 6,50–6,63 s;
  04 em 5,46 s; 05 em 0,1–0,4 s e 3,4–3,6 s.
- **Salto de área do produto > 15% em 1 quadro** marca transformação: 01 em 2,46 s; 05 em 3,63 s e 5,1–5,2 s.
- **Áudio** muito baixo para redes (alvo −14 LUFS): os 2 clipes com som precisam de ganho e compressão.

## 3. Catálogo de artefatos

Severidade: **crítico** = produto diferente do vendido · **alto** = quebra a ilusão · **médio** = perceptível · **baixo** = só quadro a quadro.

| ID | Clipe | Tempo | Tipo | Descrição | Sev. | Métrica que acusou |
|---|---|---|---|---|---|---|
| A1 | 01 | 0,0–0,5 | borrão de movimento | saquinho entra rápido do rodapé, borrado | médio | corr 0,81 / diff 13,5 |
| A2 | 01 | 1,8–2,8 | **topologia impossível / etapa pulada** | a blusa está dentro de um saco fechado; o saco é "descascado" por cima como uma tampa e sai inteiro, sem abrir, sem a blusa deslizar para fora; depois fica chapado na cama. O prompt pedia "slide out" (registrado na 1ª revisão só como "película chapada"; o usuário apontou a incoerência) | **crítico** | corr 0,90; área 8,4→10,4 |
| A3 | 01 | 2,0–2,8 | objeto intruso | cabelo/cabeça humana surge na borda inferior e some | alto | visual |
| A4 | 01 | 3,3–4,0 | salto topológico | blusa passa de dobrada para aberta em ~0,25 s | médio | visual |
| A5 | 01 | 3,8–8,0 | deriva de forma | cantos do topo viram "ombros" de regata | médio | visual |
| A6 | 01 | todo | anatomia | antebraços longos demais (~60% da altura do quadro) | baixo | visual |
| B1 | 02 | todo | alucinação de produto | bojo/taças moldadas no busto, inexistentes na peça | **alto** | visual |
| B2 | 02 | 6,5–6,7 | descontinuidade de movimento | o peplum levantado "estala" entre quadros | baixo | corr 0,934 / diff 8,5 |
| C1 | 03 | 5,0–8,0 | **troca de identidade** | blusa vira peça de gola redonda, com ombros e abertura nas costas | **crítico** | visual |
| C2 | 03 | 2,8–6,0 | atributo instável | papel de seda rosa dentro da caixa vira branco | médio | visual |
| C3 | 03 | 5,0–8,0 | suporte inventado | mãos seguram "ombros" que a peça não tem | alto | visual |
| C4 | 03 | 6,5–7,0 | borrão | queda de nitidez ao erguer a peça | baixo | nitidez z<−3 |
| C7 | 03 | 0,75–3,0 | **ação não executada + objeto que some** | o laço nunca é desfeito; a fita que envolvia a caixa some da base quando a tampa sobe (2,5 s) e o laço some da tampa (3,0 s) (achado pelo usuário) | **alto** | visual (estado dos objetos) |
| C8 | 03 | 3,0–4,5 | **etapa pulada / interpenetração** | papel de seda cobre a blusa; as mãos puxam a blusa direto, sem afastar o papel; a blusa atravessa o papel, que reaparece branco por baixo (achado pelo usuário) | **alto** | visual (estado dos objetos) |
| C6 | 03 | 5,3–8,0 | **mão extra** | 3 mãos em cena: duas erguem a blusa e uma terceira segura a caixa embaixo à direita (achado pelo usuário; não visto na 1ª revisão) | **crítico** | visual (contagem de mãos) |
| D1 | 04 | 5,0–8,0 | deformação de escala | blusa erguida estica para quase 2x (vira vestido/tubo) | **crítico** | corr 0,88 em 5,46 |
| D2 | 04 | 5,5–8,0 | troca de identidade | peça erguida ganha gola redonda | crítico | visual |
| D5 | 04 | 3,75–6,25 | **pegada teletransportada** | a mão pega a blusa pela parte de baixo (peplum) e, ao levantar, está segurando pelo ombro, sem soltar e pegar de novo (achado pelo usuário) | **alto** | visual (ponto de contato) |
| D3 | 04 | 7,0–8,0 | câmera não pedida | câmera sobe e revela a cabeceira da cama | baixo | visual |
| D4 | 04 | 6,0–8,0 | atributo instável | barra da blusa rosa ganha debrum enrolado | baixo | visual |
| E1 | 05 | todo | **troca de identidade** | blusa com gola redonda e ombros desde o quadro 0 | **crítico** | visual |
| E2 | 05 | 0,0–0,4 | borrão / zoom | entrada com borrão e "zoom" | médio | corr 0,91 |
| E3 | 05 | 3,4–5,6 | morph + fusão | peça torce em tubo; dedos se fundem ao tecido | alto | área 16→13,6 e 12→16,4 |
| E4 | 05 | todo | anatomia | braços muito longos entrando pelos cantos | médio | visual |
| E6 | 05 | 2,9–5,9 | **reverso (ping-pong)** | a blusa "vira" até 4,4 s e volta pelo mesmo caminho; termina mostrando a mesma frente (achado pelo usuário) | **alto** | espelho no tempo: 3,92↔4,92 s corr 0,805 vs controle 0,095; 2,5 s vs 6,5 s = 0,79 (mesma frente) |
| E5 | 05 | todo | cor | vermelho mais escuro/carmim (−5,0°) | baixo | matiz |

Também houve **3 falhas de áudio em 5 gerações** (Flow: "falha ao gerar áudio"); os refeitos vieram mudos.

## 4. Causas-raiz

1. **Identidade do produto travada só por texto.** O Veo 3.1 Lite **não aceita imagens de referência**
   (só primeiro/último quadro). O agente do Flow recebeu a foto, mas a geração foi texto→vídeo:
   o modelo "imaginou" a blusa a partir da descrição. É a causa principal de C1, D2 e E1.
2. **Viés de "blusa = peça com ombros".** Quando a peça é erguida no ar, o modelo precisa de um
   apoio físico e inventa ombros e gola (C1, C3, D2, E1). Deitada, ele acerta (01, 02). O prompt
   "segurar pela borda do decote" pede algo fisicamente estranho para um tomara que caia.
3. **A referência mostra a peça vestida numa modelo.** O busto moldado do corpo vira "bojo" (B1).
4. **Ações demais por clipe + materiais difíceis.** Saco transparente, papel de seda e desdobrar
   no mesmo clipe geram interpenetração e saltos (A2, A3, A4, C2).
5. **Entrada em movimento.** Mãos e objetos que entram já no 1º segundo geram borrão (A1, E2).
6. **Mais tarefas do que mãos.** O prompt do 03 pedia erguer a blusa e, ao mesmo tempo, a caixa
   precisava ficar firme: o modelo resolveu com uma terceira mão (C6). Toda ação tem que caber em
   duas mãos, e o prompt deve dizer o que cada mão faz.
7. **Revisão centrada no produto, não na ação.** A 1ª revisão olhou forma e cor da blusa e deixou
   passar 5 erros achados pelo usuário: mão extra (C6), reverso (E6), laço não desfeito (C7), papel
   atravessado (C8) e pegada que troca de ponto (D5). Nenhum deles aparece em métrica de pixel.
   A revisão agora tem 3 passadas obrigatórias: ações do roteiro, linha do tempo de cada objeto e
   pontos de contato das mãos (ver `references/artefatos.md` da skill).
9. **Cena com obstáculos em cadeia.** Fita ao redor da caixa, tampa e papel por cima da peça pedem
   3 mudanças de estado em sequência num clipe de 8 s; o modelo pula etapas (C7, C8).
8. **Enquadramento POV sem limite de braço.** Sem "forearms only / close camera", o modelo
   estica os braços para alcançar o centro (A6, E4).

## Referências mínimas (revisão pós-piloto)

Frente, costas e escala. O vendedor só tem frente vestida (v01–v11) e medidas na v04/v10
(largura 31 cm, comprimento 44 cm, tamanho único). Costas, pelas avaliações (só análise): a08/a09
mostram o verso vestido igual à frente — tubo de tricô canelado sem fecho, sem alça, peplum de
godês em toda a volta; etiqueta interna (a16). Logo, verso = frente sem etiqueta visível.

# Gramática de cinema para vídeo de produto em POV (9:16)

Por que isso importa: em POV o espectador "é" a pessoa que segura o produto. Qualquer quebra
(mão que muda, câmera que pula, luz que troca de lado) quebra essa ilusão e o vídeo passa a parecer
IA. As regras abaixo existem para proteger a sensação de "sou eu usando isto".

## 1. Estrutura narrativa (Reels/TikTok)

O público decide em ~1,5 s se continua. Estrutura padrão para 16–24 s (2–3 clipes de 8 s):

| Bloco | Tempo | Função | Plano típico |
|---|---|---|---|
| Gancho | 0–2 s | movimento ou revelação imediata, nada de abertura lenta | mão entra no quadro já pegando o produto |
| Revelação | 2–6 s | mostrar o produto inteiro, rótulo legível | produto já de frente para a câmera, foco no rótulo (não girar: risco ALTO) |
| Demonstração | 6–16 s | o produto *fazendo* o que promete | abrir, aplicar, encaixar, ligar |
| Detalhe | 16–20 s | textura, material, acabamento | macro: gota, tecido, botão |
| Fecho | 20–24 s | resultado + pausa para o texto/CTA de edição | produto pousado em posição "hero", mãos saem |

Variações aceitas: **antes/depois** (problema → produto → resultado), **unboxing** (caixa fechada →
abertura → produto), **tutorial em passos** (1, 2, 3). Escolha uma por vídeo.

Deixe ~0,5–1 s "limpo" no fim de cada vídeo para o editor colocar texto ou logo — o Veo não deve
gerar texto na tela (sai deformado).

## 2. Câmera em primeira pessoa

- **Altura e ângulo:** olhos olhando para baixo, 30–45° sobre a bancada. Manter o mesmo ângulo em
  todos os planos, salvo um plano de detalhe deliberado.
- **Lente:** 24–28 mm equivalente para planos gerais (é o que um celular faz e o que o olho
  humano aceita como "meu"). Para detalhe, descreva "close-up macro", não troque para teleobjetiva.
- **Movimento:** micro-tremor de mão, nunca travelling de grua ou drone. Movimentos de câmera
  permitidos: leve aproximação (push-in) ao inclinar a cabeça, leve acompanhamento da mão.
- **Uma ação por clipe:** 8 s cabem em uma ação clara (pegar, abrir, aplicar). Duas ações no mesmo
  prompt aumentam muito a chance de mãos deformadas.
- **Sem cortes dentro do clipe:** os cortes acontecem na edição, entre clipes. Peça "single
  continuous shot".

## 3. Mãos

- Defina **mão dominante** (faz a ação) e **mão de apoio** (segura/estabiliza) e não troque.
- Descreva a **pegada**: "pinched between thumb and index finger", "resting in the open left palm".
  Pegadas vagas geram dedos atravessando o produto.
- Evite mãos se cruzando ou dedos entrelaçados — são o pior caso para o modelo.
- Mantenha as mãos parcialmente no quadro com os pulsos/mangas visíveis: isso ancora a perspectiva
  de primeira pessoa.

## 4. Continuidade entre clipes

- **Corte no movimento (match on action):** termine o clipe N no meio de um gesto e comece o N+1
  continuando o mesmo gesto. O olho acompanha o movimento e não percebe a costura.
- **Quadro-ponte:** use o último quadro do clipe N como imagem inicial do clipe N+1 (image-to-video
  / first frame). É a forma mais forte de continuidade disponível.
- **Direção de tela:** se o produto sai pela direita, entra pela esquerda no plano seguinte (ou
  vice-versa) — nunca inverta sem motivo. A luz também mantém o lado (ver bíblia).
- **Regra dos 30°:** entre dois planos seguidos do mesmo assunto, mude o enquadramento de forma
  clara (geral → detalhe) ou mantenha idêntico (quadro-ponte). Mudanças pequenas parecem erro.
- **Estado do objeto:** sempre declare no prompt o estado de entrada (tampa aberta? líquido no
  conta-gotas?). Veja "estado de continuidade" na bíblia.

## 5. Cenografia (set dressing)

- Menos é mais em 9:16: a tela é estreita, 1–2 objetos de apoio no máximo.
- Objetos de apoio têm posição fixa e lado fixo (registrados na bíblia).
- Paleta do cenário conversa com o produto (cor análoga ou neutra); o produto é o ponto de maior
  contraste do quadro.
- Zona segura do 9:16: mantenha o produto no terço central vertical; o topo (~15%) e a base
  (~20%) ficam cobertos pela interface do Reels/TikTok.

## 6. Luz

- Uma direção de luz principal por vídeo, escrita na bíblia, repetida em todo prompt.
- Reflexos em vidro/metal: peça "soft diffused reflections" para evitar estourar o rótulo.
- Não misture temperaturas (janela fria + abajur quente) a menos que seja intencional e fixo.

## 7. Som (estratégia híbrida)

> **Piloto (decisão de 15/12/2026):** só a camada de foley e ambiente, gerada pelo Veo.
> Trilha e narração ficam para depois. Em todo prompt do piloto: `generate_audio: true` e
> AUDIO = foley das ações + ambiente do lugar + "no music, no speech, no voiceover".
> As exceções abaixo que dependem de música (modelo 5 sem áudio, música abafada no fone)
> não valem no piloto — veja as alternativas em `modelos-apresentacao.md`.

O áudio do Veo é forte no que está **sincronizado com a imagem** (o clique quando o dedo aperta, o
tecido quando a mão alisa) e fraco no que precisa ser **igual entre clipes** (música e voz mudam a
cada geração). Por isso o som é dividido em camadas:

| Camada | Quem gera | Por quê |
|---|---|---|
| Foley e ambiente | Veo (`generate_audio: true`) | sincronia perfeita com as mãos, difícil de refazer à mão |
| Trilha musical | Lyria (`mcp-lyria-go`) ou música do próprio Reels/TikTok | uma trilha contínua por cima de todos os clipes |
| Narração (se houver) | Chirp 3 (`mcp-chirp3-go`) ou gravação real | mesma voz do começo ao fim |
| Mixagem | `mcp-avtool-go` / ffmpeg | baixa o foley sob a música, junta tudo |

No prompt do Veo: peça só foley e ambiente, e escreva "no music, no speech, no voiceover".
Exceções: o modelo 5 (tour de detalhes) pode gerar sem áudio, porque tudo é cortado no ritmo da
trilha; o "colocar o fone" pode ter a música abafada gerada no próprio clipe, como efeito.

Para usar um áudio em alta (trend), publique com a música escolhida no próprio aplicativo: ela
vem licenciada para a plataforma, e o foley do Veo fica por baixo.

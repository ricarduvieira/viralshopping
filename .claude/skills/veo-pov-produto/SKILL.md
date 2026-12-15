---
name: veo-pov-produto
description: Planeja vídeos de apresentação de produto em primeira pessoa (POV, mãos mostrando o produto) para gerar com o Google Veo no formato vertical 9:16 (Reels/TikTok), com bíblia de continuidade, lista de planos e prompts prontos por clipe. Use sempre que o usuário quiser criar, roteirizar ou escrever prompts de vídeo de produto com Veo, vídeo UGC/POV com mãos, unboxing, vídeo de fone, roupa, cosmético ou qualquer produto para Reels/TikTok gerado por IA, ou quando falar de continuidade entre clipes do Veo — mesmo que não diga "skill" ou "POV".
---

# Vídeo de produto em POV com Veo

Este skill transforma um briefing de produto em um pacote de produção para o Veo: uma bíblia de
continuidade, uma lista de planos e um prompt pronto para cada clipe. O objetivo é que vários
clipes de ~8 s, gerados separadamente, pareçam **um único vídeo filmado por uma pessoa real**
segurando o produto.

O motivo de todo o método: o Veo não tem memória entre gerações. Continuidade só existe se for
planejada fora dele — por texto idêntico, imagens de referência e quadros-ponte.

## Arquivos de referência (leia conforme a etapa)

- `references/modelos-apresentacao.md` — os 7 modelos de apresentação, eixos de variação e histórico. Leia na etapa 1.
- `references/biblia-continuidade.md` — modelo da bíblia e do estado de continuidade. Leia na etapa 2.
- `references/categorias.md` — regras por tipo de produto (fones, roupas, cosméticos…). Leia na etapa 1.
- `references/gramatica-pov.md` — estrutura narrativa, câmera, mãos, cortes, cenografia, luz, som. Leia na etapa 3.
- `references/veo-prompt.md` — recursos do Veo, estrutura fixa do prompt e checklist de revisão. Leia na etapa 4.
- `projetos/*/` na raiz do repositório — pacotes já aprovados (ex.: fone de ouvido, blusa). Quando
  existirem, use-os como padrão de qualidade e formato.

## Fluxo

### 1. Briefing e escolha do modelo
Colete (pergunte só o que faltar; proponha padrões para o resto):
- produto: nome, material, cores, tamanho, detalhes que não podem mudar, imagens de referência
- categoria (leia a seção dela em `categorias.md`)
- objetivo do vídeo e público

Depois, **o usuário escolhe o modelo de apresentação**. Mostre o menu de
`modelos-apresentacao.md` (7 modelos, uma linha cada) e, abaixo, a sua sugestão de 1–2 modelos
que melhor servem ao objetivo e por quê. O mesmo produto pode e deve ganhar vídeos em modelos
diferentes — é isso que evita vídeos iguais com só o produto trocado. O modelo define estrutura,
número e duração dos clipes, câmera, ritmo, som e cenário; não force a estrutura padrão de 24 s
quando o modelo pede outra.

Em seguida, leia `projetos/<produto>/historico.md` (se existir) e proponha valores para os
**eixos de variação** (cenário, luz, mãos, paleta, gancho, ritmo) que ainda não foram usados com
esse produto. O usuário pode ajustar.

### 2. Bíblia de continuidade
Preencha o modelo de `biblia-continuidade.md`. Blocos em inglês, concretos e sem contradição
entre si. Mostre a bíblia ao usuário e peça aprovação antes de seguir: depois de congelada, mudar
a bíblia obriga a refazer clipes.

### 3. Lista de planos
Monte uma tabela com, para cada clipe: número, bloco narrativo (gancho/revelação/…), tipo de plano,
ação única, estado de entrada, estado de saída, técnica de ligação com o anterior (quadro-ponte,
corte no movimento, corte seco para detalhe) e áudio. Verifique que o estado de saída de cada
plano é o estado de entrada do seguinte.

### 4. Prompts
Para cada clipe, um prompt na estrutura fixa de `veo-prompt.md`, com os blocos da bíblia colados
literalmente e o bloco EVITAR no fim como `Avoid: ...`. Para cada clipe indique também a
ferramenta do MCP e os argumentos (modelo, `aspect_ratio: "9:16"`, `duration`, `seed`, imagens
gs://), escolhendo a ferramenta pela tabela "Estratégia de continuidade por clipe".

### 5. Geração (se o MCP `veo` estiver conectado)
Só gere depois que o usuário aprovar bíblia, lista de planos e prompts — cada clipe custa dinheiro.
Gere clipe a clipe, em ordem, porque o clipe N+1 depende do último quadro do N:
1. envie fotos de referência e quadros-ponte ao bucket (`gcloud storage cp`)
2. chame a ferramenta do clipe com `output_directory` = `projetos/<projeto>/clipes/`
   e `output_filename` = `clipe01`, `clipe02`…
3. passe o checklist de revisão; se reprovar, ajuste só STATE/ACTION e regere com o mesmo seed
4. extraia o último quadro (ffmpeg) para o próximo clipe

Sem o MCP, entregue o pacote para o usuário colar no Flow.

### 6. Montagem e histórico
Junte os clipes na ordem (ffmpeg concat), deixe ~1 s limpo no final para texto/CTA e coloque uma
trilha única na edição. Por fim, acrescente a linha do vídeo em `projetos/<produto>/historico.md`.

## Formato de saída

Gere um arquivo Markdown por vídeo em `projetos/<produto>/<data>-<modelo>/roteiro.md`:

```
# <Produto> — <nome do modelo> — vídeo POV 9:16 (<duração> s)
## Briefing (resumo)
## Modelo e variação          ← modelo escolhido + valor de cada eixo de variação
## Bíblia de continuidade (v1)      ← bloco yaml
## Lista de planos                  ← tabela
## Prompts por clipe                ← um subtítulo por clipe: ferramenta MCP, argumentos, imagens, prompt
## Montagem
## Checklist de revisão
```

Explique ao usuário, em português, as escolhas criativas principais (por que esse gancho, como a
continuidade foi resolvida). Os prompts ficam em inglês porque o Veo segue inglês com mais fidelidade.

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
- `references/artefatos.md` — taxonomia de artefatos, regras de prevenção, QC com métricas e
  correção. Leia nas etapas 3 (escolha de ações), 4 (invariantes e Avoid) e 5 (QC de cada clipe).
- `references/locacao.md` — modelo "mãos POV em locação" (produto em ponto turístico ou lugar
  marcante, ex.: Avenida Paulista, metrô). Leia quando o pedido vier com um **local**. As fichas
  dos locais ficam em `projetos/referencias/locais/`.
- `projetos/*/` na raiz do repositório — pacotes já aprovados (ex.: fone de ouvido, blusa). Quando
  existirem, use-os como padrão de qualidade e formato.

## Fluxo

### 1. Briefing e escolha do modelo
Se o pedido for **link do produto + local** ("[link] — Avenida Paulista, 1 vídeo"), use o modelo
de locação (`references/locacao.md`): ele reaproveita este fluxo e acrescenta a ficha do local.
Colete (pergunte só o que faltar; proponha padrões para o resto):
- produto: nome, material, cores, tamanho, detalhes que não podem mudar, imagens de referência
- categoria (leia a seção dela em `categorias.md`)
- objetivo do vídeo e público

**Referências mínimas do produto (bloqueia a geração se faltar):**
1. **frente** — identidade da peça, de preferência sem corpo (packshot/flat lay);
2. **costas** — sem ela o modelo inventa o verso ou "vira" a peça e volta (reverso);
3. **escala em perspectiva** — a peça junto de algo de tamanho conhecido (mãos, cama, mesa) e as
   medidas reais no prompt ("44 cm long, about two and a half adult hands"); sem escala a peça
   erguida estica e vira outra coisa.

Fotos do vendedor e do comprador são só fonte: as do comprador nunca vão para o Veo/Flow. Se o
vendedor não tiver costas ou escala, gere no Nano Banana com base no que as fotos mostram e peça
aprovação; se nenhuma foto mostrar o verso, não mostre o verso nos vídeos.

Depois, **o usuário escolhe o modelo de apresentação**. Mostre o menu de
`modelos-apresentacao.md` (7 modelos, uma linha cada) e, abaixo, a sua sugestão de 1–2 modelos
que melhor servem ao objetivo e por quê. O mesmo produto pode e deve ganhar vídeos em modelos
diferentes — é isso que evita vídeos iguais com só o produto trocado. O modelo define estrutura,
número e duração dos clipes, câmera, ritmo, som e cenário; não force a estrutura padrão de 24 s
quando o modelo pede outra.

Se o pedido exigir uma ação de risco ALTO (girar o produto, mecanismo pequeno, tirar da cena…,
ver `artefatos.md` §2b), avise já no briefing, proponha a substituição e só siga com o original se
o usuário confirmar.

Em seguida, leia `projetos/<produto>/historico.md` (se existir) e proponha valores para os
**eixos de variação** (cenário, luz, mãos, paleta, gancho, ritmo) que ainda não foram usados com
esse produto. O usuário pode ajustar.

### 2. Bíblia de continuidade
Preencha o modelo de `biblia-continuidade.md`. Blocos em inglês, concretos e sem contradição
entre si. Mostre a bíblia ao usuário e peça aprovação antes de seguir: depois de congelada, mudar
a bíblia obriga a refazer clipes.

### 3. Lista de planos
Monte uma tabela com, para cada clipe: número, bloco narrativo (gancho/revelação/…), tipo de plano,
ação única, **risco da ação** (ALTO/MÉDIO/BAIXO, `artefatos.md` §2b), **substituição aplicada**
(se havia ação ALTO), estado de entrada, estado de saída, técnica de ligação com o anterior
(quadro-ponte, corte no movimento, corte seco para detalhe) e áudio. Nenhum plano ALTO vai para
geração e há no máximo 1 MÉDIO por rodada. Verifique que o estado de saída de cada plano é o
estado de entrada do seguinte.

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
3. rode o QC de `artefatos.md` (métricas + folha de contato + checklist); registre os artefatos;
   se houver crítico de produto, regere com primeiro quadro/referência; senão marque a janela limpa
   ou ajuste só STATE/ACTION e regere com o mesmo seed
4. extraia o último quadro (ffmpeg) para o próximo clipe

Sem o MCP, gere pelo Flow (navegador). No plano gratuito só há o Veo 3.1 Lite, que **não usa
imagens de referência**: gere antes o primeiro quadro no Nano Banana (produto exato + mãos +
cenário) e use-o como "Início" do vídeo — texto sozinho troca a identidade do produto.
Gere **2 a 3 versões** de cada quadro inicial (x2/x3 no Nano Banana custa 0 crédito), aplique o
QC e escolha a melhor; só o vídeo gasta crédito.
Se um vídeo falhar duas vezes ("Não foi possível gerar o vídeo"), ligue "Retornar vídeos sem
áudio" nas configurações do projeto e repita — a falha costuma vir da geração de áudio (ver regra
12 em `references/artefatos.md`).

### 6. Montagem, publicação e histórico
Junte os clipes na ordem (ffmpeg concat), deixe ~1 s limpo no final para texto/CTA e coloque uma
trilha única na edição. Por fim, acrescente a linha do vídeo em `projetos/<produto>/historico.md`.

O QC do Claude (métricas, folhas, 3 passadas) é **triagem**: ele não assiste ao vídeo em movimento.
Entregue os vídeos com a nota da triagem; a aprovação para **publicar** é do usuário, assistindo no
celular, em tela cheia, na velocidade normal. Ao publicar no TikTok, ative o rótulo de conteúdo
gerado por IA (o Veo também grava a marca d'água invisível SynthID). "Parecer real" é meta de
qualidade, não de esconder a origem.

## Formato de saída

Gere um arquivo Markdown por vídeo em `projetos/<produto>/<data>-<modelo>/roteiro.md`:

```
# <Produto> — <nome do modelo> — vídeo POV 9:16 (<duração> s)
## Briefing (resumo)
## Modelo e variação          ← modelo escolhido + valor de cada eixo de variação
## Bíblia de continuidade (v1)      ← bloco yaml
## Lista de planos                  ← tabela, com risco e substituição por plano
## Prompts por clipe                ← um subtítulo por clipe: ferramenta MCP, argumentos, imagens, prompt
## Montagem
## Checklist de revisão
## Resultados                       ← por vídeo: tentativas, falhas, defeitos (taxonomia de
                                       artefatos.md), nota da triagem e status
                                       (gerado | reprovado: <defeito> | aprovado pelo usuário)
```

Explique ao usuário, em português, as escolhas criativas principais (por que esse gancho, como a
continuidade foi resolvida). Os prompts ficam em inglês porque o Veo segue inglês com mais fidelidade.

# Bíblia de continuidade

A bíblia é a "fonte da verdade" visual de um vídeo. O Veo não lembra de um clipe para o outro:
cada geração começa do zero. Tudo que precisa ser igual entre os planos tem de estar escrito aqui
e ser colado **literalmente igual** em todos os prompts. Pequenas variações de redação ("mão
feminina" vs. "mão de mulher") já bastam para o modelo mudar o tom de pele, as unhas ou o produto.

## Regras de redação dos blocos

- Escreva cada bloco em **inglês** (o Veo segue prompts em inglês com mais fidelidade) e mantenha
  a tradução em português só como comentário, para o time.
- Use descrições **concretas e mensuráveis**: "short almond-shaped nails, nude beige polish" em vez
  de "unhas bonitas". Cor com nome comum + tom ("matte sage green"), não código hex.
- Um bloco não pode contradizer outro (ex.: luz "warm golden hour" e "cool overcast").
- Depois de aprovada, a bíblia é congelada. Qualquer mudança gera uma nova versão (v2) e os planos
  já gerados com a v1 ficam marcados para refazer.

## Modelo (copie para `biblia.yaml` do projeto)

```yaml
projeto: "<nome do vídeo>"
versao: v1
formato:
  aspecto: "9:16"
  duracao_total_s: 24          # múltiplo da duração do clipe (8 s)
  modelo_rascunho: "veo-3.1-fast-generate-preview"
  modelo_final: "veo-3.1-generate-preview"   # preview = aceita imagens de referência

maos:                          # HANDS block
  pt: "Mãos femininas, pele morena clara, unhas curtas amendoadas nude, sem anéis, manga de tricô creme"
  en: >-
    Two adult female hands, light tan skin with natural texture, short almond-shaped nails
    with nude beige polish, no rings or jewelry, cream knit sweater cuffs visible at the wrists.
  mao_dominante: direita        # quem executa a ação
  mao_apoio: esquerda           # quem segura / estabiliza

produto:                       # PRODUCT block
  pt: "Frasco de sérum 30 ml, vidro âmbar, conta-gotas preto, rótulo branco fosco com logo 'LUMA'"
  en: >-
    A 30 ml amber glass dropper bottle with a matte black rubber dropper cap and a matte white
    label printed with the word "LUMA" in thin black sans-serif capitals; the bottle is about
    the height of an adult index finger.
  referencias: ["refs/produto_frente.png", "refs/produto_lado.png"]
  escala: "cabe na palma, altura ≈ dedo indicador"
  detalhes_que_nao_podem_mudar:
    - cor do vidro âmbar
    - conta-gotas preto
    - texto do rótulo

cenario:                       # SET block
  pt: "Bancada de mármore branco com veios cinza, fundo de azulejo off-white desfocado, ramo de eucalipto à esquerda"
  en: >-
    A white marble bathroom counter with soft grey veining, an out-of-focus off-white tiled wall
    behind, a small sprig of eucalyptus lying at the left edge of the counter.
  objetos_e_posicoes:
    - "eucalipto: canto esquerdo, sempre visível nos planos abertos"

luz:                           # LIGHT block
  pt: "Luz natural suave de janela vindo da esquerda, manhã, 5600K, sombras suaves"
  en: >-
    Soft natural window light from camera-left, morning daylight around 5600K, gentle soft
    shadows falling to the right, no harsh highlights.

camera:                        # CAMERA block
  pt: "POV primeira pessoa, altura dos olhos de uma pessoa sentada, lente 26 mm, tremor leve de mão"
  en: >-
    First-person POV shot from the viewer's eye level looking down at the hands, as if filmed
    with a smartphone held at the chest, 26mm equivalent wide lens, subtle natural handheld
    micro-movement, shallow depth of field with the product in sharp focus.

cor_e_textura:                 # LOOK block
  en: >-
    Clean, bright, true-to-life colors, gentle contrast, realistic skin texture, natural
    smartphone-quality look, no filters.

audio:                         # AUDIO block
  en: >-
    Quiet room tone with soft natural foley sounds of glass and fingertips; no music,
    no speech, no voiceover.

evitar:                        # NEGATIVE block (o MCP não tem negative prompt: vai no fim do prompt como "Avoid: ...")
  en: >-
    extra fingers, missing fingers, fused fingers, deformed hands, third hand, changing product
    shape or color, misspelled or warped label text, on-screen text, subtitles, watermark,
    camera cuts, scene changes, faces, people in background.
```

## Estado de continuidade entre planos

Além da bíblia fixa, cada plano tem um **estado de entrada** e um **estado de saída**. O estado
de saída do plano N é o estado de entrada do plano N+1. Registre na lista de planos:

| Campo | Exemplo |
|---|---|
| posição do produto | "na mão esquerda, rótulo virado para a câmera" |
| estado do produto | "tampa fechada" / "conta-gotas fora, com líquido" |
| posição das mãos | "mão direita acabou de sair do quadro pela direita" |
| objetos alterados | "uma gota de sérum no dorso da mão esquerda" |
| movimento em curso | "mão direita girando a tampa, meio giro feito" |

Erros clássicos que esse registro evita: tampa que "volta" a estar fechada, produto que troca de
mão, gota que some, eucalipto que muda de lado.

# Modelo "mãos POV em locação" (pontos turísticos e lugares marcantes)

Variação do fluxo padrão: as mesmas mãos em primeira pessoa segurando o produto, mas o fundo é um
lugar real e reconhecível (Avenida Paulista, metrô de SP, Pão de Açúcar…). Tudo o que vale para o
modelo padrão (referências mínimas, packshot, quadro inicial, QC de `artefatos.md`, regras do Flow)
continua valendo. Este arquivo só acrescenta o que muda.

## Entrada

Obrigatório: **link do produto** + **local** (um lugar ou uma lista).
Opcional (com padrão): variante (a da foto principal), quantidade (5), horário/clima (variar),
destaque (o que mais vende na categoria), ocasião (nenhuma), conta e horário (gerar na hora),
fotos próprias do local (sem elas, só texto).

Se o produto já tem pasta em `projetos/produtos/<produto>/`, reaproveite fontes, invariantes,
blocos fixos e packshot da rodada anterior — não colete de novo.

## Ficha do local (biblioteca reutilizável)

Cada local vira `projetos/referencias/locais/<local>.md`. Antes de criar, veja se já existe. A ficha
tem:

- **Marcos visuais** — 3 a 5 elementos concretos que fazem o lugar ser reconhecido de relance
  (forma, cor, material, posição). "Avenida Paulista" sozinho vira uma avenida genérica.
- **Pontos de câmera** — 4 a 6 lugares dentro do local, cada um com o marco que aparece ao fundo.
- **Luz** — horários bons e direção do sol; como fica à noite.
- **Som ambiente** — 2 ou 3 sons simples e constantes.
- **Detalhes fixos** — o que não pode mudar no marco: quantidade, cor, forma e posição (ex.: MASP
  com 4 pilares vermelhos e 2 vigas). Quem conhece o lugar percebe o erro.
- **Evitar** — o que a IA erra ou o que traz risco ali: rostos nítidos, placas e letreiros
  legíveis, marcas de lojas, logos de transporte/empresas.
- **Bloco LOCATION** (inglês, colar literalmente) por ponto de câmera.

Fotos de terceiros do lugar (Google, Pinterest, bancos) servem só para escrever a ficha; nunca vão
para o Nano Banana/Veo. Fotos tiradas pelo próprio usuário podem ir, e deixam o fundo mais fiel.

## Regras de composição

1. **Produto em foco, lugar desfocado mas legível.** Profundidade de campo rasa ("shallow depth of
   field, the background softly blurred but the landmark still clearly recognizable"). O marco
   ocupa o terço superior ou a metade de trás do quadro, sem ser cortado no ponto que o identifica.
2. **Câmera POV em pé, olhando para frente**, mãos na altura do peito, produto no terço inferior/
   central. Não é a câmera de cima para a mesa do modelo padrão — é para o lugar aparecer.
3. **Gente só como borrão distante.** "no people close to the camera, distant pedestrians only as
   soft blurred shapes, no recognizable faces".
4. **Nada de texto legível no fundo.** Placas, letreiros e telões desfocados.
5. **Ação simples e com contato** (regras 8e/8f e risco BAIXO em `artefatos.md` §2b): segurar e
   erguer, aproximar da câmera, apertar a almofada. Nada de girar. As mãos terminam segurando o
   produto.
6. **Fundo parado ou com movimento suave e natural** (carros passando ao longe, árvores ao vento).
   Peça "the background stays the same place for the whole clip" — sem isso o Veo pode trocar o
   cenário no meio.
7. **Som do lugar constante** (trânsito, vozes ao longe, anúncio do metrô); sem música, sem fala
   inteligível. Efeitos de som (abafar, entrar música) só na edição.
8. **Polegares e corpo parados.** Na pegada por fora (cada mão numa ponta do produto), os polegares
   tendem a deslizar para a frente e cobrir o logo; trave-os ("thumbs stay on the rear edge, never
   over the logo"). Em pé, a câmera tende a andar para frente; peça "the person stands still, the
   camera does not move forward" (teste 1, Paulista).
9. **Áudio ligado.** Com "Retornar vídeos sem áudio" desligado, o Flow bloqueia (sem cobrar) os
   vídeos que saírem mudos; em locação o som do lugar ajuda a vender o lugar (teste 1: −24 LUFS,
   o mais alto de todas as rodadas).

## QC adicional

Além do checklist de `artefatos.md`:
- **Quadro inicial:** dá para reconhecer o lugar só olhando? (se não, regere com o marco mais
  visível); os detalhes fixos da ficha estão certos (contagem, cor, forma)? há rosto nítido, texto
  legível ou marca de loja? (se sim, regere).
- **Vídeo:** o fundo continua o mesmo lugar até o fim? o marco deforma (pilares que somem,
  prédio que muda de forma)? alguém se aproxima da câmera?

## Pasta da rodada

`projetos/produtos/<produto>/rodadaN-<data>-locacao-<local>/` com roteiro.md, imagens/, clipes/,
quadros/ e analise/, como nas outras rodadas. Numeração dos vídeos continua a do produto.

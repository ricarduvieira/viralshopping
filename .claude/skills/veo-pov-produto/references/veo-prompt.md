# Prompt e geração no Veo (9:16, POV)

## Ferramentas do MCP oficial (`mcp-veo-go`, genmedia-creative-studio v3.26.x)

Conferido no código-fonte (`veo.go`, `mcp-common/models.go`) em 15/12/2026. Se o servidor for
atualizado, confira de novo com a lista de ferramentas do MCP.

| Ferramenta | Entrada obrigatória | Uso neste método |
|---|---|---|
| `veo_t2v` | `prompt` | gancho/primeiro clipe, quando não há imagem de partida |
| `veo_i2v` | `image_uri` (gs://) | **quadro-ponte**: último quadro do clipe anterior como início |
| `veo_first_last_to_video` | `first_image_uri`, `last_image_uri` (gs://) | forçar início **e** fim do plano (corte no movimento exato) |
| `veo_reference_to_video` / `veo_ingredients_to_video` | `prompt`, `reference_image_uris` (até 3, gs://) | manter produto e mãos fiéis às fotos de referência |
| `veo_extend_video` | `video_uri` (gs://, MP4 1–30 s, 24 fps) | +7 s no mesmo plano, sem corte |

Parâmetros comuns (todas as ferramentas): `model`, `aspect_ratio`, `duration` (4, 6 ou 8),
`num_videos`, `seed`, `generate_audio` (padrão true), `person_generation` (`allow_adult` padrão |
`dont_allow`), `gcs_bucket_uri` (ou variável `GENMEDIA_BUCKET`), `output_directory` (baixa o
vídeo para uma pasta local), `output_filename`. `veo_extend_video` não tem `duration`.

**Não existe** parâmetro de negative prompt nem de resolução neste servidor. O bloco EVITAR da
bíblia vai no fim do próprio prompt como `Avoid: ...`.

**Toda imagem de entrada precisa estar no Cloud Storage** (`gs://...`). Fotos de referência e
quadros-ponte são enviados ao bucket antes de chamar a ferramenta.

### Modelos e o que cada um permite

| Modelo | 9:16 | Início+fim | Referências | Extend |
|---|---|---|---|---|
| `veo-3.1-generate-001` (Veo 3.1) | sim | sim | não | não |
| `veo-3.1-fast-generate-001` (padrão do servidor) | sim | sim | não | não |
| `veo-3.1-generate-preview` | sim | sim | **sim** | não |
| `veo-3.1-fast-generate-preview` | sim | sim | **sim** | não |
| `veo-3.1-lite-generate-001` | sim | sim | não | **sim** |
| `veo-3.0-*` | **não** (só 16:9) | não | não | — |

Consequências práticas:
- **Nunca use Veo 3.0** neste projeto: não gera 9:16.
- Referências de produto exigem um modelo **preview** (pode mudar ou sair do ar sem aviso).
- Extensão de clipe só no **Lite** (qualidade menor). Prefira clipes de 8 s encadeados.
- Rascunhos: modelos `fast` (mais baratos). Versão final: `veo-3.1-generate-001` / `-preview`.

## Estratégia de continuidade por clipe

Cada chamada usa **um** mecanismo de imagem: referências **ou** quadro inicial (ou início+fim),
nunca os dois na mesma chamada. Escolha por clipe:

| Situação do clipe | Ferramenta | Por quê |
|---|---|---|
| Clipe 1 (gancho) | `veo_reference_to_video` com fotos do produto (e das mãos, se houver) | fixa a aparência do produto desde o início |
| Continuação direta do anterior | `veo_i2v` com o último quadro do anterior | continuidade total de posição, luz e mãos |
| Corte no movimento com destino definido | `veo_first_last_to_video` | controla onde o gesto termina |
| Plano de detalhe (macro) após corte seco | `veo_reference_to_video` | o close é onde o produto mais deforma; a referência segura |

Em todos os casos os blocos da bíblia vão no prompt, literalmente iguais.

Fluxo do quadro-ponte (fora do Veo):
1. extrair o último quadro: `ffmpeg -sseof -0.1 -i clipe01.mp4 -frames:v 1 -q:v 2 clipe01_last.png`
2. enviar: `gcloud storage cp clipe01_last.png gs://<bucket>/viralshopping/<projeto>/frames/`
3. chamar `veo_i2v` com esse `image_uri`, `aspect_ratio: "9:16"`.

## Estrutura do prompt (ordem fixa)

Escreva em inglês, em parágrafos curtos, nesta ordem. Os blocos marcados com [BÍBLIA] são
copiados sem nenhuma alteração; só STATE e ACTION mudam de plano para plano.

```
[SHOT]      Single continuous shot, vertical 9:16, 8 seconds. <POV wide / POV close-up / POV macro>.
[CAMERA]    <bloco câmera da bíblia>
[SET]       <bloco cenário da bíblia>
[LIGHT]     <bloco luz da bíblia>
[HANDS]     <bloco mãos da bíblia>
[PRODUCT]   <bloco produto da bíblia>
[STATE]     At the start of the shot: <estado de entrada>.
[ACTION]    <uma ação, verbos no presente, com tempo: "In the first 2 seconds..., then...">.
            By the end of the shot: <estado de saída>.
[LOOK]      <bloco look da bíblia>
[AUDIO]     <bloco áudio da bíblia, ou o áudio específico do plano>
Avoid: <bloco evitar da bíblia>
```

## Boas práticas de redação

- Verbos concretos e lentos: "slowly lifts", "gently presses", "holds still". Evite girar
  ("turns", "rotates", "spins"): é risco ALTO (`artefatos.md` §2b).
  Movimentos rápidos borram as mãos.
- Diga **onde** no quadro: "enters from the bottom-right corner", "centered in the frame".
- Marque o tempo da ação em segundos aproximados.
- Nunca peça texto na tela, legenda ou logo animado — isso vai na edição.
- Texto do produto (logo): cite entre aspas exatamente como é; evite closes em que ele ocupe a tela.

## Revisão de cada clipe gerado (checklist)

Aprovar só se tudo for "sim":

- [ ] Número de dedos correto, sem mão extra, sem dedos fundidos
- [ ] Produto igual à referência (forma, cor, detalhes fixos da bíblia)
- [ ] Mão dominante/apoio corretas
- [ ] Estado de entrada bate com o estado de saída do clipe anterior
- [ ] Luz vindo do lado certo
- [ ] Objetos do cenário no lugar
- [ ] Sem corte, sem texto na tela, sem rosto
- [ ] Áudio sem fala/música indesejada
- [ ] Último quadro utilizável como quadro-ponte (nítido, sem mão borrada)

Se reprovar: anote o motivo, ajuste **só** STATE/ACTION e regere com o mesmo `seed`. Mexer nos
blocos da bíblia para consertar um clipe quebra a continuidade dos outros. Gere rascunhos com
`num_videos: 2` num modelo `fast` e escolha o melhor antes de gastar no modelo final.

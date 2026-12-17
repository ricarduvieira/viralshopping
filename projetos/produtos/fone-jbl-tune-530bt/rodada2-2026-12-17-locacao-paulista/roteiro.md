# Fone JBL Tune 530BT preto: rodada 2, locação Avenida Paulista (17/12/2026)

Primeiro teste do modelo "mãos POV em locação" (`.claude/skills/veo-pov-produto/references/locacao.md`).
Entrada: link do produto + "Avenida Paulista, 1 vídeo apenas".

Produto: https://www.tiktok.com/view/product/1735553270436890559 (parâmetros de rastreio removidos).
Fontes, invariantes e packshot: reaproveitados de `../rodada1-2026-12-15/` (mesmo produto, mesma cor).
Ficha do local: `projetos/referencias/locais/avenida-paulista.md`.

Modelo: Veo 3.1 Lite (9:16, 8 s, x1, 10 créditos). Quadro no Nano Banana 3 (0 crédito).

## Escolhas

- **Ponto:** P1, vão livre do MASP — o marco mais reconhecível da Paulista (vigas e pilares vermelhos).
- **Luz:** fim de tarde dourado, que deixa o vermelho do MASP forte e contrasta com o fone preto.
- **Ação:** a que tirou nota 8 na rodada 1 (presente de Natal): cada mão segura uma concha por
  fora; aqui as mãos só aproximam o fone ~10 cm da câmera e o seguram até o fim. Ação curta, com
  contato até o fim (regras 8e/8f).
- **Som:** trânsito e pedestres ao longe, constante.

## Blocos fixos

PRODUCT, HANDS e AVOID: os da rodada 1, **sem a palavra JBL/TUNE no texto** do vídeo (o logo vem
do quadro inicial). CAMERA muda para a câmera em pé:

**CAMERA:** first-person view of a person standing and looking straight ahead, hands at chest height, subtle handheld micro-shake, no tilt, no zoom, one continuous shot, no cuts, shallow depth of field with the headphones in sharp focus.

**LOCATION-P1:** colado da ficha do local.

## Vídeo 16: Paulista, vão livre do MASP

**Quadro (Nano Banana, packshot como imagem):**
> Vertical 9:16 photo, first-person view of a person standing under the wide open plaza of the São Paulo Art Museum (MASP) on Avenida Paulista, São Paulo, Brazil, in warm golden late-afternoon light. Exactly two fair-skinned hands with short clean natural nails, no rings, no watch, loose heather-grey cotton sweatshirt sleeves, enter from the bottom edge of the frame; each hand holds one ear cup of exactly these headphones from the reference image from the outside, at chest height, headband up, the outer side of the ear cups facing the camera, the headphones in sharp focus in the lower-center of the frame. Behind the hands, softly blurred but clearly recognizable, the museum's huge rectangular concrete-and-glass box suspended high above the open plaza by two massive bright red horizontal beams resting on four bright red pillars, grey concrete ground, tall city buildings beyond. Distant pedestrians only as soft blurred shapes, no recognizable faces, no legible text or signs, no other logos. Matte black headphones, small tone-on-tone embossed logo, flat round black cushions, no cable, no lights.

QC do quadro: MASP reconhecível; exatamente 2 mãos; fone correto (conchas redondas iguais,
almofadas chatas, logo em relevo da mesma cor); sem rosto nítido nem texto legível.

**Vídeo (quadro em "Início"):**
> Vertical 9:16, 8 seconds, continuing exactly from the start frame. First-person view of a person standing under the open plaza of the São Paulo Art Museum (MASP) on Avenida Paulista, São Paulo, Brazil, in warm golden late-afternoon light; behind the hands, softly blurred but clearly recognizable, the museum's concrete-and-glass box held up by two massive bright red beams on four bright red pillars, tall buildings beyond; the background stays the same place for the whole clip. A pair of matte black wireless on-ear headphones with a slim flat matte black headband, two identical round matte black ear cups about 6 cm across with a small tone-on-tone embossed emblem, and flat round black faux-leather ear cushions; about 17 cm tall; no cable, no lights. Exactly two fair-skinned hands with short clean natural nails, no rings, no watch, loose heather-grey cotton sweatshirt sleeves, entering from the bottom edge of the frame. Each hand holds one ear cup from the outside and keeps that grip the whole time. The hands slowly bring the headphones about 10 cm closer to the camera, then hold them still in sharp focus until the end, the outer side of the ear cups toward the camera. Subtle handheld micro-shake, no tilt, no zoom, one continuous shot, no cuts, shallow depth of field. Distant pedestrians only as soft blurred shapes, nobody comes close to the camera. Audio: steady city traffic and buses far away, soft murmur of distant pedestrians; no music, no speech. Avoid: faces, people close to the camera, legible text or signs, logos on buildings, on-screen text, third hand, extra hands, extra fingers, cables, glowing lights, ear cups changing size or shape, red pillars disappearing or changing shape, background changing to another place, objects passing through each other, glossy plastic look, color shift.

## Resultados

Gerado em 17/12/2026 na conta Flow gratuita nº 3 (Veo 3.1 Lite, 9:16, 720p, 8 s), com áudio, na
primeira tentativa. Créditos: 10. O quadro inicial também passou de primeira (0 crédito).

| Clipe | Nota | Áudio | Resumo |
|---|---|---|---|
| 16 Paulista, vão livre do MASP | **8/10** | −24,1 LUFS, constante | O MASP é reconhecível o tempo todo (pilares e vigas vermelhas, laje de concreto, Paulista ao fundo com antena). O fone fica estável e nítido, as duas mãos ficam no quadro até o fim e ninguém se aproxima da câmera. |

**Problemas (nenhum crítico):**
- **Pegada que desliza (médio).** Por volta de 3,5 s, os polegares passam de trás para a frente das conchas e cobrem o logo até o fim.
- **Câmera anda um pouco (baixo).** Avança e desloca para a direita (os pilares correm para a esquerda), e o fundo fica mais nítido no fim. Continua sendo o mesmo lugar.
- **Ação pouco visível (baixo).** A aproximação de 10 cm quase não aparece.

**Métricas:**
- sem saltos de movimento, de correlação ou de nitidez;
- `detectar_reverso`: sem reverso;
- a máscara de "produto" pegou o vermelho do MASP (matiz 0,8°), não o fone, então a área não serve de sinal aqui.

**O que aprender para o modelo de locação:**
- **O modelo funcionou na primeira tentativa.** O lugar tem cara de lugar real, e o áudio (−24 LUFS) foi o mais alto de todas as rodadas.
- **Na pegada por fora das conchas, trave os polegares** ("thumbs stay on the rear edge of the ear cups, never over the logo").
- **Para a câmera ficar parada em pé,** reforce "the person stands still, the camera does not move forward".

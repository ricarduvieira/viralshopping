# Artefatos de geração: prevenir, detectar, corrigir

Artefato = falha visual ou de movimento criada pelo modelo: deformação, objeto que surge ou some,
troca de identidade do produto, anatomia errada, física impossível, cintilação, borrão.
Base: piloto e rodada 2 da blusa peplum (15/12/2026, `projetos/produtos/blusa-peplum-tricot/*/analise/artefatos.md`)
e as taxonomias de pesquisa (GenVID, DAVID-XR1, Skyra, VBench). Leia nas etapas 3, 4 e 5.

## 1. Taxonomia (use estes nomes no relatório)

| Grupo | Tipo | Exemplo real do piloto |
|---|---|---|
| Produto | **troca de identidade** | tomara que caia vira blusa de gola redonda com ombros |
| Produto | alucinação de detalhe | bojo moldado que a peça não tem |
| Produto | deformação de escala/forma | blusa erguida estica e vira vestido |
| Produto | deriva de cor | vermelho vira carmim sob contraluz |
| Física | interpenetração | peça atravessa o saco plástico |
| Física | suporte inventado | mãos seguram "ombros" inexistentes |
| Física | salto topológico | dobrada → aberta em 0,25 s |
| Física | **pegada teletransportada** | mão pega a peça por baixo e, ao erguer, está segurando pelo ombro |
| Ação | **ação não executada** | "desfaça o laço": as mãos tocam o laço, mas ele nunca é desfeito |
| Ação | **etapa pulada** | blusa puxada de baixo do papel de seda sem afastar o papel |
| Física | **recipiente que não abre** | blusa dentro de saco fechado: o saco sai por cima como tampa, inteiro, sem abrir |
| Cena | **objeto que some** | fita que envolvia a caixa some da base; laço some da tampa |
| Cena | objeto intruso / que some | cabelo surge na borda; papel de seda muda de cor |
| Anatomia | **mão extra** | 3 mãos: duas erguem a blusa e uma terceira segura a caixa |
| Anatomia | braço/dedos | antebraço longo demais; dedos fundidos ao tecido |
| Temporal | borrão, cintilação, estalo | entrada rápida borrada; peplum "estala" |
| Temporal | **reverso (ping-pong)** | blusa "vira" até a metade e volta pelo mesmo caminho; nunca mostra as costas |
| Ação | **ação diferente do pedido** | quadro inicial com mãos sobre a blusa → o vídeo alisa a blusa em vez de deslizar ao lado; argolas pousadas sobre a peça, não ao lado |
| Ação | ação não pedida | mãos saem do quadro no fim; gesto repetido |
| Cena | deformação de objeto secundário | calça dobrada gira e muda de forma sozinha |
| Câmera | movimento não pedido | câmera sobe e mostra a cabeceira |
| Áudio | falha / volume | "falha ao gerar áudio"; −42 LUFS |
| Áudio | áudio não segue o roteiro | metrô deveria abafar quando o fone sai; o nível fica plano o clipe todo |

## 2. Prevenção (antes de gerar) — regras

1. **Trave a identidade com imagem, não com texto.** O texto sozinho deixa o modelo "reinventar"
   o produto. Ordem de preferência:
   - modelos com **imagens de referência** (Veo 3.1 preview, até 3 imagens);
   - **primeiro quadro** gerado no Nano Banana com o produto exato + mãos + cenário, aprovado pelo
     usuário, e então imagem→vídeo (vale no Lite e no Flow gratuito);
   - último quadro também, quando o fim importa (o primeiro quadro é seguido com mais força que o último).
   - **O primeiro quadro manda mais que o texto.** A pose de partida tem que ser o começo da ação
     pedida: se o prompt diz "mãos ao lado, sem tocar" e o quadro mostra as mãos sobre a peça, o vídeo
     segue o quadro. Reprove o quadro se a pose não bater com a ação, mesmo com produto, mãos e cor certos.
2. **Referência de produto sem corpo.** Use packshot/flat lay da peça (Nano Banana a partir da foto
   do vendedor) — foto vestida em modelo ensina formas do corpo (bojo, ombro).
3. **Ações fisicamente fáceis.** Uma ação por clipe; 4–6 s; sem materiais transparentes ou
   amassáveis no mesmo clipe da revelação (saco plástico, papel de seda, celofane). Prefira caixa de
   papel kraft com tampa.
4. **Produto apoiado > produto no ar.** Peças moles erguidas no ar deformam. Erga só se a peça tiver
   ponto de apoio real (alças, gola, cabide) e diga onde as mãos seguram.
5. **Mãos já no quadro.** Comece o clipe com mãos e produto visíveis e parados (evita borrão de
   entrada). Peça "close camera, only forearms and hands visible, natural arm length".
6. **Invariantes do produto no prompt**, em linguagem positiva e concreta, repetidos em todo clipe
   (ex.: "bare straight top edge, no straps, no shoulders, no neckline opening"), e o **Avoid:**
   com as falhas já vistas nessa categoria.
7. **Orçamento de duas mãos.** Toda ação precisa caber em duas mãos. Escreva o papel de cada uma
   ("left hand steadies the box, right hand lifts the lid") e "exactly two hands in frame". Se a cena
   exigir segurar duas coisas e ainda manipular uma terceira, divida em clipes ou apoie o objeto na
   mesa. No Avoid: "third hand, extra hands, extra arms".
8. **Não peça "virar" a peça dentro de um clipe.** O modelo não sabe como são as costas e devolve
   a peça à frente que conhece (reverso). Para mostrar as costas: corte seco para um clipe cujo
   primeiro quadro já mostra as costas, ou use primeiro quadro = frente e último quadro = costas
   (a interpolação obriga o avanço). Em geral, ação de ida e volta no mesmo clipe convida ao reverso.
8c. **Cor ancorada.** Meça a cor da referência (matiz/saturação) antes de gerar. No prompt, nomeie a
   cor e o que ela não é ("bright true red, not crimson, not burgundy, not orange-red"), peça luz
   frontal ou lateral uniforme e evite contraluz, que escurece a peça. Reprove o quadro inicial se
   a cor fugir mais de 2° da referência.
8d. **Objetos de apoio têm invariantes.** Todo objeto além do produto (calça, joia, cabide, caixa)
   ganha uma frase de que não muda ("the folded jeans stay exactly as they are, nothing else moves"),
   ou sai da cena. Sem isso, o modelo o deforma enquanto as mãos trabalham ao lado.
8e. **Gesto pequeno, resultado visível.** Em ações de detalhe (esticar, apertar, mostrar textura),
   descreva o que a câmera deve ver ("the ribs visibly open, showing the gaps between them"), não só o
   gesto. Diga também o que a mão faz depois ("rests beside it", "hands stay in frame until the end"),
   senão o modelo improvisa: repete o gesto ou tira as mãos do quadro.
8f. **A pose final das mãos precisa de contato.** "Hands stay in frame until the end" só funcionou
   quando a mão tinha o que segurar ou onde apoiar (fone, rodada 1: 14 e 15 ok; 11 e 12 com as mãos
   saindo no último 1 s). Escreva a pose final com contato ("the right hand keeps resting on the
   ear cup", "both hands keep holding it") em vez de soltar o produto.
8g. **Mecanismo pequeno pede quadro final.** Ajustes de poucos centímetros (deslizar a haste, abrir
   uma trava) o Lite troca por um gesto parecido (girou a concha em vez de deslizar). Para mostrar o
   resultado do mecanismo, gere também o quadro "Fim" com o mecanismo já no estado final, ou use
   um plano fechado só da peça que se move.
8h. **"Sair pela borda" vira ida e volta.** Pedir que o produto saia por uma borda e o plano
   continue vazio fez o modelo trazer o produto de volta e sair pela borda oposta (fone, clipe 13).
   Planeje o corte na edição no instante em que o produto some, em vez de pedir segundos de cena vazia.
9. **Câmera travada.** "Static framing, no tilt, no zoom" quando o plano não pede movimento.
10. **Cada objeto muda de estado por uma ação visível, uma de cada vez.** Liste os objetos da cena e o
    estado de cada um (fita: amarrada → solta → fora; tampa: fechada → aberta; papel: cobrindo →
    afastado). Se um clipe precisa de mais de uma mudança, divida em clipes ou comece o clipe com o
    objeto já no estado seguinte (primeiro quadro). Nada pode cobrir o produto sem uma ação que o
    descubra, e nada sai de um recipiente fechado sem ele ser aberto antes (saco, zíper, caixa). Prefira cenário sem obstáculos: laço só na tampa (ou nenhum), caixa já aberta, sem papel
    por cima da peça.
11. **Pegada fixa.** Diga onde cada mão segura e que ela não muda ("right hand grips the hem at the
    left side and keeps that grip while lifting"). Para trocar o ponto de pegada, a mão precisa soltar
    e pegar de novo — de preferência em outro clipe. Trave também os polegares quando o produto tem
    logo ou detalhe na face voltada para a câmera ("thumbs stay on the rear edge, never over the
    logo"): sem isso eles deslizam para a frente e cobrem o logo (fone, clipe 16).
12. **Áudio:** prefira descrever 1–2 sons simples. No Flow gratuito o áudio falha ou sai baixo com
    frequência (rodada 2: 2 de 5 mudos, 3 de 5 entre −35 e −41 LUFS); planeje foley/normalização na
    montagem desde o início.
    - **Não peça mudança de som como efeito narrativo** (ambiente que abafa, música que entra). Na
      rodada do fone o metrô ficou num nível plano do começo ao fim. Gere o ambiente constante e
      faça o efeito na edição (passa-baixa + queda de volume no corte).
    - **Geração que falha costuma ser o áudio.** No Flow gratuito, "Falha – Não foi possível gerar o
      vídeo" (às vezes "Falha ao gerar áudio") voltou a acontecer com o mesmo prompt e passou de
      primeira com "Retornar vídeos sem áudio" ligado nas configurações do projeto. Tirar a marca
      do prompt não resolveu. Regra: falhou uma vez → "Tentar de novo"; falhou de novo → ligue o
      "sem áudio" e repita (a falha é reembolsada). Registre quais clipes saíram mudos.

## 2b. Risco da ação (classifique cada plano antes de gerar)

Nas nossas rodadas, as notas 8 vieram todas de ações de risco baixo e as notas 1–6 de ações de
risco alto. Com 5 vídeos por dia, escolher a ação certa vale mais que corrigir depois. Pesquisas
sobre geradores de vídeo apontam o mesmo: o realismo quebra no movimento, e mãos em primeira pessoa
manipulando objetos são o caso mais difícil.

| Risco | Ações (do nosso catálogo) |
|---|---|
| **ALTO** | girar ou virar o produto ou a peça; erguer peça mole no ar; mecanismo pequeno sem quadro "Fim" (deslizar haste, abrir trava); produto saindo pela borda do quadro; trocar a pegada; soltar o produto e tirar as mãos; mais de uma mudança de estado no clipe; sair de recipiente fechado |
| **MÉDIO** | tirar da caixa já aberta; erguer produto rígido segurando com as duas mãos; apoiar o produto em outro lugar; abrir uma tampa |
| **BAIXO** | segurar com contato até o fim; produto apoiado com a mão sobre ele; apertar/tocar para mostrar textura; aproximar pouco da câmera; erguer alguns centímetros e segurar |

Regras:
- Plano ALTO não vai para geração: aplique uma substituição (abaixo) até virar MÉDIO ou BAIXO.
- No máximo **1 plano MÉDIO por rodada**; os outros, BAIXO. Para os vídeos não ficarem iguais,
  varie o modelo, o cenário, a luz e o lugar — não a dificuldade da ação.
- Se o pedido do usuário exigir uma ação ALTO, avise antes de gastar créditos, proponha a
  substituição e só gere o original se ele confirmar (avisando que a chance de defeito é alta).

| Substituição | Exemplo |
|---|---|
| Mostrar o resultado já pronto | "deslizar a haste" → haste já estendida, mão segurando parada |
| Reduzir a um gesto | "girar o fone para mostrar os dois lados" → segurar de frente; o outro lado em outro clipe |
| Mostrar antes do ato | "colocar na cabeça" → erguer até a altura do rosto e cortar na edição |
| Primeiro e último quadro | "virar a blusa" → quadro inicial de frente, quadro final de costas |
| Dividir em clipes | "abrir a caixa e tirar o produto" → um clipe por etapa |

## 3. Detecção (depois de gerar) — QC obrigatório

1. Rode as métricas em todo clipe:
   ```
   python -I .claude/skills/veo-pov-produto/scripts/metricas_artefatos.py clipe.mp4 clipe.csv
   python -I .claude/skills/veo-pov-produto/scripts/resumo_artefatos.py *.csv
   python -I .claude/skills/veo-pov-produto/scripts/detectar_reverso.py clipe.mp4
   ```
   O detector de reverso só alerta: vaivém intencional (alisar o tecido) também dispara. Confira na
   folha se o estado final é o mesmo do início, pelo mesmo caminho (etiqueta, gola, dobras no mesmo lugar).
2. Gere a folha de contato a 4 quadros/s e **inspecione visualmente** com o checklist abaixo
   (métrica aponta onde olhar; o olho decide):
   ```
   ffmpeg -i clipe.mp4 -vf "fps=4,scale=180:320,drawtext=fontfile='C\:/Windows/Fonts/arial.ttf':text='%{pts\:flt\:2}':x=3:y=3:fontsize=16:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=8x4" -frames:v 1 folha.jpg
   ```
3. Limiares de alerta (calibrados no piloto):

   | Sinal | Limiar | Indica |
   |---|---|---|
   | correlação com quadro anterior | < 0,92 fora de corte | salto/morph |
   | pico de diferença | > 5 desvios (MAD) | estalo, borrão |
   | área do produto | variação > 15% em 1 quadro | transformação |
   | matiz do produto | > 2° da referência (média) ou dp > 1,5° | deriva de cor |
   | nitidez | < 3 desvios abaixo da mediana | borrão |
   | áudio | < −20 LUFS integrado | precisa de ganho (alvo −14) |

4. **Revisão em 3 passadas** (no piloto, revisar só "como o produto parece" deixou passar 5 erros
   que o usuário achou: mão extra, reverso, laço, papel, pegada). Faça as três, nesta ordem:
   - **Passada A — roteiro:** leia o prompt e liste cada ação pedida. Para cada uma: aconteceu? em que
     tempo? foi completa? (ex.: o laço foi de fato desfeito?)
   - **Passada B — linha do tempo dos objetos:** para cada objeto (produto, fita, tampa, papel, saco,
     segundo produto, mãos) anote o estado a cada 0,25 s. Toda mudança precisa de uma causa visível;
     nada some, surge, atravessa ou muda de cor sem ação. Nas janelas de ação, use 8 quadros/s.
   - **Passada C — contato:** onde cada mão toca o objeto em cada quadro? O ponto de pegada só muda
     depois de soltar. Conte mãos e braços.
   Depois, o checklist abaixo (sim/não para cada quadro da folha):
   - o produto mantém **forma, partes e proporção** da referência? (alças, gola, comprimento)
   - aparece algo que não está no prompt? algo some?
   - **conte as mãos e os braços em cada quadro**: no máximo 2, ligados à borda inferior da tela
     (a câmera é a pessoa)? Métrica de pixel não acusa mão extra — só a contagem visual.
   - mãos: 5 dedos, sem fusão com objetos, braço com tamanho natural?
   - objetos atravessam uns aos outros? algo muda de estado sem ação visível?
   - a câmera fez movimento não pedido?
   - **objetos de apoio** (calça, joia, cabide) continuam iguais do início ao fim?
   - cada ação pediu um lugar ("ao lado de", "na borda")? o objeto foi parar **nesse** lugar?

5. Registre cada artefato com ID, tempo, tipo, severidade (crítico/alto/médio/baixo) e métrica.

## 4. Correção

- **Cortar:** marque a janela limpa (ex.: 0–4,8 s) e use só ela — "gerar longo, cortar curto".
- **Regerar:** mude uma coisa por vez (ação, apoio, primeiro quadro) e mantenha o resto; anote o motivo.
- **Crítico de produto não se corrige na edição:** regere com primeiro quadro/referência.
- **Áudio:** normalize para −14 LUFS (`ffmpeg -af loudnorm=I=-14:TP=-1.5:LRA=11`) ou faça foley.
- Acrescente o artefato novo à tabela de falhas da categoria em `categorias.md` — a lista só cresce.

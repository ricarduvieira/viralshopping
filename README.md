# viralshopping

Padrão para gerar vídeos de produto em primeira pessoa (mãos apresentando o produto, câmera POV)
com o Google Veo, no formato vertical 9:16 (Reels/TikTok), com continuidade entre clipes.

## Estrutura

```
.claude/skills/veo-pov-produto/   skill do Claude: briefing → bíblia → planos → prompts → geração
  SKILL.md
  references/
    modelos-apresentacao.md       7 modelos de apresentação, eixos de variação, histórico
    biblia-continuidade.md        modelo da bíblia e do estado de continuidade
    gramatica-pov.md              estrutura narrativa, câmera, mãos, cortes, luz, som
    categorias.md                 regras por tipo de produto (fone, roupa, …)
    veo-prompt.md                 ferramentas do MCP, modelos, estratégia, prompt, checklist
.mcp.json                         conexão com o MCP oficial do Veo (mcp-veo-go)
docs/requisitos.md                o que instalar e configurar no Windows e no Google Cloud
projetos/<produto>/               um pacote por vídeo (clipes e quadros não vão para o git)
```

## Começar

1. Siga `docs/requisitos.md`.
2. Abra o repositório no Claude Code e peça, por exemplo:
   "faz um vídeo POV do fone de ouvido X para Reels".

Piloto: fone de ouvido e blusinha.

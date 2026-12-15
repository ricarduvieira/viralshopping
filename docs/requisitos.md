# Requisitos para gerar vídeos com o Veo via MCP oficial

Servidor: `mcp-veo-go`, do repositório oficial
[GoogleCloudPlatform/genmedia-creative-studio](https://github.com/GoogleCloudPlatform/genmedia-creative-studio)
(`experiments/mcp-genmedia`). O próprio Google o marca como **experimental** (sem suporte oficial).
Parâmetros conferidos no código-fonte em 15/12/2026, versão v3.26.2.

## 1. Na máquina (Windows)

| Item | Situação em 15/12/2026 | Para quê |
|---|---|---|
| `mcp-veo-go.exe` | **falta** — release oficial `genmedia-mcp-servers_windows_amd64.tar.gz` (99,4 MB), extrair em `tools/` | o servidor MCP |
| Google Cloud CLI (`gcloud`) | **falta** — `winget install Google.CloudSDK` | login (credenciais) e envio de imagens ao bucket |
| ffmpeg | ok | extrair último quadro e juntar clipes |
| git | ok | repositório |
| Go | **não precisa** (há binário pronto para Windows) | — |

## 2. No Google Cloud (feito pelo dono da conta)

1. **Projeto** com **faturamento ativo**.
2. **APIs habilitadas**: Vertex AI API (`aiplatform.googleapis.com`) e Cloud Storage.
3. **Bucket** no Cloud Storage, de preferência na mesma região do Veo (`us-central1`).
   O Veo sempre grava o vídeo no bucket; o MCP depois baixa para a pasta local.
4. **Permissões** da conta que vai rodar: *Vertex AI User* (`roles/aiplatform.user`) no projeto e
   *Storage Object Admin* (`roles/storage.objectAdmin`) no bucket.
5. **Login local** (Application Default Credentials), feito por você no terminal:
   `gcloud auth application-default login` e `gcloud config set project <ID_DO_PROJETO>`.

Os itens 2–4 seguem a documentação geral do Google Cloud; o README do servidor só exige projeto,
região, bucket e credenciais ADC.

## 3. Variáveis de ambiente

Lidas pelo `.mcp.json` do repositório (defina no Windows como variáveis de usuário, nunca no git):

| Variável | Obrigatória | Exemplo |
|---|---|---|
| `GOOGLE_CLOUD_PROJECT` | sim (o servidor encerra sem ela) | `viralshopping-veo` |
| `GENMEDIA_BUCKET` | sim, na prática | `viralshopping-videos` |
| `GOOGLE_CLOUD_LOCATION` | não (padrão `us-central1`) | `us-central1` |
| `VEO_MCP_BIN` | não (padrão `C:\viralshopping\tools\genmedia\mcp-veo-go.exe`) | outro caminho, em outra máquina |

## 4. O que o servidor permite (resumo)

- Ferramentas: `veo_t2v`, `veo_i2v`, `veo_first_last_to_video`, `veo_reference_to_video`,
  `veo_ingredients_to_video`, `veo_extend_video`.
- 9:16 só nos modelos **Veo 3.1** (os Veo 3.0 do servidor só fazem 16:9).
- Imagens de referência (até 3) só nos modelos **`veo-3.1-*-preview`**.
- Extensão de clipe (+7 s) só no **`veo-3.1-lite-generate-001`**.
- Duração 4, 6 ou 8 s; até 4 vídeos por chamada; áudio gerado por padrão.
- **Sem** negative prompt e **sem** escolha de resolução.
- Toda imagem de entrada precisa estar em `gs://` (bucket).

Detalhes e estratégia de uso: `.claude/skills/veo-pov-produto/references/veo-prompt.md`.

## 5. Custo

O Veo é cobrado por segundo de vídeo gerado, com preço diferente por modelo (fast/lite são mais
baratos). Consulte a página de preços do Vertex AI antes de começar e defina um orçamento com
alerta de faturamento no projeto. Recomendação: rascunhos em `fast`, versão final no modelo cheio.

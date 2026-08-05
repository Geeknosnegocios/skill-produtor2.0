# Briefing Template — Alimenta Pipeline Downstream

Este é o JSON que `/pesquisar-nicho` gera e que `/criar-lowticket`, `/AGENTE-COPY`, `/AGENTE-CRIATIVO` e `/AGENTE-PAGINA` consomem.

## Arquivo gerado

```
operacoes/lowticket/briefing/[nicho]-[data].json
operacoes/lowticket/briefing/[nicho]-[data].md
```

## Estrutura JSON

```json
{
  "$schema": "skill-produtor2.0/briefing/v1",
  "nicho": "string",
  "data_criacao": "ISO 8601",
  "score": "number 0-100",
  "veredicto": "ENTRAR_AGORA | ENTRAR | MONITORAR | EVITAR",
  "emoji": "🔥🔥🔥 | 🔥🔥 | 🔥 | ❌",
  "fontes": {
    "pytrends": { "media": "number", "pico": "number", "tendencia": "alta | estavel | baixa" },
    "brasilapi": { "empresas_ativas": "number", "cnae_list": ["..."] },
    "receitaws": { "validadas": "number", "exemplos": [{ "cnpj", "razao_social", "situacao" }] },
    "kdp": { "demand": "number", "competition": "number", "revenue_mes": "string" },
    "youtube": { "top_views": "number", "top_5_videos": [{ "titulo", "channel", "views", "url" }] },
    "gnews": { "volume_90d": "number", "top_manchetes": ["..."] },
    "books": { "count_pt": "number", "top_titles": ["..."] },
    "domainsdb": { "total": "number" }
  },
  "variantes": {
    "conservador": {
      "preco": "number",
      "formato": "ebook | curso | planilha | mentoria",
      "angulo": "string",
      "headline": "string",
      "copy_hook_3s": "string",
      "dor_principal": "string",
      "promessa": "string"
    },
    "strong_fit": { "...": "..." },
    "divergente": { "...": "..." }
  },
  "variante_aprovada": "A | B | C",
  "iteracao": "v1 | v2 | v3 | v4",
  "feedback_historico": ["string"],
  "next_action": "auto-chain: /criar-lowticket | manual: user review"
}
```

## Estrutura Markdown (humana)

```markdown
# BRIEFING — [NICHO]
Data: [YYYY-MM-DD]
Score: [0-100] — [EMOJI] [VEREDICTO]

## Mercado (8 fontes)
- pytrends: [média/pico/tendência]
- brasilapi: [N empresas ativas, CNAEs]
- kdp: [demand/competition/revenue]
- youtube: [top views, top 3 vídeos]
- gnews: [N artigos 90d]
- books: [N livros BR-PT]
- domainsdb: [N domínios]
- receitaws: [N validadas]

## Variante aprovada: [A/B/C]
- Preço: R$[X]
- Formato: [ebook/curso/...]
- Ângulo: [string]
- Headline: [string]
- Copy hook 3s: [string]

## Próxima skill: /criar-lowticket
```

## Consumidores

| Skill | Campos que usa |
|---|---|
| `/criar-lowticket` | `nicho`, `fontes.youtube.top_5_videos`, `variantes[aprovada].preco/format/angulo`, `score` |
| `/AGENTE-COPY` | `variantes[aprovada]`, `fontes.youtube`, `fontes.gnews.top_manchetes` (hooks) |
| `/AGENTE-CRIATIVO` | `variantes[aprovada]`, `fontes.youtube.top_5_videos` (prova social), `emoji` |
| `/AGENTE-PAGINA` | `variantes[aprovada]`, `score` (decide surface — Decide/Learn) |
| `/cakto-setup` | `variantes[aprovada].preco`, `nicho` |
| `/fop-install` | `nicho`, `variantes[aprovada]` (workspace name) |
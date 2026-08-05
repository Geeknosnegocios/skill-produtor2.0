# Decision Matrix — Scoring de Nicho

Combina sinais das 8 fontes num veredicto 🔥🔥🔥 / 🔥🔥 / 🔥 / ❌.

## Fórmula de scoring (0-100)

```
score = (
  pytrends_normalized  * 0.20 +  // 0-100 (média Trends 90d)
  brasilapi_companies  * 0.15 +  // log10(n_empresas) * 30
  kdp_demand           * 0.25 +  // 0-100
  youtube_top_views    * 0.15 +  // log10(views_top1) * 25
  gnews_volume         * 0.10 +  // min(artigos_90d / 2, 100)
  books_count          * 0.05 +  // min(livros_pt * 5, 100)
  domains_inverse      * 0.05 +  // 100 - min(domínios / 20, 100)
  receitaws_status     * 0.05    // % de empresas ATIVAS * 100
)
```

## Veredicto

| Score | Veredicto | Ação |
|---|---|---|
| **80-100** | 🔥🔥🔥 Entrar agora | Lançar esta semana |
| **60-79** | 🔥🔥 Entrar | Lançar este mês |
| **40-59** | 🔥 Monitorar | Reavaliar em 30 dias |
| **0-39** | ❌ Evitar ou virgem | Mudar de nicho |

## Multiplicadores sazonais

- **Sazonalidade confirmada** (Trends pico < 30d): ×1.3 no score
- **Janela aberta** (feriado/data comemorativa): ×1.5
- **Black Friday/Natal/Q4**: ×1.2 se produto é presenteável
- **Voltar às aulas (Jan/Fev)**: ×1.3 se nicho educação

## Override por Meta Ads

Se você fornecer ads ativos via SearchAPI.io:

| Ads ativos BR | Mais antigo | Score adicional |
|---|---|---|
| > 200 | > 6 meses | +20 |
| > 100 | > 3 meses | +15 |
| > 50 | > 1 mês | +10 |
| 10-50 | recente | +5 |
| < 10 | — | 0 |

**Crítico:** se ads < 10 E score < 40 = oportunidade virgem (pode ser bom pra quem quer criar, ruim pra quem quer validar rápido).

## Anti-sinais (zera o score mesmo se fontes boas)

- ❌ Nicho com regulamentação proibitiva (ex: crypto no BR pré-MP, saúde com ANVISA)
- ❌ Público-alvo < 100k potenciais clientes
- ❌ Ticket médio < R$20 (CAC > LTV)
- ❌ Concorrente com monopólio de marca (ex: iFood em delivery)

## Output JSON

```json
{
  "nicho": "renda extra celular",
  "data": "2026-08-05T19:30:00Z",
  "score": 87,
  "veredicto": "ENTRAR_AGORA",
  "emoji": "🔥🔥🔥",
  "fontes": {
    "pytrends": { "media": 78, "pico": 92, "tendencia": "alta" },
    "brasilapi": { "empresas_ativas": 47, "cnae_count": 12 },
    "kdp": { "demand": 72, "competition": 45, "revenue_usd_mes": "850-2400" },
    "youtube": { "top_views": 1240000, "top3_videos": [...] },
    "gnews": { "volume_90d": 234, "top_manchetes": [...] },
    "books": { "count_pt": 18 },
    "domainsdb": { "total": 1247 },
    "receitaws": { "validadas": 3, "ativas_pct": 78 }
  },
  "variantes": [
    { "id": "A", "tipo": "conservador", "preco": 47, "angulo": "...", "headline": "..." },
    { "id": "B", "tipo": "strong_fit", "preco": 97, "angulo": "...", "headline": "..." },
    { "id": "C", "tipo": "divergente", "preco": 197, "angulo": "...", "headline": "..." }
  ],
  "next_action": "auto-chain para /criar-lowticket"
}
```
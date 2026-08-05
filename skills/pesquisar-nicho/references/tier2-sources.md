# Fontes Tier 2 — Pegar Pessoas na Pesquisa (v2.1)

> **NOVO v2.1** — 6 fontes adicionais focadas em capturar **pessoas, dores e linguagem do público-alvo**.

## Por que Tier 2?

As **8 fontes Tier 1** (pytrends, BrasilAPI, ReceitaWS, KDP-Intelligence, YouTube, GNews, Google Books, Domainsdb) respondem:

> "O nicho é viável? Tem demanda? Tem concorrência? Tem tração?"

As **6 fontes Tier 2** respondem:

> "Quem é o público-alvo? Que palavras ele usa? Quais são as dores reais? Onde ele está?"

São **social listening + intent signals + community discovery** — fundamentais pra copy, criativos e segmentação.

---

## Tier 2 — 6 Fontes para pegar pessoas

### 9. Reddit JSON API 🟢
- **O que captura:** Posts + comentários de subreddits onde o público-alvo fala abertamente sobre o tema
- **Auth:** `none` (mas use User-Agent customizado pra não ser bloqueado)
- **Rate-limit:** 10 req/min sem auth, 100 com OAuth
- **Endpoint:** `https://www.reddit.com/search.json?q=<keyword>&limit=25&sort=relevance&t=year`
- **O que extrai:**
  - Lista de posts (título, subreddit, score, num_comments, url)
  - **Top subreddits** onde o tema aparece (comunidades do público)
  - **Top keywords** (linguagem do público)
  - **Pain signals** — perguntas/dores detectadas por regex (how/why/should/worth/etc)
  - Audience signal: total engagement, largest community
- **Pitfall:** Reddit pode bloquear com 429. Use retry + User-Agent.
- **Endpoint alternativo:** `https://www.reddit.com/r/<subreddit>/search.json?restrict_sr=on&q=<kw>`
- **Por que serve pro FPM2:** copy direto do público (gírias, jargão, dores reais)

### 10. HackerNews (Algolia API) 🟢
- **O que captura:** Trends tech/empreendedorismo/startup — audiência qualificada de alta LTV
- **Auth:** `none`
- **Endpoint:** `https://hn.algolia.com/api/v1/search?query=<keyword>&tags=story&hitsPerPage=30`
- **O que extrai:**
  - Stories (título, autor, points, num_comments, url)
  - Trend por mês (sinal de momentum)
  - Audience signal: total points, is_hot_topic (points > 200 + comments > 50)
- **Por que serve pro FPM2:** se nicho é tech/negócios/IA/marketing, HN = early adopters ricos

### 11. Stack Overflow API 🟢
- **O que captura:** Termos técnicos + volume de perguntas = **intenção de busca ativa**
- **Auth:** `none` (OAuth opcional pra mais quota)
- **Rate-limit:** 300 req/dia por IP (sem auth)
- **Endpoint:** `https://api.stackexchange.com/2.3/search/advanced?q=<keyword>&site=stackoverflow&pagesize=30`
- **O que extrai:**
  - Perguntas (título, tags, score, view_count, is_answered)
  - Top tags (palavras-chave técnicas correlatas)
  - Audience signal: total views, is_high_demand (>100k views), answered_pct
- **Por que serve pro FPM2:** mostra se o público é técnico, qual stack, qual problema específico

### 12. Quora (via DuckDuckGo site:) 🟡
- **O que captura:** Perguntas longas = intenção profunda do público
- **Auth:** `none`
- **Endpoint:** `https://html.duckduckgo.com/html/?q=site:quora.com+<keyword>`
- **Por que é fallback:** Quora NÃO tem API pública. Usamos Google site:quora.com ou DDG.
- **O que extrai:**
  - Lista de perguntas (slug, título, url)
  - Audience signal: long_form_intent, sample_size
- **Pitfall:** scraping pode ser bloqueado. Recomendado: Google CSE oficial (100 req/dia free).
- **Por que serve pro FPM2:** perguntas longas = copy hooks perfeitos (qual é a dúvida exata?)

### 13. OpenCorporates 🟢
- **O que captura:** Empresas + sócios + endereço de concorrentes diretos
- **Auth:** `none` (free tier limitado a 50 req/dia)
- **Endpoint:** `https://api.opencorporates.com/v0.4/companies/search?q=<keyword>&jurisdiction_code=br&per_page=30`
- **O que extrai:**
  - Companies (nome, jurisdiction, company_number, current_status)
  - Audience signal: active_companies, market_maturity (alta > 20 / média 5-20 / baixa < 5), has_offshore
- **Por que serve pro FPM2:** mapeia market structure + extrai emails de sócios pra outreach

### 14. Dev.to API 🟢
- **O que captura:** Artigos + tags + reactions da comunidade dev (alta LTV)
- **Auth:** `none`
- **Endpoint:** `https://dev.to/api/articles?q=<keyword>&per_page=30`
- **O que extrai:**
  - Articles (título, tags, reactions, comments, reading_time, user)
  - Top tags (termos correlatos)
  - Audience signal: total_reactions, is_dev_audience (>50 reactions)
- **Por que serve pro FPM2:** se nicho é técnico/dev/IA, Dev.to é mineração de copy + validação

---

## Como usar no `pesquisar-nicho`

```bash
# Via Python
python -c "
from sources_v2 import collect_all_people_signals
result = collect_all_people_signals('renda extra celular')
print(f'Fontes OK: {result[\"sources_ok\"]}')
print(f'Fontes falharam: {result[\"sources_failed\"]}')
# reddit mostra top_subreddits + pain_signals
print(result['reddit']['top_subreddits'])
print(result['reddit']['pain_signals'])
"
```

```bash
# Output consolidado alimenta o briefing.json
# com campos: reddit_dores, hn_trends, so_termos, quora_perguntas,
# opencorp_concorrentes, devto_tags
```

---

## Tier 3 — Catálogo (planejado, não implementado)

| Fonte | Auth | Categoria | Cobre |
|---|---|---|---|
| **TikTok Creative Center** | none (scraping) | trends | top vídeos BR por hashtag |
| **Pinterest Trends** | none (scraping) | visual discovery | pins trending |
| **YouTube Comments** | OAuth | engagement | comentários de vídeos trending |
| **Medium Tags** | none | long-form | artigos + tags |
| **Substack** | none | newsletter | publishers do nicho |
| **Product Hunt** | OAuth | tech product | produtos concorrentes |
| **Bluesky** | none | social | early adopters |
| **Mastodon** | none | social | tech communities |
| **Lemmy** | none | social | Reddit-like open |
| **4chan** | none | underground | nichos virgens |
| **Wikidata** | OAuth | taxonomy | entidades estruturadas |
| **TIOBE Index** | none | programming | linguagens trending |

---

## Compliance

| Fonte | LGPD-safe | LGPD-concern |
|---|---|---|
| Reddit | ✅ | Coleta só dados públicos |
| HackerNews | ✅ | — |
| Stack Overflow | ✅ | — |
| Quora | ✅ | Via Google, dados públicos |
| OpenCorporates | ⚠️ | Emails de sócios são PF; usar pra análise, não spam |
| Dev.to | ✅ | — |

---

## Comparação Tier 1 vs Tier 2

| Aspecto | Tier 1 (8 fontes) | Tier 2 (6 fontes) |
|---|---|---|
| **Foco** | Demanda + concorrência | Pessoas + dores + linguagem |
| **Resposta** | "É viável?" | "Quem é + onde está + o que sente?" |
| **Output** | Score numérico | Lista de dorks, comunidades, gírias |
| **Uso no copy** | Define ângulo | Define tom + palavras exatas |
| **Latência** | ~2-5s total | ~5-15s total |
| **Confiabilidade** | Alta (APIs oficiais) | Média (alguns scraping) |
| **Quando usar** | Validação inicial | Refinamento do briefing |

---

## Implementação

**Arquivo:** `scripts/sources_v2.py` (23KB, 6 fontes implementadas)
**Testes:** `tests/test_sources_v2.py` (24 testes, 100% verde)
**Orquestrador:** `collect_all_people_signals(keyword)` — roda as 6 fontes com timeout 10s cada, nunca crasha

```python
from sources_v2 import (
    reddit_search,
    hackernews_search,
    stackoverflow_search,
    quora_search,
    opencorporates_search,
    devto_search,
    collect_all_people_signals,
)
```

---

## Roadmap Tier 2+

Quando as Tier 2 forem validadas, adicionar:
- **Twitter/X API v2** (free tier limitado) — sentiment analysis
- **LinkedIn Marketing API** — segmentação B2B
- **Facebook Graph API** — audiência Meta Ads (com auth)
- **TikTok Research API** (researchers only) — trends BR
- **Google Trends Related Queries** (via pytrends) — keywords correlatas

---

**Refs:**
- [Reddit API](https://www.reddit.com/dev/api/)
- [HN Algolia](https://hn.algolia.com/api)
- [Stack Overflow API](https://api.stackexchange.com/)
- [OpenCorporates](https://api.opencorporates.com/documentation)
- [Dev.to API](https://developers.forem.com/api/v1)
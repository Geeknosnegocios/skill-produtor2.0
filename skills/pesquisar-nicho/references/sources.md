---
name: sources
description: Tabela detalhada das 8 fontes Tier 1 — endpoints, auth, fallbacks e limites
---

# Fontes de Inteligência de Mercado — Tier 1

Guia técnico das 8 fontes que alimentam `/pesquisar-nicho`. Cada fonte é independente: falhar uma não derruba o briefing.

---

## 1. pytrends (Google Trends BR)

- **O que é:** popularidade de uma keyword ao longo do tempo no Google Brasil
- **Tipo:** lib Python (não é API HTTP)
- **Auth:** nenhuma
- **Install:** `pip install pytrends` (Linux/Mac) — Windows pode falhar; mock automático
- **Endpoint:** `from pytrends.request import TrendReq`
- **Parâmetros:** `keyword`, `geo="BR"`, `days=90`, `timeframe` (auto)
- **Limite:** Google pode bloquear após ~1000 req/dia (rate-limit não documentado)
- **Falha típica:** SSLError / 429 no Windows
- **Mock:** retorna `{"average": 50, "peak": 100, "data": []}` com `__warning__`

**Quando confiar:**
- `average >= 30` = calor consistente
- `peak >= 80` = pico recente (sazonalidade)
- `data[-1] > data[-30]` = tendência de alta

---

## 2. BrasilAPI

- **O que é:** agregador de dados públicos brasileiros (CNPJ, CEP, IBGE, Feriados, PIX, etc)
- **Auth:** nenhuma
- **CORS:** sim — pode chamar do browser
- **HTTPS:** sim
- **Base:** `https://brasilapi.com.br`
- **Endpoints úteis:**
  - `/api/cnpj/v1/{cnpj}` — dados completos de empresa
  - `/api/cep/v1/{cep}` — endereço por CEP
  - `/api/ibge/municipios/v1/{uf}` — municípios
  - `/api/feriados/v1/{ano}` — feriados nacionais
- **Limite:** sem rate-limit documentado; uso justo
- **Falha:** 404 = CNPJ inexistente; cai automaticamente no ReceitaWS

**Quando usar no /pesquisar-nicho:**
- Validação de empresa/facção concorrente
- Validação de fornecedor (CNPJ ativo)
- Detecção de nicho B2B (município rico, setor específico)

---

## 3. ReceitaWS

- **O que é:** fallback para CNPJ quando BrasilAPI falha
- **Auth:** nenhuma
- **HTTPS:** sim
- **Base:** `https://receitaws.com.br/v1`
- **Rate-limit:** **3 req/min** (oficial)
- **CORS:** não — só server-side

**Fallback chain:**
```
BrasilAPI → (404 ou erro) → ReceitaWS
```

**Quando usar:** nunca como fonte primária. Sempre que BrasilAPI retornar 404 ou timeout.

---

## 4. KDP-Intelligence

- **O que é:** score de nicho para ebooks (Amazon KDP)
- **Auth:** nenhuma
- **HTTPS:** sim
- **Base:** `https://kdp-intelligence-api.vercel.app/api/score`
- **Resposta:** `{"score": 0-100, "competition": "low|medium|high", "revenue_potential": USD}`
- **Quando útil:** se você quer publicar ebook/Kindle, este é o termômetro

**Heurística mock (quando offline):**
```python
base = 50 if 5 <= len(keyword) <= 20 else 30
revenue_potential = base * 10
```

**Quando confiar:**
- `score >= 70` = nicho quente, baixa competição
- `revenue_potential >= 700` = viável
- `competition == "high"` = pensar diferenciação forte

---

## 5. YouTube Data API v3

- **O que é:** busca e trending de vídeos YouTube
- **Auth:** **API key** (`YOUTUBE_API_KEY`)
- **Quota:** 10.000 units/dia (free)
- **Endpoints:**
  - `GET /youtube/v3/search` — search por keyword
  - `GET /youtube/v3/videos?chart=mostPopular&regionCode=BR` — trending BR
- **Custo:** 1 unit por search; 100 units por search.list com 50 results
- **Setup:** https://console.cloud.google.com → enable YouTube Data API v3 → criar API key

**O que extrair:**
- Vídeos trending → ângulos de copy
- Títulos virais → hooks Meta
- Canais do nicho → potenciais concorrentes
- Volume de vídeos → saturação

**Mock (sem key):** retorna 2 vídeos stub `["[MOCK] Vídeo trending geral 1"]`

---

## 6. GNews

- **O que é:** notícias globais indexadas
- **Auth:** **API key** (`GNEWS_API_KEY`)
- **Quota:** 100 req/dia (free), 10 articles/req
- **Endpoint:** `GET https://gnews.io/api/v4/search?q={keyword}&lang=pt&country=BR&from=YYYY-MM-DD`
- **Setup:** https://gnews.io → signup → dashboard

**O que extrair:**
- Volume de notícias 90d = cobertura midiática
- Outlets que cobrem = canais de distribuição
- Tendências sazonais (ex: "emagrecimento" explode em janeiro)

**Mock (sem key):** retorna 3 artigos stub com `[MOCK]` no título

---

## 7. Google Books

- **O que é:** índice de livros publicados
- **Auth:** nenhuma
- **HTTPS:** sim
- **Endpoint:** `GET https://www.googleapis.com/books/v1/volumes?q={keyword}&langRestrict=pt`
- **Quota:** 1000 req/dia (sem key)
- **O que extrair:** `totalItems` = quantos livros existem sobre o tema

**Quando interpretar:**
- `totalItems >= 50` = tema popular
- `totalItems < 5` = tema novo / oportunidade virgem
- `totalItems >= 200` = saturado, precisa diferenciação

---

## 8. Domainsdb.info

- **O que é:** banco de domínios registrados
- **Auth:** nenhuma
- **HTTPS:** sim
- **Endpoint:** `GET https://api.domainsdb.info/v1/domains/search?domain={keyword}`
- **O que extrair:** total de domínios com a keyword = ecossistema ativo

**Quando interpretar:**
- `>= 10` = nicho ativo, gente investindo
- `>= 50` = mercado maduro
- `< 5` = virgem, baixa tração

---

## Setup mínimo recomendado

| Custo | O que você ganha |
|---|---|
| R$ 0 | pytrends, BrasilAPI, ReceitaWS, KDP-Intelligence, Google Books, Domainsdb (6 fontes) |
| R$ 0 + 5 min | + GNews (100 req/dia) |
| R$ 0 + 10 min | + YouTube Data API v3 (10k units/dia) |
| R$ 19/mês | + SearchAPI.io Meta Ads Library (opcional, tradicional) |

**Cenário MVP (R$ 0 / 0 min):** use as 6 fontes sem key. O briefing já cobre 80% do necessário. ⭐ Recomendado.

---

## Estratégia de fallback

```
pytrends offline?   → mock {__warning__}
gnews offline?      → mock {__warning__}
youtube offline?    → mock {__warning__}
brasilapi 404?      → ReceitaWS
brasilapi timeout?  → ReceitaWS
receitaws 429?      → source_failed (não tenta mais)
kdp 404?            → mock heurístico
domainsdb offline?  → 0
books offline?      → 0
```

**O briefing NUNCA crasha.** Ele coleta o que consegue e segue.

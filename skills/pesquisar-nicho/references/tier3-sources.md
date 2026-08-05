# Fontes Tier 3 — Arsenal Expandido (v2.2)

> **NOVO v2.2** — 6 fontes adicionais SEM CHAVE para expandir arsenal para **20+ fontes**.

## Total de fontes agora

| Tier | Quantidade | Cobertura |
|---|---|---|
| **Tier 1** | 8 fontes | Mercado (demanda + concorrência) |
| **Tier 2** | 6 fontes | Pessoas (dores + linguagem) |
| **Tier 3** | 6 fontes | Trends + comportamento + visual + long-form |
| **Total** | **20 fontes** | Cobertura completa |

---

## Tier 3 — 6 Fontes Adicionais (NOVO v2.2)

### 15. TikTok Creative Center 🟡
- **O que captura:** Top vídeos/ads trending BR por keyword + hashtags virais
- **Auth:** `none` (scraping via DuckDuckGo site:)
- **Endpoint:** `https://ads.tiktok.com/business/creativecenter/inspiration/popular/keyword/pt`
- **O que extrai:**
  - Top vídeos BR por nicho (board detection automática — fitness, beauty, money, etc)
  - Hashtags trending
  - Estimated views sample (regex de K/M)
  - Audience signal: detected_board, is_viral_topic (>10 URLs), hashtag_count
- **Por que serve pro FPM2:** comportamento real da audiência BR (sem reels = menos bot, mais honest). Detecta trends antes do Meta Ads.
- **Pitfall:** scraping público é frágil (pode ser bloqueado). Fallback DDG.

### 16. Pinterest Trends 🟡
- **O que captura:** Pins trending + intenção visual (lifestyle/demographics femininos)
- **Auth:** `none` (scraping via DuckDuckGo site:)
- **Endpoint:** `https://www.pinterest.com/search/pins/?q=<keyword>`
- **O que extrai:**
  - Top pins BR (pin_id, url, description)
  - Audience signal: female_audience_pct_estimate (60%+), is_lifestyle_niche, intent_signal
- **Por que serve pro FPM2:** Pinterest tem audiência 60%+ feminina + alto LTV em nichos lifestyle (skincare, moda, casa, família). Insights de copy visual.

### 17. YouTube Comments 🟢 (requer YOUTUBE_API_KEY)
- **O que captura:** Comentários reais de vídeos trending = copy direto do público
- **Auth:** `apiKey` (YOUTUBE_API_KEY)
- **Endpoint:** `https://www.googleapis.com/youtube/v3/commentThreads`
- **Helpers:**
  - `youtube_search_videos(keyword)` — encontra video_id por keyword
  - `youtube_comments(video_id)` — extrai comentários + análise
- **O que extrai:**
  - Top comentários (author, text, likes)
  - **Questions** (perguntas explícitas — copy hooks perfeitos)
  - **Pain phrases** (regex: "não consigo", "tentei", "como faço", "frustrado")
  - Audience signal: total_likes, has_objections, engagement_rate
- **Por que serve pro FPM2:** copy direto da boca do público + objeções reais pra FAQ. **A FONTE MAIS VALIOSA PRA COPY**.

### 18. Medium tags 🟡
- **O que captura:** Artigos long-form por keyword = audiência educada/high-ticket
- **Auth:** `none` (scraping público)
- **Endpoint:** `https://medium.com/search?q=<keyword>`
- **O que extrai:**
  - Top stories (título, url, reading_time_min)
  - Audience signal: is_long_form_intent, avg_reading_time_min, has_high_claps, audience_quality
- **Por que serve pro FPM2:** Medium = audiência que LÊ + é educada = alta propensão a pagar (R$197+). Bom pra nichos educação/negoócios.

### 19. Substack 🟡
- **O que captura:** Newsletters por nicho = audiência pagante premium
- **Auth:** `none` (scraping via DDG)
- **Endpoint:** `https://substack.com/search/<keyword>`
- **O que extrai:**
  - Publications (subdomain, title, url)
  - Audience signal: is_high_ltv_niche, audience_quality=premium, monetization_potential=high
- **Por que serve pro FPM2:** Substack = audiência que **paga assinatura** = LTV alto. Bom pra high-ticket.

### 20. 4chan 🟢
- **O que captura:** Threads em boards underground = nichos virgens
- **Auth:** `none` (API JSON oficial)
- **Endpoint:** `https://a.4cdn.org/<board>/catalog.json`
- **Boards disponíveis (24):** g (tech), v (games), a (anime), biz (business), fit (fitness), adv (advice), mlp, mu (music), lit (literature), sci, his, int, ck (food), diy, x (paranormal), tg, sp, news, trv, out, toy, wsg
- **O que extrai:**
  - Threads por board (title, replies, images, last_modified, url)
  - Top keywords (palavras mais frequentes nos títulos)
  - **Audience signal: is_virgin_niche** (< 5 resultados = pouca concorrência)
  - Total replies (sinal de tração)
- **Por que serve pro FPM2:** 4chan é o **melhor detector de nichos virgens** (underground topics). Se um board ativo fala sobre o tema, mercado existe mas concorrênc

### Helper `_mock_data(source, keyword, count)` — fallback padrão

Todas as fontes compartilham fallback mockado se scraping/API falhar, retornando `__warning__` no payload.
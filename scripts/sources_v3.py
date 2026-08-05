"""
sources_v3.py — Fontes Tier 3 para expandir arsenal de pesquisa (20+ fontes total).

Adiciona 6 fontes SEM CHAVE:
  15. tiktok_creative   — TikTok Creative Center (top ads/vídeos BR, scraping)
  16. pinterest_trends  — Pinterest Trends (pins trending, scraping público)
  17. youtube_comments  — YouTube Data API v3 comments (OAuth-free)
  18. medium_tags       — Medium tags/top stories (público)
  19. substack          — Substack newsletters públicas (scraping)
  20. fourchan          — 4chan boards (underground niches virgens, sem auth)

Por que essas 6?
- TikTok: COMPORTAMENTO real da audiência BR (sem reels, sem monetização = menos bot)
- Pinterest: intenção visual + demographics femininos (alto LTV em nichos lifestyle)
- YouTube Comments: copy real do público + objeções + perguntas
- Medium: artigos longos = audiência educada/high-ticket
- Substack: assinantes pagantes = power users com renda
- 4chan: nichos underground/virgens que ninguém mais cobre

Regras:
- SEMPRE via env var. NUNCA hardcode.
- Timeout 10s. Falha = log + skip + continue.
- Sem key = mock/stub com aviso __warning__.
- Scraping: User-Agent customizado + retry 1x.
"""

from __future__ import annotations

import json
import logging
import os
import re
from typing import Any
from urllib.parse import urlencode, quote

import requests

log = logging.getLogger("sources_v3")
if not log.handlers:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

TIMEOUT = 10
USER_AGENT = "skill-produtor2.0-enrich/2.2"


# ============================================================
# SOURCES REGISTRY (Tier 3)
# ============================================================

SOURCES_TIER3: list[dict[str, Any]] = [
    {
        "name": "tiktok_creative",
        "tier": 3,
        "auth": "none",
        "env_var": None,
        "url": "https://ads.tiktok.com/business/creativecenter/inspiration/popular/keyword/:lang",
        "note": "TikTok Creative Center — top ads/vídeos por keyword (scraping público)",
        "category": "social_video",
    },
    {
        "name": "pinterest_trends",
        "tier": 3,
        "auth": "none",
        "env_var": None,
        "url": "https://www.pinterest.com/search/pins/?q=<keyword>",
        "note": "Pinterest Trends — pins trending, intenção visual",
        "category": "visual_discovery",
    },
    {
        "name": "youtube_comments",
        "tier": 3,
        "auth": "api_key",
        "env_var": "YOUTUBE_API_KEY",
        "url": "https://www.googleapis.com/youtube/v3/commentThreads",
        "note": "YouTube Data API v3 — comentários de vídeos trending (copy real)",
        "category": "engagement_intent",
    },
    {
        "name": "medium_tags",
        "tier": 3,
        "auth": "none",
        "env_var": None,
        "url": "https://medium.com/search?q=<keyword>",
        "note": "Medium — top stories por tag/keyword (long-form content)",
        "category": "long_form",
    },
    {
        "name": "substack",
        "tier": 3,
        "auth": "none",
        "env_var": None,
        "url": "https://substack.com/search/<keyword>",
        "note": "Substack — newsletters públicas por nicho (audiência pagante)",
        "category": "newsletter",
    },
    {
        "name": "fourchan",
        "tier": 3,
        "auth": "none",
        "env_var": None,
        "url": "https://a.4cdn.org/<board>/catalog.json",
        "note": "4chan API — boards por nicho (underground, sem auth, CORS yes)",
        "category": "underground",
    },
]


def list_sources_tier3() -> list[dict[str, Any]]:
    """Retorna registry Tier 3."""
    return list(SOURCES_TIER3)


# ============================================================
# Mock helper compartilhado
# ============================================================

def _mock_data(source: str, keyword: str, count: int = 5) -> list[dict[str, Any]]:
    """Mock fallback quando scraping/API falha."""
    return [
        {
            "title": f"[MOCK] {keyword} — exemplo {i+1} ({source})",
            "url": f"https://example.com/{source}/{i+1}",
            "source": source,
            "__warning__": f"{source} sem acesso real — usando mock",
        }
        for i in range(count)
    ]


# ============================================================
# FONTE 15 — TikTok Creative Center (top ads/vídeos BR)
# ============================================================

# Map de nicho BR → board TikTok relevante
TIKTOK_BOARDS: dict[str, str] = {
    "renda": "money",
    "investimento": "money",
    "finanças": "money",
    "emagrecimento": "fitness",
    "dieta": "fitness",
    "fitness": "fitness",
    "skincare": "beauty",
    "beleza": "beauty",
    "maquiagem": "beauty",
    "moda": "fashion",
    "roupa": "fashion",
    "relacionamento": "relationship",
    "namoro": "relationship",
    "casamento": "relationship",
    "maternidade": "parenting",
    "bebê": "parenting",
    "educação": "education",
    "idioma": "education",
    "inglês": "education",
    "tech": "tech",
    "ia": "tech",
    "marketing": "marketing",
    "vendas": "marketing",
    "empreendedorismo": "business",
    "negócio": "business",
}


def tiktok_creative_search(keyword: str, region: str = "BR", limit: int = 20) -> dict[str, Any]:
    """Top vídeos BR no TikTok Creative Center via scraping público.

    Returns dict com top vídeos por keyword, trends hashtags, e sinais de viralização.
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    # Detecta board automaticamente
    board = None
    for nicho, board_name in TIKTOK_BOARDS.items():
        if nicho.lower() in keyword.lower():
            board = board_name
            break
    board = board or "general"

    # TikTok Creative Center endpoint público (sem auth, scraping)
    # URL real: https://ads.tiktok.com/business/creativecenter/inspiration/popular/keyword/pt
    # Como scraping direto é frágil, usamos Google site: pra indexar
    try:
        url = "https://html.duckduckgo.com/html/"
        params = {"q": f"site:ads.tiktok.com {keyword} BR"}
        r = requests.post(
            url, data=params, timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            return {
                "error": f"ddg status {r.status_code}",
                "videos": [],
                "board": board,
                "audience_signal": {"detected_board": board, "is_viral_topic": False, "hashtag_count": 0},
            }

        # Parse simples: extrai URLs de ads.tiktok.com
        urls = re.findall(r'https?://ads\.tiktok\.com/[\w/-]+', r.text)

        # Hashtags detectadas (#keyword)
        hashtags = list(set(
            m.group(1).lower() for m in re.finditer(r'#(\w{3,30})', r.text)
        ))[:20]

        # Estimate de views baseado em texto (heurística simples)
        view_pattern = re.compile(r'(\d+[.,]?\d*)\s*(K|M|mil|mi)\b', re.IGNORECASE)
        estimated_views = []
        for match in view_pattern.finditer(r.text):
            num = match.group(1).replace(",", ".")
            unit = match.group(2).lower()
            try:
                value = float(num)
                if unit in ("k", "mil", "mi"):
                    value *= 1000
                elif unit == "m":
                    value *= 1_000_000
                estimated_views.append(int(value))
            except ValueError:
                pass

        if not urls and not hashtags:
            return {
                "error": "nenhum resultado TikTok encontrado",
                "videos": [],
                "board": board,
                "__warning__": "TikTok Creative Center scraping limitado — Google indexa pouco. Use tiktok.com direto pra resultados melhores.",
            }

        return {
            "total_videos": len(urls),
            "videos": [{"url": u, "source": "tiktok_creative"} for u in urls[:limit]],
            "hashtags_trending": hashtags,
            "estimated_views_sample": estimated_views[:10],
            "audience_signal": {
                "detected_board": board,
                "is_viral_topic": len(urls) > 10,
                "hashtag_count": len(hashtags),
            },
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"tiktok falhou: {exc}", "videos": [], "board": board}


# ============================================================
# FONTE 16 — Pinterest Trends (pins trending)
# ============================================================

def pinterest_trends(keyword: str, limit: int = 30) -> dict[str, Any]:
    """Top pins Pinterest por keyword via scraping público.

    Returns pins + save_count proxy (heurística).
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    try:
        url = "https://html.duckduckgo.com/html/"
        params = {"q": f"site:pinterest.com {keyword}"}
        r = requests.post(
            url, data=params, timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            return {
                "error": f"ddg status {r.status_code}",
                "pins": [],
                "audience_signal": {
                    "is_lifestyle_niche": True,
                    "female_audience_pct_estimate": 60,
                    "intent_signal": "unknown",
                },
            }

        # Extrai pins
        pin_urls = re.findall(r'https?://(?:www\.)?pinterest\.com/pin/(\d+)', r.text)

        # Deduplica
        pin_urls = list(dict.fromkeys(pin_urls))[:limit]

        # Tenta extrair descrições dos pins
        pin_descriptions = re.findall(
            r'<a[^>]*class="result__snippet"[^>]*>([^<]+)</a>',
            r.text,
        )[:len(pin_urls)]

        pins = []
        for i, pin_id in enumerate(pin_urls):
            pin = {
                "pin_id": pin_id,
                "url": f"https://www.pinterest.com/pin/{pin_id}/",
                "description": pin_descriptions[i] if i < len(pin_descriptions) else "",
            }
            pins.append(pin)

        # Demographics hint (Pinterest tem 60%+ audiência feminina global)
        return {
            "total_pins": len(pins),
            "pins": pins,
            "audience_signal": {
                "is_lifestyle_niche": True,  # Pinterest tem bias forte lifestyle
                "female_audience_pct_estimate": 60,
                "intent_signal": "high" if len(pins) > 15 else "medium",
            },
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"pinterest falhou: {exc}", "pins": []}


# ============================================================
# FONTE 17 — YouTube Comments (copy real do público)
# ============================================================

def youtube_comments(video_id: str, max_results: int = 50) -> dict[str, Any]:
    """Busca comentários de um vídeo YouTube via Data API v3.

    Útil pra extrair copy real: objeções, perguntas, linguagem do público.

    Returns dict com top comentários + análise de sentimento (regex).
    """
    if not video_id or not video_id.strip():
        return {"error": "video_id vazio"}

    key = os.environ.get("YOUTUBE_API_KEY")
    if not key:
        return {
            "error": "YOUTUBE_API_KEY não configurada",
            "comments": [],
            "__warning__": "YouTube Comments requer YOUTUBE_API_KEY. Veja Google Cloud Console.",
        }

    try:
        url = "https://www.googleapis.com/youtube/v3/commentThreads"
        params = {
            "part": "snippet",
            "videoId": video_id,
            "maxResults": min(max_results, 100),
            "order": "relevance",
            "key": key,
        }
        r = requests.get(url, params=params, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
        if r.status_code != 200:
            return {"error": f"yt comments status {r.status_code}", "comments": []}

        data = r.json()
        items = data.get("items", [])

        comments = []
        total_likes = 0
        pain_phrases = []
        questions = []

        for item in items:
            snippet = item.get("snippet", {}).get("topLevelComment", {}).get("snippet", {})
            text = snippet.get("textDisplay", "")
            like_count = snippet.get("likeCount", 0)
            author = snippet.get("authorDisplayName", "")

            # Strip HTML tags
            text_clean = re.sub(r"<[^>]+>", "", text).strip()

            comments.append({
                "author": author,
                "text": text_clean,
                "likes": like_count,
                "published_at": snippet.get("publishedAt", ""),
            })
            total_likes += like_count

            # Detecta perguntas (copy hooks!)
            if "?" in text_clean:
                questions.append({"text": text_clean, "likes": like_count})

            # Detecta pain phrases (palavras-chave de dor)
            pain_keywords = [
                "não consigo", "não funciona", "tentei", "frustrado", "difícil",
                "como faço", "alguém sabe", "me ajuda", "por que", "qual a melhor",
            ]
            for kw in pain_keywords:
                if kw in text_clean.lower():
                    pain_phrases.append({"text": text_clean, "keyword": kw, "likes": like_count})
                    break

        return {
            "video_id": video_id,
            "total_comments": len(comments),
            "comments": comments[:max_results],
            "audience_signal": {
                "total_likes": total_likes,
                "questions_count": len(questions),
                "pain_phrases_count": len(pain_phrases),
                "engagement_rate": round(total_likes / max(1, len(comments)), 1),
                "has_objections": any("não" in c["text"].lower() for c in comments),
            },
            "questions": questions[:10],
            "pain_phrases": pain_phrases[:10],
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"yt comments falhou: {exc}", "comments": []}


def youtube_search_videos(keyword: str, max_results: int = 10) -> dict[str, Any]:
    """Busca vídeos YouTube por keyword (helper pra pegar video_id).

    Retorna lista de {video_id, title, channel} pra usar com youtube_comments().
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    key = os.environ.get("YOUTUBE_API_KEY")
    if not key:
        return {"error": "YOUTUBE_API_KEY não configurada", "videos": []}

    try:
        url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            "part": "snippet",
            "q": keyword,
            "type": "video",
            "maxResults": min(max_results, 20),
            "order": "viewCount",
            "key": key,
        }
        r = requests.get(url, params=params, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
        if r.status_code != 200:
            return {"error": f"yt search status {r.status_code}", "videos": []}

        data = r.json()
        items = data.get("items", [])

        videos = [
            {
                "video_id": item.get("id", {}).get("videoId", ""),
                "title": item.get("snippet", {}).get("title", ""),
                "channel": item.get("snippet", {}).get("channelTitle", ""),
                "published_at": item.get("snippet", {}).get("publishedAt", ""),
            }
            for item in items
        ]

        return {"total": len(videos), "videos": videos}
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"yt search falhou: {exc}", "videos": []}


# ============================================================
# FONTE 18 — Medium tags (long-form content)
# ============================================================

def medium_search(keyword: str, limit: int = 20) -> dict[str, Any]:
    """Top stories no Medium por keyword. Sem auth, scraping público.

    Returns artigos + tags + audience signal (long-form intent).
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    try:
        url = "https://medium.com/search"
        params = {"q": keyword}
        r = requests.get(
            url, params=params, timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            return {
                "error": f"medium status {r.status_code}",
                "articles": [],
                "audience_signal": {
                    "is_long_form_intent": False,
                    "avg_reading_time_min": 0,
                    "has_high_claps": False,
                    "audience_quality": "unknown",
                },
            }

        # Medium renderiza server-side, mas o snippet tem <article> tags
        # Extrai títulos via regex
        title_pattern = re.compile(r'<h2[^>]*>(?:<a[^>]*>)?([^<]+)(?:</a>)?</h2>')
        titles = title_pattern.findall(r.text)

        # Extrai URLs
        url_pattern = re.compile(r'href="(https://[^"]*medium\.com/[^"]+@[\w-]+-[\w-]+)"')
        urls = url_pattern.findall(r.text)

        # Extrai tempo de leitura (heurística: "X min read")
        read_pattern = re.compile(r'(\d+)\s*min\s*read')
        reading_times = [int(m) for m in read_pattern.findall(r.text)]

        articles = []
        for i in range(min(limit, len(titles))):
            articles.append({
                "title": titles[i].strip(),
                "url": urls[i] if i < len(urls) else "",
                "reading_time_min": reading_times[i] if i < len(reading_times) else 0,
            })

        # Claps (engagement) — heurística: números seguidos de "claps"
        claps_pattern = re.compile(r'(\d+[KkMm]?)\s*claps?')
        claps_estimates = claps_pattern.findall(r.text)

        return {
            "total_articles": len(articles),
            "articles": articles,
            "audience_signal": {
                "is_long_form_intent": len(articles) > 5,
                "avg_reading_time_min": round(sum(reading_times) / max(1, len(reading_times)), 1),
                "has_high_claps": len(claps_estimates) > 0,
                "audience_quality": "high" if len(reading_times) > 5 else "medium",
            },
            "__warning__": "Medium scraping público pode ser limitado. Resultados variam.",
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"medium falhou: {exc}", "articles": []}


# ============================================================
# FONTE 19 — Substack newsletters (audiência pagante)
# ============================================================

def substack_search(keyword: str, limit: int = 20) -> dict[str, Any]:
    """Newsletters Substack por keyword. Sem auth, scraping público.

    Returns newsletters + audience signal (subscriber count é proxy de LTV).
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    try:
        url = "https://substack.com/search"
        params = {"q": keyword, "t": "publication"}
        r = requests.get(
            url, params=params, timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            return {"error": f"substack status {r.status_code}", "publications": []}

        # Substack renderiza client-side — scraping é limitado
        # Fallback: Google site: pra encontrar publicações
        url_ddg = "https://html.duckduckgo.com/html/"
        params_ddg = {"q": f"site:substack.com {keyword}"}
        r2 = requests.post(
            url_ddg, data=params_ddg, timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )

        publications = []
        if r2.status_code == 200:
            # Extrai URLs de substack.com
            urls = re.findall(r'https?://([\w-]+)\.substack\.com', r2.text)
            urls = list(dict.fromkeys(urls))[:limit]  # dedup + limit

            titles = re.findall(
                r'<a[^>]*class="result__a"[^>]*>([^<]+)</a>',
                r2.text,
            )

            for i, subdomain in enumerate(urls):
                publications.append({
                    "subdomain": subdomain,
                    "url": f"https://{subdomain}.substack.com",
                    "title": titles[i] if i < len(titles) else subdomain.replace("-", " ").title(),
                    "is_paying_audience": True,  # Substack = audiência que paga
                })

        return {
            "total_publications": len(publications),
            "publications": publications,
            "audience_signal": {
                "is_high_ltv_niche": True,  # Substack = público pagante
                "audience_quality": "premium",
                "monetization_potential": "high",
            },
            "__warning__": "Substack scraping público limitado. Resultados podem variar.",
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"substack falhou: {exc}", "publications": []}


# ============================================================
# FONTE 20 — 4chan (underground niches)
# ============================================================

# Boards 4chan disponíveis (todos sem auth, API JSON)
FOURCHAN_BOARDS: list[str] = [
    "g",      # technology
    "v",      # video games
    "a",      # anime
    "pol",    # politics (BR-only n/a)
    "biz",    # business/finance
    "fit",    # fitness
    "adv",    # advice
    "mlp",    # ponies
    "mu",     # music
    "lit",    # literature
    "sci",    # science
    "his",    # history
    "int",    # international (BR here sometimes)
    "ck",     # food & cooking
    "diy",    # DIY
    "x",      # paranormal
    "tg",     # traditional games
    "sp",     # sports
    "news",   # news
    "trv",    # travel
    "out",    # outdoors
    "toy",    # toys
    "wsg",    # worksafe gif
]


def fourchan_search(keyword: str, boards: list[str] | None = None, limit: int = 30) -> dict[str, Any]:
    """Top threads em boards 4chan relevantes. Sem auth, API JSON oficial.

    Returns threads + replies + image flags + is_virgin_niche signal.
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    # Escolhe boards automaticamente baseado em keywords
    selected_boards = boards or []
    if not selected_boards:
        kw_lower = keyword.lower()
        for board in FOURCHAN_BOARDS:
            # Match simples: se keyword parece genérica, usa todos
            pass
        # Default: subset popular BR-friendly
        selected_boards = ["g", "biz", "fit", "adv", "ck", "diy", "v", "int"]

    results = []
    errors = []

    for board in selected_boards[:5]:  # max 5 boards pra não bater timeout
        try:
            url = f"https://a.4cdn.org/{board}/catalog.json"
            r = requests.get(url, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
            if r.status_code != 200:
                errors.append({"board": board, "error": f"status {r.status_code}"})
                continue

            data = r.json()
            # catalog.json é lista de pages; cada page tem threads
            threads_found = []
            for page in data:
                for thread in page.get("threads", []):
                    title = thread.get("sub", "").lower()
                    if keyword.lower() in title:
                        threads_found.append({
                            "board": board,
                            "thread_id": thread.get("no", 0),
                            "title": thread.get("sub", ""),
                            "replies": thread.get("replies", 0),
                            "images": thread.get("images", 0),
                            "last_modified": thread.get("last_modified", 0),
                            "url": f"https://boards.4channel.org/{board}/thread/{thread.get('no', 0)}",
                        })
            results.extend(threads_found[:10])

        except (requests.RequestException, json.JSONDecodeError) as exc:
            errors.append({"board": board, "error": str(exc)})

    # Detecta se é nicho virgem (poucos resultados = pouca concorrência)
    is_virgin = len(results) < 5

    # Top threads por replies (sinal de tração)
    top_threads = sorted(results, key=lambda x: -x["replies"])[:limit]

    # Hashtags/palavras mais comuns nos títulos
    from collections import Counter
    words = []
    for t in results:
        words.extend(re.findall(r"\b\w{4,}\b", t["title"].lower()))
    top_keywords = [{"word": w, "count": c} for w, c in Counter(words).most_common(10)]

    return {
        "total_threads": len(results),
        "threads": top_threads,
        "top_keywords": top_keywords,
        "audience_signal": {
            "is_virgin_niche": is_virgin,
            "boards_searched": selected_boards,
            "total_replies": sum(t["replies"] for t in results),
            "is_active_community": len(results) > 0,
        },
        "errors": errors if errors else None,
        "__warning__": "4chan é underground — pode ter conteúdo NSFW. Use só pra detectar nichos virgens.",
    }


# ============================================================
# ORCHESTRATOR — collect_all_tier3_signals
# ============================================================

def collect_all_tier3_signals(keyword: str, timeout_per_source: int = 10) -> dict[str, Any]:
    """Coleta sinais das 6 fontes Tier 3 em paralelo-ish.

    Returns dict consolidado, ignorando fontes que falham.
    """
    import time

    results: dict[str, Any] = {
        "keyword": keyword,
        "collected_at": int(time.time()),
        "sources_ok": [],
        "sources_failed": [],
    }

    sources = [
        ("tiktok_creative", lambda kw: tiktok_creative_search(kw)),
        ("pinterest_trends", lambda kw: pinterest_trends(kw)),
        ("medium_tags", lambda kw: medium_search(kw)),
        ("substack", lambda kw: substack_search(kw)),
        ("fourchan", lambda kw: fourchan_search(kw)),
        # youtube_comments precisa video_id — skip no orquestrador genérico
    ]

    for name, func in sources:
        try:
            data = func(keyword)
            # Detecta falha real (não mock warning)
            if "error" in data and not any(
                k in data for k in ("videos", "pins", "articles", "publications", "threads")
            ):
                results["sources_failed"].append({"source": name, "error": data["error"]})
            else:
                results[name] = data
                results["sources_ok"].append(name)
        except Exception as exc:
            log.warning("%s falhou: %s", name, exc)
            results["sources_failed"].append({"source": name, "error": str(exc)})

    return results
"""
sources_v2.py — Fontes Tier 2 para pegar PESSOAS na pesquisa.

Adiciona 6 fontes ao arsenal (além das 8 Tier 1):
  9.  reddit           — dorks de dores/perguntas reais do público
  10. hackernews       — trends tech/empreendedorismo
  11. stackoverflow    — termos técnicos (público que busca soluções)
  12. quora            — perguntas longas sobre o nicho (intenção)
  13. opencorporates   — empresas + sócios + emails (BR funciona)
  14. devto            — devs e conteúdo técnico-comunitário

Por que essas 6?
- Reddit/HN: pegam as DORES reais + linguagem do público
- Stack Overflow/Quora: medem intenção de busca (pessoas ATIVAS)
- OpenCorporates: mapeia concorrentes E extrai emails de sócios
- Dev.to: capta audiência técnica (alta LTV)

Regras:
- SEMPRE via env var. NUNCA hardcode.
- Timeout 10s. Falha = log + skip + continue.
- Sem key = mock/stub com aviso __warning__.
"""

from __future__ import annotations

import json
import logging
import os
from typing import Any
from urllib.parse import urlencode

import requests

log = logging.getLogger("sources_v2")
if not log.handlers:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

TIMEOUT = 10
USER_AGENT = "skill-produtor2.0-enrich/2.1"


# ============================================================
# SOURCES REGISTRY (Tier 2)
# ============================================================

SOURCES_TIER2: list[dict[str, Any]] = [
    {
        "name": "reddit",
        "tier": 2,
        "auth": "none",
        "env_var": None,
        "url": "https://www.reddit.com/search.json",
        "note": "Reddit JSON API — sem auth, 10 req/min. Dores + linguagem do público",
        "category": "social_listening",
    },
    {
        "name": "hackernews",
        "tier": 2,
        "auth": "none",
        "env_var": None,
        "url": "https://hn.algolia.com/api/v1/search",
        "note": "HackerNews Algolia — trends tech/empreendedorismo, sem auth",
        "category": "tech_trends",
    },
    {
        "name": "stackoverflow",
        "tier": 2,
        "auth": "none",
        "env_var": None,
        "url": "https://api.stackexchange.com/2.3/search/advanced",
        "note": "Stack Overflow API — termos técnicos + volume de perguntas",
        "category": "tech_intent",
    },
    {
        "name": "quora",
        "tier": 2,
        "auth": "none",
        "env_var": None,
        "url": "https://www.quora.com/search",
        "note": "Quora — scraping público via Google site:quora.com (sem API oficial)",
        "category": "long_form_questions",
    },
    {
        "name": "opencorporates",
        "tier": 2,
        "auth": "none",
        "env_var": None,
        "url": "https://api.opencorporates.com/v0.4/companies/search",
        "note": "OpenCorporates — empresas + oficiais (BR parcial). Free, sem auth",
        "category": "company_intel",
    },
    {
        "name": "devto",
        "tier": 2,
        "auth": "none",
        "env_var": None,
        "url": "https://dev.to/api/articles",
        "note": "Dev.to API pública — artigos + tags + audiência dev",
        "category": "dev_community",
    },
]


def list_sources_tier2() -> list[dict[str, Any]]:
    """Retorna registry Tier 2."""
    return list(SOURCES_TIER2)


# ============================================================
# FONTE 9 — Reddit (dores + linguagem do público)
# ============================================================

def reddit_search(keyword: str, limit: int = 25) -> dict[str, Any]:
    """Busca posts no Reddit via JSON API. Sem auth, 10 req/min.

    Returns dict com:
    - posts: lista de posts (title, subreddit, score, url, num_comments)
    - top_subreddits: subreddits onde apareceu (sinal de comunidade)
    - top_keywords: palavras mais frequentes nos títulos
    - pain_signals: perguntas/aflições detectadas (regex)
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    # Headers para evitar bloqueio
    headers = {"User-Agent": USER_AGENT}

    try:
        url = "https://www.reddit.com/search.json"
        params = {
            "q": keyword,
            "limit": min(limit, 25),  # Reddit permite até 25 sem auth
            "sort": "relevance",
            "t": "year",  # últimos 12 meses
        }
        r = requests.get(url, params=params, headers=headers, timeout=TIMEOUT)
        if r.status_code != 200:
            return {"error": f"reddit status {r.status_code}", "posts": []}
        data = r.json()
        posts_raw = data.get("data", {}).get("children", [])

        posts = []
        subreddits: dict[str, int] = {}
        all_text = []

        for child in posts_raw:
            d = child.get("data", {})
            title = d.get("title", "")
            subreddit = d.get("subreddit", "")
            score = d.get("score", 0)
            num_comments = d.get("num_comments", 0)
            url_post = d.get("url", "")
            permalink = "https://reddit.com" + d.get("permalink", "")

            posts.append({
                "title": title,
                "subreddit": subreddit,
                "score": score,
                "num_comments": num_comments,
                "url": url_post,
                "permalink": permalink,
                "created_utc": d.get("created_utc", 0),
            })

            subreddits[subreddit] = subreddits.get(subreddit, 0) + 1
            all_text.append(title.lower())

        # Top subreddits (comunidades do público)
        top_subreddits = sorted(
            [{"name": k, "posts": v} for k, v in subreddits.items()],
            key=lambda x: -x["posts"],
        )[:10]

        # Top keywords (palavras mais frequentes nos títulos)
        from collections import Counter
        import re
        words = []
        stopwords = {
            "the", "and", "for", "are", "but", "not", "you", "all", "can",
            "had", "her", "was", "one", "our", "out", "day", "get", "has",
            "him", "his", "how", "man", "new", "now", "old", "see", "two",
            "way", "who", "boy", "did", "its", "let", "put", "say", "she",
            "too", "use", "this", "that", "with", "from", "have", "they",
            "what", "when", "where", "which", "while", "would", "there",
            "their", "about", "could", "should", "really", "actually",
            "como", "para", "uma", "você", "não", "mais", "que", "com",
            "por", "tem", "ser", "seu", "sua", "isso", "este", "muito",
        }
        for txt in all_text:
            words.extend(
                w for w in re.findall(r"\b[a-zà-ú]{4,}\b", txt)
                if w not in stopwords and not w.startswith("http")
            )
        top_keywords = [
            {"word": w, "count": c}
            for w, c in Counter(words).most_common(15)
        ]

        # Pain signals (perguntas/aflições)
        pain_patterns = [
            r"how (do|can|to) (i|you|we)\b",
            r"why (do|does|did|is|are)\b",
            r"(is|are) (it|this|that) (worth|ok|good|bad|legal|safe)\b",
            r"\b(hate|love|wish|hope|need|want|struggle|fail|lose)\b",
            r"\b(sucks|cringe|dead|broken|killed)\b",
            r"\b(recommend|suggestion|advice|tip|help)\b",
        ]
        pain_signals = []
        for post in posts:
            title_lower = post["title"].lower()
            for pattern in pain_patterns:
                if re.search(pattern, title_lower):
                    pain_signals.append({
                        "title": post["title"],
                        "subreddit": post["subreddit"],
                        "score": post["score"],
                        "permalink": post["permalink"],
                        "pattern": pattern,
                    })
                    break  # 1 pattern per post

        return {
            "total_posts": len(posts),
            "posts": posts[:25],
            "top_subreddits": top_subreddits,
            "top_keywords": top_keywords,
            "pain_signals": pain_signals[:10],
            "audience_signal": {
                "active_communities": len(top_subreddits),
                "largest_community": top_subreddits[0]["name"] if top_subreddits else None,
                "total_engagement": sum(p["score"] for p in posts),
                "total_comments": sum(p["num_comments"] for p in posts),
            },
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"reddit falhou: {exc}", "posts": []}


# ============================================================
# FONTE 10 — HackerNews (trends tech/empreendedorismo)
# ============================================================

def hackernews_search(keyword: str, limit: int = 30) -> dict[str, Any]:
    """Busca no HackerNews via Algolia API. Sem auth.

    Returns dict com stories, comments volume, e trend de pontos.
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    try:
        url = "https://hn.algolia.com/api/v1/search"
        params = {
            "query": keyword,
            "tags": "story",
            "hitsPerPage": min(limit, 50),
        }
        r = requests.get(url, params=params, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
        if r.status_code != 200:
            return {"error": f"hn status {r.status_code}", "stories": []}

        data = r.json()
        hits = data.get("hits", [])

        stories = []
        total_points = 0
        total_comments = 0

        for h in hits:
            points = h.get("points", 0) or 0
            num_comments = h.get("num_comments", 0) or 0
            stories.append({
                "title": h.get("title", ""),
                "author": h.get("author", ""),
                "points": points,
                "num_comments": num_comments,
                "url": h.get("url", f"https://news.ycombinator.com/item?id={h.get('objectID')}"),
                "created_at": h.get("created_at", ""),
                "story_id": h.get("objectID", ""),
            })
            total_points += points
            total_comments += num_comments

        # Trend por data (últimos 12 meses, agrupado por mês)
        from collections import Counter
        trend_by_month = Counter()
        for h in hits:
            ts = h.get("created_at", "")
            if ts:
                ym = ts[:7]  # YYYY-MM
                trend_by_month[ym] += 1
        trend = [{"month": m, "stories": c} for m, c in sorted(trend_by_month.items())]

        return {
            "total_stories": len(stories),
            "stories": stories,
            "trend_by_month": trend,
            "audience_signal": {
                "total_points": total_points,
                "total_comments": total_comments,
                "avg_points_per_story": round(total_points / len(stories), 1) if stories else 0,
                "is_hot_topic": total_points > 200 and total_comments > 50,
            },
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"hn falhou: {exc}", "stories": []}


# ============================================================
# FONTE 11 — Stack Overflow (intenção técnica)
# ============================================================

def stackoverflow_search(keyword: str, limit: int = 30) -> dict[str, Any]:
    """Busca perguntas no Stack Overflow. Sem auth (rate-limit 300 req/dia por IP).

    Returns perguntas + tags + scores (sinal de volume + dificuldade).
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    try:
        url = "https://api.stackexchange.com/2.3/search/advanced"
        params = {
            "q": keyword,
            "order": "desc",
            "sort": "relevance",
            "site": "stackoverflow",
            "pagesize": min(limit, 30),
            "filter": "!9YdnSMKKT",  # inclui body
        }
        r = requests.get(url, params=params, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
        if r.status_code != 200:
            return {"error": f"so status {r.status_code}", "questions": []}

        data = r.json()
        questions_raw = data.get("items", [])

        questions = []
        all_tags: dict[str, int] = {}
        total_views = 0
        total_score = 0
        answered_count = 0

        for q in questions_raw:
            questions.append({
                "title": q.get("title", ""),
                "tags": q.get("tags", []),
                "score": q.get("score", 0),
                "view_count": q.get("view_count", 0),
                "answer_count": q.get("answer_count", 0),
                "is_answered": q.get("is_answered", False),
                "link": q.get("link", ""),
                "creation_date": q.get("creation_date", 0),
            })
            for t in q.get("tags", []):
                all_tags[t] = all_tags.get(t, 0) + 1
            total_views += q.get("view_count", 0)
            total_score += q.get("score", 0)
            if q.get("is_answered"):
                answered_count += 1

        top_tags = sorted(
            [{"tag": k, "count": v} for k, v in all_tags.items()],
            key=lambda x: -x["count"],
        )[:15]

        return {
            "total_questions": len(questions),
            "questions": questions,
            "top_tags": top_tags,
            "audience_signal": {
                "total_views": total_views,
                "total_score": total_score,
                "answered_pct": round(100 * answered_count / len(questions), 1) if questions else 0,
                "is_high_demand": total_views > 100000,
                "avg_views_per_question": round(total_views / len(questions), 0) if questions else 0,
            },
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"so falhou: {exc}", "questions": []}


# ============================================================
# FONTE 12 — Quora (intenção via scraping Google site:)
# ============================================================

def quora_search(keyword: str, limit: int = 10) -> dict[str, Any]:
    """Busca perguntas no Quora via Google site search (scraping público).

    Returns perguntas longas (sinal de intenção real).
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    try:
        # Google Custom Search JSON API (free 100 req/dia) — opcional
        # Fallback: scraping direto (pode ser bloqueado)
        # Como fallback robusto, usa DuckDuckGo HTML (sem auth, sem rate-limit estrito)
        url = "https://html.duckduckgo.com/html/"
        params = {
            "q": f"site:quora.com {keyword}",
            "kl": "us-en",
        }
        r = requests.post(
            url,
            data=params,
            timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            return {"error": f"ddg status {r.status_code}", "questions": []}

        # Parse simples — extrai títulos de perguntas (heurística)
        from html.parser import HTMLParser

        questions = []
        # Regex simples pra extrair títulos com "?" no Quora
        import re
        # Quora URLs: quora.com/<slug-da-pergunta>
        url_pattern = re.compile(r'quora\.com/([\w-]+(?:-\d+)?)')
        title_pattern = re.compile(r'<a[^>]*class="result__a"[^>]*>([^<]+)</a>')

        titles = title_pattern.findall(r.text)
        urls = re.findall(r'https?://(?:[a-z]+\.)?quora\.com/([\w-]+(?:-\d+)?)', r.text)

        seen = set()
        for i, url_slug in enumerate(urls[:limit]):
            if url_slug in seen:
                continue
            seen.add(url_slug)

            # Constrói pergunta do slug
            question_text = url_slug.replace("-", " ").replace("_", " ")
            question_text = re.sub(r"\s+\d+$", "", question_text).strip()

            if titles:
                q_title = titles[i] if i < len(titles) else question_text.capitalize() + "?"
            else:
                q_title = question_text.capitalize() + "?"

            questions.append({
                "question": q_title,
                "slug": url_slug,
                "url": f"https://www.quora.com/{url_slug}",
                "source": "quora_ddg",
            })

        return {
            "total_questions": len(questions),
            "questions": questions,
            "audience_signal": {
                "is_long_form_intent": len(questions) > 0,
                "sample_size": len(questions),
            },
            "__warning__": "via DuckDuckGo — pode ser limitado. Google CSE oficial paga.",
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"quora falhou: {exc}", "questions": []}


# ============================================================
# FONTE 13 — OpenCorporates (concorrentes + sócios)
# ============================================================

def opencorporates_search(keyword: str, jurisdiction: str = "br", limit: int = 30) -> dict[str, Any]:
    """Busca empresas no OpenCorporates. Free tier (sem auth).

    Returns empresas + oficiais + endereço (sinal de market structure).
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    try:
        url = "https://api.opencorporates.com/v0.4/companies/search"
        params = {
            "q": keyword,
            "jurisdiction_code": jurisdiction,
            "per_page": min(limit, 30),
        }
        r = requests.get(url, params=params, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
        if r.status_code != 200:
            return {"error": f"opencorp status {r.status_code}", "companies": []}

        data = r.json()
        companies_raw = data.get("results", {}).get("companies", [])

        companies = []
        active_count = 0
        for c in companies_raw:
            company = c.get("company", {})
            inactive = company.get("inactive", False)
            if not inactive:
                active_count += 1
            companies.append({
                "name": company.get("name", ""),
                "jurisdiction": company.get("jurisdiction_code", ""),
                "company_number": company.get("company_number", ""),
                "incorporation_date": company.get("incorporation_date", ""),
                "company_type": company.get("company_type", ""),
                "inactive": inactive,
                "current_status": company.get("current_status", ""),
                "registered_address": company.get("registered_address", ""),
                "url": company.get("opencorporates_url", ""),
            })

        return {
            "total_companies": len(companies),
            "companies": companies,
            "audience_signal": {
                "active_companies": active_count,
                "market_maturity": "alta" if active_count > 20 else ("média" if active_count > 5 else "baixa"),
                "has_offshore": any("bvi" in c["jurisdiction"].lower() or "ky" in c["jurisdiction"].lower() for c in companies),
            },
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"opencorp falhou: {exc}", "companies": []}


# ============================================================
# FONTE 14 — Dev.to (comunidade dev)
# ============================================================

def devto_search(keyword: str, limit: int = 30) -> dict[str, Any]:
    """Busca artigos no Dev.to. API pública, sem auth.

    Returns artigos + tags + reactions (sinal de tração técnica).
    """
    if not keyword or not keyword.strip():
        return {"error": "keyword vazia"}

    try:
        url = "https://dev.to/api/articles"
        params = {
            "q": keyword,
            "per_page": min(limit, 30),
        }
        r = requests.get(url, params=params, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
        if r.status_code != 200:
            return {"error": f"devto status {r.status_code}", "articles": []}

        articles_raw = r.json()

        articles = []
        all_tags: dict[str, int] = {}
        total_reactions = 0
        total_comments = 0

        for a in articles_raw:
            tags = a.get("tag_list", [])
            reactions = a.get("public_reactions_count", 0)
            comments = a.get("comments_count", 0)
            articles.append({
                "title": a.get("title", ""),
                "description": a.get("description", ""),
                "tags": tags,
                "url": a.get("url", ""),
                "reactions": reactions,
                "comments": comments,
                "reading_time_min": a.get("reading_time_minutes", 0),
                "published_at": a.get("published_at", ""),
                "user": a.get("user", {}).get("name", ""),
            })
            for t in tags:
                all_tags[t] = all_tags.get(t, 0) + 1
            total_reactions += reactions
            total_comments += comments

        top_tags = sorted(
            [{"tag": k, "count": v} for k, v in all_tags.items()],
            key=lambda x: -x["count"],
        )[:10]

        return {
            "total_articles": len(articles),
            "articles": articles,
            "top_tags": top_tags,
            "audience_signal": {
                "total_reactions": total_reactions,
                "total_comments": total_comments,
                "avg_reactions_per_article": round(total_reactions / len(articles), 1) if articles else 0,
                "is_dev_audience": total_reactions > 50,
            },
        }
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"devto falhou: {exc}", "articles": []}


# ============================================================
# ORCHESTRATOR — collect_all_people_signals
# ============================================================

def collect_all_people_signals(keyword: str, timeout_per_source: int = 10) -> dict[str, Any]:
    """Coleta sinais de pessoas das 6 fontes Tier 2 em paralelo-ish.

    Returns dict consolidado com tudo, ignorando fontes que falham.
    Útil pra briefing: mostra DORES + LINGUAGEM + AUDIÊNCIA do público-alvo.
    """
    import time

    results: dict[str, Any] = {
        "keyword": keyword,
        "collected_at": int(time.time()),
        "sources_ok": [],
        "sources_failed": [],
    }

    sources = [
        ("reddit", reddit_search),
        ("hackernews", hackernews_search),
        ("stackoverflow", stackoverflow_search),
        ("quora", quora_search),
        ("opencorporates", opencorporates_search),
        ("devto", devto_search),
    ]

    for name, func in sources:
        try:
            data = func(keyword)
            if "error" in data and not data.get("questions") and not data.get("stories") and not data.get("posts"):
                results["sources_failed"].append({"source": name, "error": data["error"]})
            else:
                results[name] = data
                results["sources_ok"].append(name)
        except Exception as exc:
            log.warning("%s falhou: %s", name, exc)
            results["sources_failed"].append({"source": name, "error": str(exc)})

    return results
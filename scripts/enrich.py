"""
enrich.py — Orquestrador de inteligência de mercado (8 fontes Tier 1).

Coleta sinais de:
  1. pytrends      (Google Trends BR)
  2. brasilapi     (CNPJ / CEP / IBGE / Feriados)
  3. receitaws     (CNPJ lookup — fallback)
  4. kdp_intelligence (demand/competition/revenue de nicho ebook)
  5. youtube       (Data API v3 trending BR)
  6. gnews         (volume de notícias 90d)
  7. google_books  (livros BR-PT sobre nicho)
  8. domainsdb     (domínios registrados com keyword)

Regras:
 - SEMPRE via env var (os.environ). NUNCA hardcode key.
 - Timeout 10s por request. Falha = log + skip + continue.
 - Sem key configurada = retorna mock/stub com aviso __warning__.
 - briefing() nunca crasha; sempre retorna sources_ok + sources_failed.
"""

from __future__ import annotations

import json
import logging
import os
import time
from typing import Any, Callable

import requests

log = logging.getLogger("enrich")
if not log.handlers:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

TIMEOUT = 10  # segundos
USER_AGENT = "skill-produtor2.0-enrich/1.0"


# ============================================================
# SOURCES REGISTRY
# ============================================================

SOURCES: list[dict[str, Any]] = [
    {
        "name": "pytrends",
        "tier": 1,
        "auth": "none",
        "env_var": None,
        "url": "https://trends.google.com.br",
        "note": "Google Trends BR — sem API; usa lib pytrends",
    },
    {
        "name": "brasilapi",
        "tier": 1,
        "auth": "none",
        "env_var": None,
        "url": "https://brasilapi.com.br/api/cnpj/v1/{cnpj}",
        "note": "CNPJ/CEP/IBGE/Feriados BR — público, CORS yes",
    },
    {
        "name": "receitaws",
        "tier": 1,
        "auth": "none",
        "env_var": None,
        "url": "https://receitaws.com.br/v1/cnpj/{cnpj}",
        "note": "CNPJ lookup — rate-limit 3/min",
    },
    {
        "name": "kdp_intelligence",
        "tier": 1,
        "auth": "none",
        "env_var": None,
        "url": "https://kdp-intelligence-api.vercel.app/api/score",
        "note": "Demand/competition/revenue de nicho ebook",
    },
    {
        "name": "youtube",
        "tier": 1,
        "auth": "api_key",
        "env_var": "YOUTUBE_API_KEY",
        "url": "https://www.googleapis.com/youtube/v3/search",
        "note": "Data API v3 — trending BR + search",
    },
    {
        "name": "gnews",
        "tier": 1,
        "auth": "api_key",
        "env_var": "GNEWS_API_KEY",
        "url": "https://gnews.io/api/v4/search",
        "note": "Volume de notícias 90d — free 100 req/dia",
    },
    {
        "name": "google_books",
        "tier": 1,
        "auth": "none",
        "env_var": None,
        "url": "https://www.googleapis.com/books/v1/volumes",
        "note": "Livros BR-PT sobre nicho",
    },
    {
        "name": "domainsdb",
        "tier": 1,
        "auth": "none",
        "env_var": None,
        "url": "https://api.domainsdb.info/v1/domains/search",
        "note": "Domínios .com/.br/etc registrados com keyword",
    },
]


def list_sources() -> list[dict[str, Any]]:
    """Retorna a registry com 8 fontes Tier 1 e seus metadados."""
    return list(SOURCES)


def _safe_call(func: Callable, *args, **kwargs) -> dict[str, Any]:
    """Wrap qualquer call: nunca propaga exceção; retorna {error, ...}."""
    try:
        return func(*args, **kwargs)
    except Exception as exc:
        log.warning("fonte %s falhou: %s", getattr(func, "__name__", "?"), exc)
        return {"error": str(exc), "__warning__": "fonte falhou e foi pulada"}


def _days_ago(days: int) -> str:
    from datetime import datetime, timedelta, timezone
    return (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")


# ============================================================
# FONTE 1 — brasilapi  (CNPJ / CEP / IBGE / Feriados)
# ============================================================

def lookup_cnpj(cnpj: str) -> dict[str, Any]:
    """Consulta CNPJ na BrasilAPI. Fallback ReceitaWS se falhar."""
    cnpj = (cnpj or "").replace(".", "").replace("/", "").replace("-", "").strip()
    if not cnpj or len(cnpj) != 14:
        return {"error": "cnpj inválido", "cnpj": cnpj}

    url = f"https://brasilapi.com.br/api/cnpj/v1/{cnpj}"
    try:
        r = requests.get(url, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
        if r.status_code == 200:
            data = r.json()
            data["__source__"] = "brasilapi"
            return data
        # 404 = CNPJ não existe; tenta ReceitaWS
        if r.status_code == 404:
            return _lookup_cnpj_receitaws(cnpj)
        return {"error": f"brasilapi status {r.status_code}", "cnpj": cnpj}
    except (requests.RequestException, json.JSONDecodeError) as exc:
        log.warning("brasilapi falhou: %s — tentando ReceitaWS", exc)
        return _lookup_cnpj_receitaws(cnpj)


def _lookup_cnpj_receitaws(cnpj: str) -> dict[str, Any]:
    """Fallback ReceitaWS — rate-limit 3/min."""
    url = f"https://receitaws.com.br/v1/cnpj/{cnpj}"
    try:
        r = requests.get(url, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
        if r.status_code == 200:
            data = r.json()
            # Normaliza campo para casar com brasilapi
            if "nome" in data and "razao_social" not in data:
                data["razao_social"] = data["nome"]
            data["__source__"] = "receitaws"
            return data
        if r.status_code == 429:
            return {"error": "receitaws rate-limit (3/min)", "cnpj": cnpj}
        return {"error": f"receitaws status {r.status_code}", "cnpj": cnpj}
    except (requests.RequestException, json.JSONDecodeError) as exc:
        return {"error": f"receitaws falhou: {exc}", "cnpj": cnpj}


# ============================================================
# STUBS — implementação nos próximos commits
# ============================================================

def discover(keyword: str) -> dict[str, Any]:
    """Stub inicial — implementação completa nos próximos commits."""
    return {"keyword": keyword, "status": "stub"}


def briefing(keyword: str) -> dict[str, Any]:
    """Stub inicial — implementação completa nos próximos commits."""
    return {
        "keyword": keyword or "",
        "generated_at": int(time.time()),
        "sources_ok": [],
        "sources_failed": [],
        "data": {},
        "scores": {"score": 0, "verdict": "❌", "signals": []},
    }


# ============================================================
# FONTE 2 — GNews
# ============================================================

def search_news(keyword: str, days: int = 90, lang: str = "pt", country: str = "BR") -> list[dict[str, Any]]:
    """Busca artigos no GNews. Mock se GNEWS_API_KEY ausente."""
    key = os.environ.get("GNEWS_API_KEY")
    if not key:
        return _mock_articles(keyword, "gnews")

    params = {
        "q": keyword,
        "lang": lang,
        "country": country,
        "max": 10,
        "from": _days_ago(days),
        "token": key,
    }
    try:
        r = requests.get(
            "https://gnews.io/api/v4/search",
            params=params,
            timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            log.warning("gnews status %s", r.status_code)
            return _mock_articles(keyword, "gnews")
        data = r.json()
        return [
            {
                "title": a.get("title", ""),
                "url": a.get("url", ""),
                "source": a.get("source", {}).get("name", ""),
                "publishedAt": a.get("publishedAt", ""),
            }
            for a in data.get("articles", [])
        ]
    except (requests.RequestException, json.JSONDecodeError) as exc:
        log.warning("gnews falhou: %s", exc)
        return _mock_articles(keyword, "gnews")


def _mock_articles(keyword: str, source: str) -> list[dict[str, Any]]:
    """Mock fallback — sem chave, retorna 3 artigos stub."""
    return [
        {
            "title": f"[MOCK] {keyword} — artigo demonstrativo 1 ({source})",
            "url": f"https://example.com/{source}/1",
            "source": source,
            "publishedAt": "2024-01-01T00:00:00Z",
            "__warning__": f"{source} sem API key — usando mock",
        },
        {
            "title": f"[MOCK] {keyword} — artigo demonstrativo 2 ({source})",
            "url": f"https://example.com/{source}/2",
            "source": source,
            "publishedAt": "2024-01-02T00:00:00Z",
            "__warning__": f"{source} sem API key — usando mock",
        },
        {
            "title": f"[MOCK] {keyword} — artigo demonstrativo 3 ({source})",
            "url": f"https://example.com/{source}/3",
            "source": source,
            "publishedAt": "2024-01-03T00:00:00Z",
            "__warning__": f"{source} sem API key — usando mock",
        },
    ]


# ============================================================
# FONTE 3 — Domainsdb
# ============================================================

def domains_with_keyword(keyword: str) -> int:
    """Conta domínios registrados cuja keyword aparece. Mock se falhar."""
    try:
        r = requests.get(
            "https://api.domainsdb.info/v1/domains/search",
            params={"domain": keyword, "limit": 50},
            timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            return 0
        data = r.json()
        return len(data.get("domains", []))
    except (requests.RequestException, json.JSONDecodeError) as exc:
        log.warning("domainsdb falhou: %s", exc)
        return 0


# ============================================================
# FONTE 4 — KDP Intelligence (nicho ebook)
# ============================================================

def kdp_score(keyword: str) -> dict[str, Any]:
    """Score de nicho para ebook — demand/competition/revenue."""
    try:
        r = requests.get(
            "https://kdp-intelligence-api.vercel.app/api/score",
            params={"keyword": keyword},
            timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code == 200:
            data = r.json()
            data.setdefault("score", data.get("score", 0))
            data.setdefault("competition", data.get("competition", "unknown"))
            data.setdefault("revenue_potential", data.get("revenue_potential", 0))
            return data
        return _kdp_mock(keyword)
    except (requests.RequestException, json.JSONDecodeError) as exc:
        log.warning("kdp falhou: %s", exc)
        return _kdp_mock(keyword)


def _kdp_mock(keyword: str) -> dict[str, Any]:
    """Heurística mock — quando API off, calcula score barato."""
    keyword_len = len(keyword)
    base = 50 if 5 <= keyword_len <= 20 else 30
    return {
        "score": base,
        "competition": "medium" if base >= 50 else "high",
        "revenue_potential": base * 10,
        "keyword": keyword,
        "__warning__": "kdp-intelligence offline — mock heurístico",
    }


# ============================================================
# FONTE 5 — YouTube Data API v3
# ============================================================

def youtube_trending(region: str = "BR", category: str | None = None, max_results: int = 10) -> list[dict[str, Any]]:
    """Trending youtube de uma região. Mock se YOUTUBE_API_KEY ausente."""
    key = os.environ.get("YOUTUBE_API_KEY")
    if not key:
        return _mock_videos(category, "youtube")

    params: dict[str, Any] = {
        "part": "snippet",
        "chart": "mostPopular",
        "regionCode": region,
        "maxResults": max_results,
        "key": key,
    }
    if category:
        params["videoCategoryId"] = category
    try:
        r = requests.get(
            "https://www.googleapis.com/youtube/v3/videos",
            params=params,
            timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            return _mock_videos(category, "youtube")
        data = r.json()
        return [
            {
                "title": v.get("snippet", {}).get("title", ""),
                "channel": v.get("snippet", {}).get("channelTitle", ""),
                "publishedAt": v.get("snippet", {}).get("publishedAt", ""),
                "videoId": v.get("id", ""),
            }
            for v in data.get("items", [])
        ]
    except (requests.RequestException, json.JSONDecodeError) as exc:
        log.warning("youtube falhou: %s", exc)
        return _mock_videos(category, "youtube")


def _mock_videos(category: str | None, source: str) -> list[dict[str, Any]]:
    """Mock — sem chave."""
    cat = category or "geral"
    return [
        {
            "title": f"[MOCK] Vídeo trending {cat} 1 ({source})",
            "channel": "MockChannel",
            "publishedAt": "2024-01-01T00:00:00Z",
            "videoId": "mock1",
            "__warning__": f"{source} sem API key — usando mock",
        },
        {
            "title": f"[MOCK] Vídeo trending {cat} 2 ({source})",
            "channel": "MockChannel",
            "publishedAt": "2024-01-02T00:00:00Z",
            "videoId": "mock2",
            "__warning__": f"{source} sem API key — usando mock",
        },
    ]


# ============================================================
# FONTE 6 — Google Books (livros BR-PT)
# ============================================================

def books_count(keyword: str, lang: str = "pt") -> int:
    """Quantos livros existem sobre o tema. Mock se falhar."""
    try:
        r = requests.get(
            "https://www.googleapis.com/books/v1/volumes",
            params={"q": keyword, "langRestrict": lang, "maxResults": 40},
            timeout=TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            return 0
        data = r.json()
        return data.get("totalItems", 0)
    except (requests.RequestException, json.JSONDecodeError) as exc:
        log.warning("google_books falhou: %s", exc)
        return 0


# ============================================================
# FONTE 7 — PyTrends (Google Trends BR)
# ============================================================

def trends_curve(keyword: str, geo: str = "BR", days: int = 90) -> dict[str, Any]:
    """Curva de interesse do Google Trends. Mock se pytrends ausente."""
    try:
        from pytrends.request import TrendReq  # type: ignore
    except ImportError:
        return _trends_mock(keyword)

    try:
        pt = TrendReq(hl="pt-BR", tz=0, timeout=(10, 25))
        tf = _timeframe_for_days(days)
        pt.build_payload([keyword], cat=0, timeframe=tf, geo=geo)
        df = pt.interest_over_time()
        if df is None or df.empty:
            return {"keyword": keyword, "data": [], "average": 0, "error": "pytrends vazio"}
        values = df[keyword].tolist()
        avg = sum(values) / max(len(values), 1)
        return {
            "keyword": keyword,
            "geo": geo,
            "days": days,
            "average": round(avg, 1),
            "peak": max(values) if values else 0,
            "data": values,
        }
    except Exception as exc:
        log.warning("pytrends falhou: %s", exc)
        return _trends_mock(keyword)


def _timeframe_for_days(days: int) -> str:
    """Mapeia dias -> timeframe pytrends (limite 90d para hourly)."""
    if days <= 7:
        return "now 7-d"
    if days <= 30:
        return "today 1-m"
    if days <= 90:
        return "today 3-m"
    if days <= 365:
        return "today 12-m"
    return "today 5-y"


def _trends_mock(keyword: str) -> dict[str, Any]:
    """Mock — pytrends não instalado ou offline."""
    return {
        "keyword": keyword,
        "average": 50,
        "peak": 100,
        "data": [],
        "__warning__": "pytrends não disponível — mock",
    }


# ============================================================
# FONTE 8 — Discover (kit combinado)
# ============================================================

def discover(keyword: str) -> dict[str, Any]:
    """Coleta rápida das 8 fontes — usadas por /pesquisar-nicho."""
    return {
        "keyword": keyword,
        "trends": _safe_call(trends_curve, keyword, geo="BR", days=90),
        "gnews": _safe_call(search_news, keyword, days=90),
        "domainsdb": _safe_call(domains_with_keyword, keyword),
        "kdp": _safe_call(kdp_score, keyword),
        "youtube": _safe_call(youtube_trending, region="BR"),
        "books": _safe_call(books_count, keyword, lang="pt"),
    }


# ============================================================
# ORQUESTRADOR — briefing()
# ============================================================

def briefing(keyword: str) -> dict[str, Any]:
    """Briefing consolidado para alimentar /criar-lowticket e /AGENTE-COPY.

    Nunca crasha. Retorna sources_ok + sources_failed para diagnóstico.
    """
    payload: dict[str, Any] = {
        "keyword": keyword or "",
        "generated_at": int(time.time()),
        "sources_ok": [],
        "sources_failed": [],
        "data": {},
        "scores": {},
    }

    if not keyword or not keyword.strip():
        payload["sources_failed"] = [
            {"source": "todas", "error": "keyword vazia"},
        ]
        return payload

    # Coleta
    collectors: list[tuple[str, Callable]] = [
        ("pytrends", lambda: trends_curve(keyword)),
        ("gnews", lambda: search_news(keyword, days=90)),
        ("domainsdb", lambda: domains_with_keyword(keyword)),
        ("kdp_intelligence", lambda: kdp_score(keyword)),
        ("youtube", lambda: youtube_trending(region="BR")),
        ("google_books", lambda: books_count(keyword, lang="pt")),
        ("brasilapi", lambda: lookup_cnpj("00000000000191")),
        ("receitaws", lambda: _lookup_cnpj_receitaws("00000000000191")),
    ]

    for name, func in collectors:
        try:
            data = func()
            if isinstance(data, dict) and "error" in data:
                payload["sources_failed"].append({"source": name, "error": data["error"]})
            else:
                payload["sources_ok"].append(name)
                payload["data"][name] = data
        except Exception as exc:
            payload["sources_failed"].append({"source": name, "error": str(exc)})

    # Scoring consolidado
    payload["scores"] = _compute_scores(payload["data"])

    return payload


def _compute_scores(data: dict[str, Any]) -> dict[str, Any]:
    """Heurística de scoring — combina sinais em 1 veredito."""
    score = 0
    signals: list[str] = []

    # PyTrends: média > 30 = calor
    pt = data.get("pytrends", {})
    if isinstance(pt, dict) and pt.get("average", 0) >= 30:
        score += 25
        signals.append("google_trends_quente")

    # GNews: >= 5 artigos = cobertura
    gn = data.get("gnews", [])
    if isinstance(gn, list) and len(gn) >= 5:
        score += 20
        signals.append("midia_cobertura_alta")

    # Domainsdb: >= 10 domínios = ecossistema ativo
    dom = data.get("domainsdb", 0)
    if isinstance(dom, int) and dom >= 10:
        score += 15
        signals.append("ecossistema_ativo")

    # KDP: score >= 50 = bom
    kdp = data.get("kdp_intelligence", {})
    if isinstance(kdp, dict) and kdp.get("score", 0) >= 50:
        score += 20
        signals.append("kdp_viavel")

    # YouTube: >= 5 vídeos trending
    yt = data.get("youtube", [])
    if isinstance(yt, list) and len(yt) >= 5:
        score += 10
        signals.append("youtube_audiencia_ativa")

    # Google Books: >= 10 livros = literatura
    books = data.get("google_books", 0)
    if isinstance(books, int) and books >= 10:
        score += 10
        signals.append("bibliografia_existente")

    if score >= 70:
        verdict = "🔥🔥🔥"
    elif score >= 50:
        verdict = "🔥🔥"
    elif score >= 30:
        verdict = "🔥"
    else:
        verdict = "❌"

    return {
        "score": score,
        "verdict": verdict,
        "signals": signals,
    }


# ============================================================
# CLI
# ============================================================

def main() -> int:
    """Entry point CLI: python -m scripts.enrich <keyword>"""
    import argparse
    parser = argparse.ArgumentParser(description="Coleta briefing de mercado")
    parser.add_argument("keyword", help="palavra-chave do nicho")
    parser.add_argument("--json", action="store_true", help="imprime JSON cru")
    args = parser.parse_args()

    result = briefing(args.keyword)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        verdict = result.get("scores", {}).get("verdict", "?")
        print(f"\nNICHO: {args.keyword}")
        print(f"VEREDICTO: {verdict}")
        print(f"FONTES OK: {len(result['sources_ok'])}/{len(result['sources_ok']) + len(result['sources_failed'])}")
        print(f"  OK: {', '.join(result['sources_ok']) or 'nenhuma'}")
        print(f"  FALHAS: {', '.join(s['source'] for s in result['sources_failed']) or 'nenhuma'}")
        print(f"\n→ Salvar briefing completo em: operacoes/lowticket/swipe/pesquisas/{args.keyword.replace(' ', '-')}.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

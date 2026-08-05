"""
TDD tests for scripts/enrich.py — market research orchestrator.

Cobre 8 fontes gratuitas + briefing consolidado.
Padrão RED -> GREEN -> REFACTOR.
"""

import os
import json
from pathlib import Path

import pytest

# Marca o caminho do repo
ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"

# Garante que scripts/ é importável
import sys
sys.path.insert(0, str(SCRIPTS_DIR))


# RED 1 — smoke import
def test_enrich_module_imports():
    """scripts/enrich.py existe, é importável e expõe discover + briefing."""
    import enrich
    assert hasattr(enrich, "discover"), "enrich deve expor função discover(keyword)"
    assert hasattr(enrich, "briefing"), "enrich deve expor função briefing(keyword)"


# RED 2 — registry de fontes
def test_list_sources_returns_eight_sources():
    """list_sources() retorna 8 fontes Tier 1 com metadados."""
    from enrich import list_sources
    sources = list_sources()
    assert isinstance(sources, list)
    assert len(sources) == 8, f"esperado 8 fontes, recebeu {len(sources)}"
    names = {s["name"] for s in sources}
    expected = {
        "pytrends",
        "brasilapi",
        "receitaws",
        "kdp_intelligence",
        "youtube",
        "gnews",
        "google_books",
        "domainsdb",
    }
    assert names == expected, f"faltando fontes: {expected - names}"
    for s in sources:
        assert "auth" in s, f"{s['name']} sem campo auth"
        assert "env_var" in s, f"{s['name']} sem campo env_var"


# RED 3 — BrasilAPI CNPJ
def test_lookup_cnpj_returns_dict_or_error_marker():
    """lookup_cnpj() chama brasilapi.com.br; sucesso devolve dict, falha devolve dict com erro."""
    from enrich import lookup_cnpj
    # CNPJ da Petrobras (público, BrasilAPI sempre serve)
    cnpj = "33000167000101"
    result = lookup_cnpj(cnpj)
    assert isinstance(result, dict)
    # Se sucesso, deve ter razao_social OU cnpj
    if "error" not in result:
        assert "razao_social" in result or "cnpj" in result


# RED 4 — GNews
def test_search_news_returns_list():
    """search_news(keyword, days) retorna lista de artigos (mockada se sem key)."""
    from enrich import search_news
    # Sem GNEWS_API_KEY configurada, a função deve retornar mock ou []
    articles = search_news("emagrecimento", days=90)
    assert isinstance(articles, list)
    # Cada artigo (real ou mock) é dict com title/url
    for art in articles:
        assert isinstance(art, dict)
        assert "title" in art
        assert "url" in art


# RED 5 — Domainsdb
def test_domains_with_keyword_returns_int():
    """domains_with_keyword(keyword) retorna int com contagem (mock se falhar)."""
    from enrich import domains_with_keyword
    count = domains_with_keyword("renda extra")
    assert isinstance(count, int)
    assert count >= 0


# RED 6 — KDP Intelligence
def test_kdp_score_returns_dict():
    """kdp_score(keyword) retorna dict com score/competition/revenue."""
    from enrich import kdp_score
    score = kdp_score("receitas low carb")
    assert isinstance(score, dict)
    # Resultado real ou mock sempre tem estas chaves
    assert "score" in score
    assert "competition" in score
    assert "revenue_potential" in score


# RED 7 — YouTube trending BR
def test_youtube_trending_returns_list():
    """youtube_trending(region='BR') retorna lista de vídeos (mock se sem key)."""
    from enrich import youtube_trending
    videos = youtube_trending(region="BR", category="education")
    assert isinstance(videos, list)
    for v in videos:
        assert isinstance(v, dict)
        assert "title" in v


# RED 8 — Google Books
def test_books_count_returns_int():
    """books_count(keyword, lang='pt') retorna int."""
    from enrich import books_count
    count = books_count("emagrecimento", lang="pt")
    assert isinstance(count, int)
    assert count >= 0


# RED 9 — PyTrends
def test_trends_curve_returns_dict():
    """trends_curve(keyword, geo='BR', days=90) retorna dict com série temporal."""
    from enrich import trends_curve
    curve = trends_curve("emagrecimento", geo="BR", days=90)
    assert isinstance(curve, dict)
    # Sempre contém pelo menos 'data' (lista) e 'average' (float) ou fallback
    assert "data" in curve or "average" in curve or "error" in curve


# RED 10 — Briefing orquestrador
def test_briefing_returns_full_payload(monkeypatch):
    """briefing(keyword) orquestra 8 fontes, nunca crasha, retorna sources_ok/failed."""
    from enrich import briefing

    # Forçar modo mock (sem dependência externa)
    monkeypatch.delenv("GNEWS_API_KEY", raising=False)
    monkeypatch.delenv("YOUTUBE_API_KEY", raising=False)

    payload = briefing("emagrecimento")
    assert isinstance(payload, dict)
    assert "keyword" in payload
    assert payload["keyword"] == "emagrecimento"
    assert "sources_ok" in payload
    assert "sources_failed" in payload
    assert isinstance(payload["sources_ok"], list)
    assert isinstance(payload["sources_failed"], list)
    # Pelo menos 1 fonte OK (mesmo que mock)
    assert len(payload["sources_ok"]) >= 1, "nenhuma fonte OK — orquestrador falhou"


def test_briefing_never_crashes_on_garbage_keyword():
    """briefing('') ou briefing(None) não deve levantar exceção."""
    from enrich import briefing
    # Deve devolver payload, mesmo que vazio
    payload = briefing("")
    assert isinstance(payload, dict)
    assert "sources_ok" in payload
    assert "sources_failed" in payload

"""TDD tests for sources_v2.py — Tier 2 fontes (pegar pessoas na pesquisa)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from sources_v2 import (  # noqa: E402
    collect_all_people_signals,
    devto_search,
    hackernews_search,
    list_sources_tier2,
    opencorporates_search,
    quora_search,
    reddit_search,
    stackoverflow_search,
)


# ============================================================
# REGISTRY
# ============================================================

class TestSourcesTier2Registry:
    def test_list_sources_returns_six(self):
        sources = list_sources_tier2()
        assert len(sources) == 6

    def test_all_have_required_fields(self):
        for s in list_sources_tier2():
            assert "name" in s
            assert "tier" in s
            assert s["tier"] == 2
            assert "auth" in s
            assert "url" in s
            assert "category" in s


# ============================================================
# REDDIT
# ============================================================

class TestReddit:
    def test_reddit_returns_structure_or_error(self):
        result = reddit_search("renda extra")
        # Pode falhar (rate-limit, sem internet) — mas estrutura OK
        assert isinstance(result, dict)
        assert "posts" in result or "error" in result

    def test_reddit_empty_keyword(self):
        result = reddit_search("")
        assert "error" in result

    def test_reddit_whitespace_keyword(self):
        result = reddit_search("   ")
        assert "error" in result

    def test_reddit_limit_capped(self):
        # Não crashar com limit absurdo
        result = reddit_search("python", limit=1000)
        assert isinstance(result, dict)


# ============================================================
# HACKERNEWS
# ============================================================

class TestHackerNews:
    def test_hn_returns_structure(self):
        result = hackernews_search("python")
        assert isinstance(result, dict)
        assert "stories" in result or "error" in result

    def test_hn_empty_keyword(self):
        result = hackernews_search("")
        assert "error" in result

    def test_hn_has_audience_signal(self):
        result = hackernews_search("AI")
        if "stories" in result:
            assert "audience_signal" in result


# ============================================================
# STACKOVERFLOW
# ============================================================

class TestStackOverflow:
    def test_so_returns_structure(self):
        result = stackoverflow_search("python list")
        assert isinstance(result, dict)
        assert "questions" in result or "error" in result

    def test_so_empty_keyword(self):
        result = stackoverflow_search("")
        assert "error" in result

    def test_so_has_top_tags(self):
        result = stackoverflow_search("javascript")
        if "questions" in result:
            assert "top_tags" in result
            assert isinstance(result["top_tags"], list)


# ============================================================
# QUORA (via DuckDuckGo)
# ============================================================

class TestQuora:
    def test_quora_returns_structure(self):
        result = quora_search("como ganhar dinheiro")
        assert isinstance(result, dict)
        assert "questions" in result or "error" in result

    def test_quora_empty_keyword(self):
        result = quora_search("")
        assert "error" in result

    def test_quora_has_warning(self):
        result = quora_search("investimentos")
        assert "__warning__" in result or "error" in result


# ============================================================
# OPENCORPORATES
# ============================================================

class TestOpenCorporates:
    def test_opencorp_returns_structure(self):
        result = opencorporates_search("tecnologia")
        assert isinstance(result, dict)
        assert "companies" in result or "error" in result

    def test_opencorp_empty_keyword(self):
        result = opencorporates_search("")
        assert "error" in result

    def test_opencorp_br_jurisdiction(self):
        # BR funciona sem key (testa se API aceita)
        result = opencorporates_search("tecnologia", jurisdiction="br")
        assert isinstance(result, dict)


# ============================================================
# DEV.TO
# ============================================================

class TestDevTo:
    def test_devto_returns_structure(self):
        result = devto_search("python")
        assert isinstance(result, dict)
        assert "articles" in result or "error" in result

    def test_devto_empty_keyword(self):
        result = devto_search("")
        assert "error" in result

    def test_devto_has_audience_signal(self):
        result = devto_search("javascript")
        if "articles" in result:
            assert "audience_signal" in result


# ============================================================
# ORCHESTRATOR
# ============================================================

class TestCollectAll:
    def test_orchestrator_returns_consolidated(self):
        result = collect_all_people_signals("python")
        assert "keyword" in result
        assert "sources_ok" in result
        assert "sources_failed" in result
        # Sempre tem collected_at
        assert "collected_at" in result

    def test_orchestrator_never_crashes_on_garbage(self):
        for kw in ["", " ", "123", "!@#"]:
            result = collect_all_people_signals(kw)
            assert isinstance(result, dict)

    def test_orchestrator_tracks_sources(self):
        result = collect_all_people_signals("AI")
        # Pelo menos 1 source ok ou failed tracking
        assert isinstance(result["sources_ok"], list)
        assert isinstance(result["sources_failed"], list)
"""TDD tests for sources_v3.py — Tier 3 fontes (TikTok, Pinterest, YT Comments, Medium, Substack, 4chan)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from sources_v3 import (  # noqa: E402
    collect_all_tier3_signals,
    fourchan_search,
    list_sources_tier3,
    medium_search,
    pinterest_trends,
    substack_search,
    tiktok_creative_search,
    youtube_comments,
    youtube_search_videos,
)


# ============================================================
# REGISTRY
# ============================================================

class TestSourcesTier3Registry:
    def test_list_sources_returns_six(self):
        sources = list_sources_tier3()
        assert len(sources) == 6

    def test_all_have_required_fields(self):
        for s in list_sources_tier3():
            assert "name" in s
            assert "tier" in s
            assert s["tier"] == 3
            assert "auth" in s
            assert "url" in s
            assert "category" in s


# ============================================================
# TIKTOK
# ============================================================

class TestTikTokCreative:
    def test_returns_structure(self):
        result = tiktok_creative_search("renda extra")
        assert isinstance(result, dict)
        # Pode ter erro (scraping frágil), mas estrutura OK
        assert "videos" in result or "error" in result

    def test_empty_keyword(self):
        result = tiktok_creative_search("")
        assert "error" in result

    def test_detects_board_for_nicho(self):
        result = tiktok_creative_search("emagrecimento rapido")
        assert isinstance(result, dict)
        # board detectado
        assert "audience_signal" in result


# ============================================================
# PINTEREST
# ============================================================

class TestPinterest:
    def test_returns_structure(self):
        result = pinterest_trends("skincare natural")
        assert isinstance(result, dict)
        assert "pins" in result or "error" in result

    def test_empty_keyword(self):
        result = pinterest_trends("")
        assert "error" in result

    def test_has_audience_signal(self):
        result = pinterest_trends("receitas")
        if "pins" in result:
            assert "audience_signal" in result
            # Pinterest tem bias feminino forte
            assert result["audience_signal"]["female_audience_pct_estimate"] >= 50


# ============================================================
# YOUTUBE COMMENTS
# ============================================================

class TestYouTubeComments:
    def test_empty_video_id(self):
        result = youtube_comments("")
        assert "error" in result

    def test_no_api_key_returns_warning(self):
        # Sem YOUTUBE_API_KEY, retorna warning (sem crashar)
        import os
        old = os.environ.pop("YOUTUBE_API_KEY", None)
        try:
            result = youtube_comments("dQw4w9WgXcQ")
            assert "__warning__" in result or "error" in result
        finally:
            if old:
                os.environ["YOUTUBE_API_KEY"] = old

    def test_search_videos_empty(self):
        result = youtube_search_videos("")
        assert "error" in result

    def test_search_videos_no_key(self):
        import os
        old = os.environ.pop("YOUTUBE_API_KEY", None)
        try:
            result = youtube_search_videos("python tutorial")
            assert "error" in result
        finally:
            if old:
                os.environ["YOUTUBE_API_KEY"] = old


# ============================================================
# MEDIUM
# ============================================================

class TestMedium:
    def test_returns_structure(self):
        result = medium_search("investimentos")
        assert isinstance(result, dict)
        assert "articles" in result or "error" in result

    def test_empty_keyword(self):
        result = medium_search("")
        assert "error" in result

    def test_has_long_form_signal(self):
        result = medium_search("AI")
        if "articles" in result:
            assert "audience_signal" in result


# ============================================================
# SUBSTACK
# ============================================================

class TestSubstack:
    def test_returns_structure(self):
        result = substack_search("finanças pessoais")
        assert isinstance(result, dict)
        assert "publications" in result or "error" in result

    def test_empty_keyword(self):
        result = substack_search("")
        assert "error" in result

    def test_signals_paying_audience(self):
        result = substack_search("investimentos")
        if "publications" in result:
            assert result["audience_signal"]["is_high_ltv_niche"] is True


# ============================================================
# 4CHAN
# ============================================================

class TestFourChan:
    def test_returns_structure(self):
        result = fourchan_search("investimentos")
        assert isinstance(result, dict)
        assert "threads" in result or "error" in result

    def test_empty_keyword(self):
        result = fourchan_search("")
        assert "error" in result

    def test_detects_virgin_niche(self):
        # Keyword esquisita deve retornar is_virgin = True
        result = fourchan_search("zxcvbnm12345xyz")
        if "threads" in result:
            assert "audience_signal" in result
            assert "is_virgin_niche" in result["audience_signal"]


# ============================================================
# ORCHESTRATOR
# ============================================================

class TestCollectAllTier3:
    def test_returns_consolidated(self):
        result = collect_all_tier3_signals("renda extra")
        assert "keyword" in result
        assert "sources_ok" in result
        assert "sources_failed" in result
        assert "collected_at" in result

    def test_never_crashes_on_garbage(self):
        for kw in ["", " ", "123", "!@#"]:
            result = collect_all_tier3_signals(kw)
            assert isinstance(result, dict)

    def test_tracks_sources(self):
        result = collect_all_tier3_signals("python")
        assert isinstance(result["sources_ok"], list)
        assert isinstance(result["sources_failed"], list)

    def test_skips_youtube_without_id(self):
        # youtube_comments precisa video_id; orquestrador não chama
        result = collect_all_tier3_signals("python")
        # youtube_comments NÃO deve estar em sources_ok (precisa id específico)
        assert "youtube_comments" not in result["sources_ok"]
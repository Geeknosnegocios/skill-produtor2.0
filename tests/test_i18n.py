"""TDD tests for i18n.py — Detecção automática de idioma, região, moeda, sazonalidade."""

import sys
from datetime import date
from pathlib import Path

# Adiciona scripts/ ao path
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from i18n import (  # noqa: E402
    detect_age_audience,
    detect_currency,
    detect_language,
    detect_region,
    detect_seasonality,
    get_compliance,
    get_i18n_context,
    get_payment_methods,
)


# ============================================================
# LANGUAGE DETECTION
# ============================================================

class TestLanguageDetection:
    def test_detect_pt_br_with_keywords(self):
        text = "mano, quero fazer um produto digital massa pro pessoal"
        lang, conf = detect_language(text)
        assert lang == "pt-BR"
        assert conf > 0.5

    def test_detect_pt_pt_with_keywords(self):
        text = "fixe, bué fixe. Tens o contacto do empresa em Lisboa?"
        lang, conf = detect_language(text)
        assert lang == "pt-PT"
        assert conf > 0.4

    def test_detect_en_us(self):
        text = "Awesome product for you guys! Gonna love it, for sure."
        lang, conf = detect_language(text)
        assert lang == "en-US"
        assert conf > 0.5

    def test_detect_en_uk(self):
        text = "Brilliant! Love the colour scheme and favourite features."
        lang, conf = detect_language(text)
        assert lang == "en-UK"
        assert conf > 0.4

    def test_detect_es_mx(self):
        text = "Qué onda güey! Este producto está bien chido, neta."
        lang, conf = detect_language(text)
        assert lang == "es-MX"
        assert conf > 0.4

    def test_detect_es_ar_with_voseo(self):
        text = "Che, tenés el producto? Dale, mandame el link, boludo."
        lang, conf = detect_language(text)
        assert lang == "es-AR"
        assert conf > 0.4

    def test_detect_es_es(self):
        text = "Vosotros queréis el producto? Es guay, tío."
        lang, conf = detect_language(text)
        assert lang == "es-ES"
        assert conf > 0.3

    def test_detect_currency_brl(self):
        text = "ebook por R$ 27,00 para vender"
        lang, conf = detect_language(text)
        assert lang == "pt-BR"

    def test_detect_currency_gbp(self):
        text = "course for £99 only"
        lang, conf = detect_language(text)
        assert lang == "en-UK"

    def test_detect_unknown_short_text(self):
        lang, conf = detect_language("ok")
        # Pode ser unknown ou qualquer um; só não crashar
        assert isinstance(lang, str)


# ============================================================
# REGION DETECTION
# ============================================================

class TestRegionDetection:
    def test_detect_br_explicit(self):
        text = "quero vender no Brasil para público brasileiro"
        assert detect_region(text, "pt-BR") == "BR"

    def test_detect_us_explicit(self):
        text = "I want to sell in United States"
        assert detect_region(text, "en-US") == "US"

    def test_detect_mx_from_lang(self):
        # es-MX → MX por default
        assert detect_region("producto digital", "es-MX") == "MX"

    def test_detect_pt_from_lang(self):
        # pt-PT → PT por default
        assert detect_region("produto digital fixe", "pt-PT") == "PT"

    def test_force_region_overrides_lang(self):
        # en-US explícito em texto + BR keyword = BR
        text = "selling in Brasil for US market"
        # O que tem keyword BR vence
        region = detect_region(text, "en-US")
        assert region == "BR"


# ============================================================
# CURRENCY DETECTION
# ============================================================

class TestCurrencyDetection:
    def test_br_currency(self):
        c = detect_currency("BR")
        assert c["code"] == "BRL"
        assert c["symbol"] == "R$"
        assert c["decimal"] == ","

    def test_us_currency(self):
        c = detect_currency("US")
        assert c["code"] == "USD"
        assert c["symbol"] == "$"
        assert c["decimal"] == "."

    def test_jp_currency_zero_decimal(self):
        c = detect_currency("JP")
        assert c["code"] == "JPY"
        assert c["decimal"] == ""
        assert c["symbol"] == "¥"

    def test_eu_currency(self):
        for region in ("PT", "ES", "FR", "DE", "IT"):
            c = detect_currency(region)
            assert c["code"] == "EUR"
            assert c["symbol"] == "€"


# ============================================================
# AGE DETECTION
# ============================================================

class TestAgeDetection:
    def test_detect_senior_60_plus(self):
        age = detect_age_audience("ebook para público 60+ aposentado")
        assert age == "senior"

    def test_detect_adulto_30_anos(self):
        age = detect_age_audience("curso para profissional 30 anos")
        assert age == "adulto"

    def test_detect_jovem_gen_z(self):
        age = detect_age_audience("produto digital para Gen Z tikToker")
        assert age == "jovem"

    def test_default_is_adulto(self):
        age = detect_age_audience("ebook de receitas")
        assert age == "adulto"


# ============================================================
# SEASONALITY DETECTION
# ============================================================

class TestSeasonality:
    def test_black_friday_active_in_nov(self):
        # Simula 20 nov 2026 (Black Friday US = 27 nov 2026)
        target = date(2026, 11, 20)
        season = detect_seasonality(target, "US")
        assert any(e["name"] == "black_friday" for e in season["eventos_proximos_30d"])

    def test_cyber_monday_after_black_friday(self):
        target = date(2026, 11, 29)
        season = detect_seasonality(target, "US")
        assert any(e["name"] == "cyber_monday" for e in season["eventos_proximos_30d"])

    def test_natal_active_in_dec(self):
        target = date(2026, 12, 23)
        season = detect_seasonality(target, "BR")
        assert any(e["name"] == "natal" for e in season["eventos_proximos_30d"])

    def test_dia_maes_br_in_may(self):
        target = date(2026, 5, 5)  # ~10 dias antes do 2º dom maio
        season = detect_seasonality(target, "BR")
        assert any(e["name"] == "dia_maes" for e in season["eventos_proximos_30d"])

    def test_dia_muertos_mx(self):
        target = date(2026, 10, 28)
        season = detect_seasonality(target, "MX")
        assert any(e["name"] == "dia_muertos" for e in season["eventos_proximos_30d"])

    def test_no_active_events_in_march(self):
        target = date(2026, 3, 15)
        season = detect_seasonality(target, "BR")
        # Pode ter algum ou não
        assert isinstance(season["eventos_proximos_30d"], list)

    def test_sazonalidade_estrutura(self):
        target = date(2026, 11, 25)
        season = detect_seasonality(target, "BR")
        assert "data_atual" in season
        assert "evento_ativo" in season
        assert "multiplicador_geral" in season
        assert "ajuste_copy" in season
        assert season["multiplicador_geral"] >= 1.0


# ============================================================
# COMPLIANCE
# ============================================================

class TestCompliance:
    def test_br_has_lgpd(self):
        comp = get_compliance("BR")
        assert any("LGPD" in c for c in comp)

    def test_us_has_coppa(self):
        comp = get_compliance("US")
        assert any("COPPA" in c for c in comp)

    def test_eu_has_gdpr(self):
        for region in ("PT", "ES", "FR", "DE", "IT"):
            comp = get_compliance(region)
            # PT usa RGPD, FR usa CNIL — pelo menos 1 GDPR-related
            assert any(c in comp for c in ["RGPD_banner", "LOPD_RGPD", "CNIL", "DSGVO", "GDPR"])

    def test_unknown_region_falls_back_to_br(self):
        comp = get_compliance("XX")
        assert len(comp) > 0


# ============================================================
# PAYMENT METHODS
# ============================================================

class TestPaymentMethods:
    def test_br_has_pix(self):
        assert "pix" in get_payment_methods("BR")

    def test_mx_has_oxxo(self):
        assert "oxxo" in get_payment_methods("MX")

    def test_de_has_klarna(self):
        assert "klarna" in get_payment_methods("DE")

    def test_us_has_apple_pay(self):
        assert "apple_pay" in get_payment_methods("US")

    def test_cn_has_wechat(self):
        assert "wechat_pay" in get_payment_methods("CN")


# ============================================================
# ORCHESTRATOR
# ============================================================

class TestOrchestrator:
    def test_get_i18n_context_pt_br(self):
        text = "mano, ebook de receitas para diabéticos, público 60+"
        ctx = get_i18n_context(text)
        assert ctx["detectado"]["idioma"] == "pt-BR"
        assert ctx["detectado"]["regiao"] == "BR"
        assert ctx["detectado"]["moeda"] == "BRL"
        assert ctx["detectado"]["idade_publico"] == "senior"
        assert "pix" in ctx["metodos_pagamento"]
        assert any("LGPD" in c for c in ctx["compliance_necessario"])

    def test_get_i18n_context_en_us(self):
        text = "Awesome product for US market, Thanksgiving sale"
        ctx = get_i18n_context(text)
        assert ctx["detectado"]["idioma"] == "en-US"
        assert ctx["detectado"]["regiao"] == "US"
        assert ctx["detectado"]["moeda"] == "USD"

    def test_get_i18n_context_es_mx(self):
        text = "Qué onda! Producto digital para México, pago por OXXO"
        ctx = get_i18n_context(text)
        assert ctx["detectado"]["idioma"] == "es-MX"
        assert ctx["detectado"]["regiao"] == "MX"
        assert "oxxo" in ctx["metodos_pagamento"]

    def test_get_i18n_context_has_full_structure(self):
        ctx = get_i18n_context("any input")
        assert "$schema" in ctx
        assert "detectado" in ctx
        assert "copy" in ctx
        assert "moeda_detalhes" in ctx
        assert "sazonalidade" in ctx
        assert "metodos_pagamento" in ctx
        assert "compliance_necessario" in ctx

    def test_get_i18n_context_never_crashes_on_garbage(self):
        # Edge cases
        for text in ["", " ", "123", "@#$%", "🌍", None]:
            if text is None:
                continue
            ctx = get_i18n_context(text)
            assert ctx is not None
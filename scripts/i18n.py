"""
i18n.py — Detecção automática de idioma, região, moeda, cultura, sazonalidade.

Aplicado automaticamente por todas as skills do bundle Produtor Milionário 2.0.

Funções principais:
- detect_language(text) -> tuple[lang_code, confidence]
- detect_region(text, lang_code) -> region_code
- detect_currency(region_code) -> currency_code
- detect_age_audience(text) -> age_bucket
- detect_seasonality(date=None) -> dict
- get_local_holidays(region_code, year=None) -> list
- get_compliance(region_code) -> list[str]
- get_payment_methods(region_code) -> list[str]
- get_i18n_context(text) -> dict  (orquestrador principal)
"""

from __future__ import annotations

import re
from datetime import date, datetime, timedelta
from typing import Any


# ============================================================
# LANGUAGE DETECTION
# ============================================================

# Keywords por idioma (peso = ocorrências)
LANG_KEYWORDS: dict[str, dict[str, int]] = {
    "pt-BR": {
        # palavras únicas BR
        "mano": 3, "galera": 3, "fera": 2, "beleza": 2, "dahora": 3,
        "massa": 2, "tipo": 1, "você": 2, "tá": 2, "tamo": 2,
        "nóis": 3, "a gente": 2, "pra": 2, "pro": 2, "tô": 2,
        "ficou": 1, "saca": 2, "bora": 3, "ó": 1, "e aí": 2,
        "rapaz": 2, "caraca": 3, "putz": 3, "legal": 1, "valeu": 2,
        "obrigado": 1, "obrigada": 1, "brigado": 3, "brigada": 3,
        "negócio": 1, "treta": 3, "zuado": 3, "maneiro": 3, "irado": 3,
        "rolê": 3, "baroa": 3, "miga": 3, "véi": 3, "véio": 3,
        "r$": 5, "reais": 3, "pix": 2, "ônibus": 3, "celular": 2,
    },
    "pt-PT": {
        "fixe": 3, "giro": 3, "gira": 3, "bué": 3, "pá": 2,
        "bófia": 3, "pirolito": 3, "ecrã": 3, "autocarro": 3,
        "comboio": 3, "telemóvel": 3, "propina": 3, "retrete": 3,
        "casa de banho": 3, "facto": 3, "fato": -3,  # pt-PT usa "facto"
        "tens": 1, "estás": 2, "estou a": 3, "telemoveis": 3,
        "ordem": 1, "rapariga": 2, "rapaz": 1, "boa": 1,
    },
    "en-US": {
        "awesome": 2, "y'all": 3, "yall": 3, "totally": 2,
        "for sure": 2, "fam": 2, "bro": 2, "dude": 2, "guys": 1,
        "the": 0, "and": 0, "is": 0, "are": 0, "you": 1,
        "$": 3, "usd": 3, "thanks": 1, "thank you": 1, "cool": 1,
        "you guys": 3, "gonna": 3, "wanna": 3, "gotta": 3,
        "yup": 3, "yep": 2, "nope": 2, "yeah": 2, "hi": 1,
        "thanksgiving": 3, "black friday": 3, "halloween": 3,
    },
    "en-UK": {
        "colour": 3, "favourite": 3, "honour": 3, "behaviour": 3,
        "centre": 2, "theatre": 2, "travelling": 2, "realised": 2,
        "£": 3, "gbp": 3, "bloody": 2, "mate": 2, "brilliant": 2,
        "cheers": 2, "blimey": 3, "lorry": 3, "lift": 2,
        "trousers": 3, "biscuit": 2, "queue": 2, "kerb": 3,
    },
    "es-MX": {
        "güey": 5, "wey": 4, "neta": 4, "chido": 4, "órale": 4,
        "sale": 1, "qué onda": 5, "no manches": 5, "órale": 4,
        "méxico": 5, "mexicano": 5, "mexicana": 5, "méxicano": 5,
        "tú": 1, "compa": 4, "carnal": 4, "morro": 2,
        "naco": 4, "chela": 4, "chelas": 4, "pisto": 4,
        "día de muertos": 5, "buen fin": 4, "oXXo": 4, "spei": 4,
    },
    "es-AR": {
        "che": 3, "boludo": 3, "boluda": 3, "pibe": 3, "piba": 3,
        "mina": 3, "minita": 3, "quilombo": 3, "re piola": 3,
        "dale": 2, "vos": 3, "tenés": 3, "sos": 2, "argentina": 3,
        "argentino": 3, "porteño": 3, "tango": 2, "asado": 3,
        "river": 2, "boca": 2, "quilmes": 3, "fernández": 3,
    },
    "es-ES": {
        "vosotros": 3, "guay": 3, "tío": 2, "tía": 2, "mola": 3,
        "flipar": 3, "curro": 3, "pasta": 2, "españa": 3,
        "español": 3, "madrid": 2, "barcelona": 2, "la liga": 3,
        "san fermín": 3, "nochevieja": 3, "reyes magos": 3,
        "usted": 1, "tú": 1, "vale": 1, "guay": 3, "chaval": 3,
    },
    "fr-FR": {
        # sem keyword único forte, mas combo
        "bonjour": 2, "merci": 1, "très": 1, "vous": 1, "français": 3,
        "france": 3, "paris": 2, "€": 3, "eur": 3, "c'est": 2,
        "être": 1, "avoir": 1, "nous": 1, "je suis": 2,
        "voilà": 2, "bon": 1, "bonne": 1, "maison": 1,
    },
    "de-DE": {
        "der": 0, "die": 0, "das": 0, "und": 0,  # baixa confiança
        "ich": 1, "sie": 1, "deutsch": 3, "german": -3,  # idioma auto-detecta
        "ß": 5, "ä": 2, "ö": 2, "ü": 2, "müller": 3, "schön": 3,
        "berlin": 2, "münchen": 2, "hamburg": 2, "frankfurt": 2,
    },
    "it-IT": {
        "ciao": 3, "ragazzi": 3, "ragazzo": 2, "italia": 3,
        "italiano": 3, "italiana": 3, "roma": 2, "milano": 2,
        "napoli": 2, "mamma": 1, "papà": 3, "bellissimo": 3,
        "stupendo": 3, "doppio": 3, "gnocchi": 3, "pizza": 1,
    },
    "ja-JP": {
        # Hiragana/Katakana são indicadores fortes
        "です": 5, "ます": 5, "ありがとう": 5, "こんにちは": 5,
        "さようなら": 5, "日本": 5, "東京": 5, "大阪": 5,
        "¥": 3, "jpy": 3, "japan": -3,
    },
    "zh-CN": {
        # Caracteres chineses simplificados
        "的": 1, "是": 1, "了": 1, "在": 1, "我": 1, "你": 1,
        "中文": 5, "简体": 5, "中国": 5, "北京": 5, "上海": 5,
        "深圳": 5, "广州": 5, "支付宝": 5, "微信": 5,
    },
}


def detect_language(text: str) -> tuple[str, float]:
    """Detecta idioma via heurística de palavras-chave + caracteres.

    Returns (lang_code, confidence 0-1).
    """
    text_lower = text.lower()
    scores: dict[str, int] = {lang: 0 for lang in LANG_KEYWORDS}

    # Match keywords
    for lang, keywords in LANG_KEYWORDS.items():
        for kw, weight in keywords.items():
            if kw in text_lower:
                scores[lang] += weight

    # Bonus por caracteres especiais únicos
    # PT-BR específico: ç, ã, õ, á (sem é/è que são mais FR/IT/ES)
    if re.search(r"[çÇãÃõÕâÂêÊîÎôÔûÛáÁíÍóÓúÚ]", text):
        scores["pt-BR"] += 5
        scores["pt-PT"] += 3
    # ES específico: ñ, ü, ¿, ¡ (exclusivos do espanhol)
    if re.search(r"[ñÑüÜ¿¡]", text):
        scores["es-MX"] += 10
        scores["es-AR"] += 10
        scores["es-ES"] += 10
    # FR específico: é è ê ë ç î ï ô û ù ü œ æ (mas não 'á' que é PT)
    if re.search(r"[éèêëîïôûùœæ]", text) and not re.search(r"[ãõçáíóú]", text):
        scores["fr-FR"] += 8
    if re.search(r"[äöüßÄÖÜ]", text):
        scores["de-DE"] += 5
    if re.search(r"[àèéìòùÀÈÉÌÒÙ]", text) and re.search(r"italia|italiano|roma|milano", text_lower):
        scores["it-IT"] += 5
    if re.search(r"[\u3040-\u309f\u30a0-\u30ff]", text):  # Hiragana/Katakana
        scores["ja-JP"] += 10
    if re.search(r"[\u4e00-\u9fff]", text):  # Han (Chinese)
        scores["zh-CN"] += 10

    # Símbolos de moeda
    if "R$" in text:
        scores["pt-BR"] += 10
    if "€" in text:
        scores["pt-PT"] += 3
        scores["fr-FR"] += 3
        scores["de-DE"] += 3
        scores["it-IT"] += 3
        scores["es-ES"] += 2
    if "£" in text:
        scores["en-UK"] += 10
    if re.search(r"^\$|\bUS\$\b", text):
        scores["en-US"] += 5
    if "Mex$" in text or re.search(r"\$\d+(\.\d+)?\s*MXN", text):
        scores["es-MX"] += 10
    if "$" in text and re.search(r"argentina|argentino|che|boludo", text_lower):
        scores["es-AR"] += 5
    if "¥" in text:
        scores["ja-JP"] += 5
        scores["zh-CN"] += 3

    # Detectar vencedor
    max_score = max(scores.values())
    if max_score == 0:
        return ("unknown", 0.0)

    winner = max(scores, key=scores.get)
    total = sum(max(0, s) for s in scores.values()) or 1
    confidence = min(1.0, scores[winner] / total)

    return (winner, round(confidence, 2))


# ============================================================
# REGION / CURRENCY DETECTION
# ============================================================

LANG_TO_DEFAULT_REGION: dict[str, str] = {
    "pt-BR": "BR",
    "pt-PT": "PT",
    "en-US": "US",
    "en-UK": "GB",
    "es-MX": "MX",
    "es-AR": "AR",
    "es-ES": "ES",
    "fr-FR": "FR",
    "de-DE": "DE",
    "it-IT": "IT",
    "ja-JP": "JP",
    "zh-CN": "CN",
    "unknown": "BR",  # default
}

REGION_TO_CURRENCY: dict[str, dict[str, Any]] = {
    "BR": {"code": "BRL", "symbol": "R$", "decimal": ",", "thousands": "."},
    "PT": {"code": "EUR", "symbol": "€", "decimal": ",", "thousands": "."},
    "US": {"code": "USD", "symbol": "$", "decimal": ".", "thousands": ","},
    "GB": {"code": "GBP", "symbol": "£", "decimal": ".", "thousands": ","},
    "MX": {"code": "MXN", "symbol": "Mex$", "decimal": ".", "thousands": ","},
    "AR": {"code": "ARS", "symbol": "$", "decimal": ",", "thousands": "."},
    "CO": {"code": "COP", "symbol": "Col$", "decimal": ",", "thousands": "."},
    "CL": {"code": "CLP", "symbol": "Ch$", "decimal": ",", "thousands": "."},
    "ES": {"code": "EUR", "symbol": "€", "decimal": ",", "thousands": "."},
    "FR": {"code": "EUR", "symbol": "€", "decimal": ",", "thousands": "."},
    "DE": {"code": "EUR", "symbol": "€", "decimal": ",", "thousands": "."},
    "IT": {"code": "EUR", "symbol": "€", "decimal": ",", "thousands": "."},
    "JP": {"code": "JPY", "symbol": "¥", "decimal": "", "thousands": ","},  # zero-decimal
    "CN": {"code": "CNY", "symbol": "¥", "decimal": ".", "thousands": ","},
    "IN": {"code": "INR", "symbol": "₹", "decimal": ".", "thousands": ","},
}


def detect_region(text: str, lang_code: str) -> str:
    """Detecta região. Primeiro procura keywords explícitos, depois usa lang default."""
    text_lower = text.lower()

    # Keywords explícitos
    explicit_regions: dict[str, list[str]] = {
        "BR": ["brasil", "brazil", "pt-br", "br"],
        "PT": ["portugal", "lisboa", "porto", "pt-pt"],
        "US": ["eua", "estados unidos", "united states", "usa", "us"],
        "GB": ["uk", "reino unido", "united kingdom", "england", "inglaterra"],
        "MX": ["méxico", "mexico", "mexicano", "mexicana"],
        "AR": ["argentina", "argentino", "argentina", "buenos aires"],
        "CO": ["colombia", "colômbiano", "bogotá"],
        "CL": ["chile", "chileno", "santiago"],
        "ES": ["espanha", "spain", "españa", "madrid", "barcelona"],
        "FR": ["frança", "france", "paris", "francês"],
        "DE": ["alemanha", "germany", "deutschland", "berlin", "munique"],
        "IT": ["itália", "italy", "italia", "roma", "milano"],
        "JP": ["japão", "japan", "tokyo", "osaka"],
        "CN": ["china", "beijing", "shanghai", "中国"],
        "IN": ["india", "índia", "mumbai", "delhi"],
    }

    for region, keywords in explicit_regions.items():
        for kw in keywords:
            if kw in text_lower:
                return region

    # Fallback para default por idioma
    return LANG_TO_DEFAULT_REGION.get(lang_code, "BR")


def detect_currency(region_code: str) -> dict[str, Any]:
    """Retorna info de moeda da região."""
    return REGION_TO_CURRENCY.get(region_code, REGION_TO_CURRENCY["BR"])


# ============================================================
# AGE AUDIENCE DETECTION
# ============================================================

AGE_KEYWORDS: dict[str, list[str]] = {
    "jovem": ["gen z", "jovem", "jovens", "teen", "teens", "tikToker",
              "16-25", "adolescente", "zoeira", "irado", "maneiro"],
    "adulto": ["profissional", "adulto", "negócio", "negócios", "empresário",
               "empreendedor", "carreira", "26-45", "millennial", "gen x"],
    "senior": ["sênior", "senior", "60+", "aposentado", "aposentadoria",
               "maturidade", "experiente", "46+", "boomer", "terceira idade"],
}


def detect_age_audience(text: str) -> str:
    """Detecta bucket de idade. Default: adulto."""
    text_lower = text.lower()
    scores: dict[str, int] = {k: 0 for k in AGE_KEYWORDS}

    for bucket, keywords in AGE_KEYWORDS.items():
        for kw in keywords:
            if kw in text_lower:
                scores[bucket] += 3

    # Padrões numéricos
    if re.search(r"\b(16|17|18|19|20|21|22|23|24|25)\b.*\b(anos|anos|anos)\b", text_lower):
        scores["jovem"] += 2
    if re.search(r"\b(26|30|35|40|45)\b.*\b(anos)\b", text_lower):
        scores["adulto"] += 2
    if re.search(r"\b(46|50|55|60|65|70)\b.*\b(anos)\b", text_lower):
        scores["senior"] += 2
    if re.search(r"\b40\+|50\+|60\+|70\+", text):
        # Extrai número
        m = re.search(r"\b(\d+)\+", text)
        if m:
            age = int(m.group(1))
            if age <= 25:
                scores["jovem"] += 4
            elif age <= 45:
                scores["adulto"] += 4
            else:
                scores["senior"] += 4

    winner = max(scores, key=scores.get)
    if scores[winner] == 0:
        return "adulto"
    return winner


# ============================================================
# SEASONALITY DETECTION
# ============================================================

# Datas fixas (mês, dia) e seus multiplicadores
FIXED_HOLIDAYS: dict[str, list[tuple[int, int, str, float]]] = {
    "BR": [
        (1, 1, "ano_novo", 1.0),
        (4, 21, "tiradentes", 1.0),
        (5, 1, "dia_trabalho", 1.0),
        (9, 7, "independencia", 1.2),
        (10, 12, "aparecida", 1.0),
        (11, 2, "finados", 1.0),
        (11, 15, "republica", 1.0),
        (12, 25, "natal", 1.5),
        (12, 31, "reveillon", 1.3),
    ],
    "PT": [
        (1, 1, "ano_novo", 1.0),
        (4, 25, "dia_liberdade", 1.0),
        (5, 1, "dia_trabalhador", 1.0),
        (6, 10, "dia_portugal", 1.0),
        (8, 15, "assuncao", 1.0),
        (10, 5, "republica", 1.0),
        (11, 1, "todos_santos", 1.0),
        (12, 1, "restauracao", 1.0),
        (12, 8, "imaculada", 1.0),
        (12, 25, "natal", 1.5),
    ],
    "US": [
        (1, 1, "ano_novo", 1.0),
        (7, 4, "independencia", 1.2),
        (10, 31, "halloween", 1.3),
        (12, 25, "natal", 1.5),
    ],
    "MX": [
        (1, 1, "ano_nuevo", 1.0),
        (5, 1, "dia_trabajo", 1.0),
        (9, 16, "independencia", 1.2),
        (11, 2, "dia_muertos", 1.4),  # 1-2 nov
        (12, 25, "navidad", 1.5),
    ],
    "AR": [
        (3, 24, "dia_memoria", 1.0),
        (4, 2, "malvinas", 1.0),
        (5, 25, "revolucion_mayo", 1.0),
        (7, 9, "independencia", 1.2),
        (12, 25, "navidad", 1.5),
    ],
    "ES": [
        (1, 1, "ano_nuevo", 1.0),
        (1, 6, "reyes_magos", 1.2),
        (5, 1, "dia_trabajo", 1.0),
        (8, 15, "asuncion", 1.0),
        (10, 12, "hispanidad", 1.0),
        (11, 1, "todos_santos", 1.0),
        (12, 6, "constitucion", 1.0),
        (12, 8, "inmaculada", 1.0),
        (12, 25, "navidad", 1.5),
    ],
    "FR": [
        (1, 1, "jour_an", 1.0),
        (5, 1, "fete_travail", 1.0),
        (5, 8, "victoire_1945", 1.0),
        (7, 14, "fete_nationale", 1.2),
        (8, 15, "assomption", 1.0),
        (11, 1, "toussaint", 1.0),
        (11, 11, "armistice", 1.0),
        (12, 25, "noel", 1.5),
    ],
    "DE": [
        (1, 1, "neujahr", 1.0),
        (5, 1, "tag_arbeit", 1.0),
        (10, 3, "tag_einheit", 1.0),
        (12, 25, "weihnachten", 1.5),
        (12, 26, "weihnachten_2", 1.3),
    ],
    "IT": [
        (1, 1, "capodanno", 1.0),
        (1, 6, "epifania", 1.0),
        (4, 25, "festa_liberazione", 1.0),
        (5, 1, "festa_lavoro", 1.0),
        (6, 2, "festa_repubblica", 1.0),
        (8, 15, "ferragosto", 1.0),
        (11, 1, "ognissanti", 1.0),
        (12, 8, "immacolata", 1.0),
        (12, 25, "natale", 1.5),
        (12, 26, "santo_stefano", 1.0),
    ],
}


def detect_seasonality(target_date: date | None = None, region: str = "BR") -> dict[str, Any]:
    """Detecta sazonalidade ativa nos próximos 30 dias a partir de target_date.

    Returns dict com eventos ativos, multiplicador geral, ajuste de copy.
    """
    if target_date is None:
        target_date = date.today()

    holidays = FIXED_HOLIDAYS.get(region, FIXED_HOLIDAYS["BR"])

    # Eventos ativos nos próximos 30 dias
    upcoming = []
    for month, day, name, mult in holidays:
        try:
            event_date = date(target_date.year, month, day)
        except ValueError:
            continue

        diff_days = (event_date - target_date).days

        # Aceita eventos dos últimos 7 dias + próximos 30
        if -7 <= diff_days <= 30:
            upcoming.append({
                "name": name,
                "date": event_date.isoformat(),
                "days_away": diff_days,
                "multiplier": mult,
            })

    # Black Friday: 4ª sexta nov (US) / segue US no BR
    bf = _fourth_friday_november(target_date.year)
    diff_bf = (bf - target_date).days
    if -7 <= diff_bf <= 30:
        upcoming.append({
            "name": "black_friday",
            "date": bf.isoformat(),
            "days_away": diff_bf,
            "multiplier": 1.5 if region in ("BR", "US", "GB", "MX", "ES", "FR", "DE", "IT") else 1.4,
        })

    # Cyber Monday: 2ª seg após Black Friday
    cm = bf + timedelta(days=3)
    diff_cm = (cm - target_date).days
    if -7 <= diff_cm <= 30:
        upcoming.append({
            "name": "cyber_monday",
            "date": cm.isoformat(),
            "days_away": diff_cm,
            "multiplier": 1.4,
        })

    # Singles Day: 11 nov
    sd = date(target_date.year, 11, 11)
    diff_sd = (sd - target_date).days
    if -7 <= diff_sd <= 30:
        upcoming.append({
            "name": "singles_day",
            "date": sd.isoformat(),
            "days_away": diff_sd,
            "multiplier": 1.6 if region in ("CN", "JP") else 1.2,
        })

    # Dia das Mães BR: 2º dom maio
    mothers_day_br = _second_sunday_may(target_date.year)
    diff_md = (mothers_day_br - target_date).days
    if -7 <= diff_md <= 30:
        upcoming.append({
            "name": "dia_maes",
            "date": mothers_day_br.isoformat(),
            "days_away": diff_md,
            "multiplier": 1.5,
        })

    # Dia dos Namorados BR: 12 jun
    dn = date(target_date.year, 6, 12)
    diff_dn = (dn - target_date).days
    if -7 <= diff_dn <= 30:
        upcoming.append({
            "name": "dia_namorados",
            "date": dn.isoformat(),
            "days_away": diff_dn,
            "multiplier": 1.4,
        })

    # Ordena por proximidade
    upcoming.sort(key=lambda x: abs(x["days_away"]))

    # Pega o evento com maior multiplicador ativo
    active = upcoming[0] if upcoming else None
    geral_mult = active["multiplier"] if active else 1.0

    return {
        "data_atual": target_date.isoformat(),
        "regiao": region,
        "eventos_proximos_30d": upcoming,
        "evento_ativo": active,
        "multiplicador_geral": geral_mult,
        "ajuste_copy": _build_copy_adjustment(active) if active else "",
    }


def _fourth_friday_november(year: int) -> date:
    """Calcula 4ª sexta de novembro (Black Friday US)."""
    d = date(year, 11, 1)
    # Avança até 1ª sexta
    while d.weekday() != 4:  # 4 = sexta
        d += timedelta(days=1)
    # +3 semanas = 4ª sexta
    return d + timedelta(weeks=3)


def _second_sunday_may(year: int) -> date:
    """Calcula 2º domingo de maio (Dia das Mães BR)."""
    d = date(year, 5, 1)
    # Avança até 1º domingo
    while d.weekday() != 6:  # 6 = domingo
        d += timedelta(days=1)
    # +1 semana
    return d + timedelta(weeks=1)


def _build_copy_adjustment(event: dict | None) -> str:
    if not event:
        return ""
    name = event["name"]
    mult = event["multiplier"]
    days = event["days_away"]

    adjustments: dict[str, str] = {
        "black_friday": "Adicionar countdown BF + escassez 24h + 'apenas nesta Black Friday' + preço promocional",
        "cyber_monday": "Adicionar 'apenas nesta Cyber Monday' + escassez digital + bundle exclusivo",
        "natal": "Adicionar 'presente perfeito' + urgência de prazo de entrega + bundles natalinos",
        "dia_maes": "Adicionar 'presente para ela' + copy emocional mãe-filho(a) + escassez",
        "dia_namorados": "Adicionar 'presente para o casal' + copy romântico + escassez",
        "singles_day": "Adicionar 'desconto agressivo' + countdown 24h + escassez máxima",
        "ano_novo": "Adicionar 'comece o ano novo certo' + meta/transformação + escassez",
        "halloween": "Adicionar tema dark/sombrio + promoção spooky + bundles temáticos",
    }

    base = adjustments.get(name, f"Adicionar referência a {name} + ajuste sazonal")

    if days <= 3:
        base += f" + URGÊNCIA MÁXIMA ({days}d)"
    elif days <= 7:
        base += f" + URGÊNCIA ALTA ({days}d)"
    elif days <= 14:
        base += f" + countdown visível"

    return base


# ============================================================
# COMPLIANCE
# ============================================================

COMPLIANCE_BY_REGION: dict[str, list[str]] = {
    "BR": ["LGPD_banner", "direito_cancelamento_24h", "disclaimer_saude_se_aplicavel"],
    "PT": ["RGPD_banner", "direito_retratacao_14d", "disclaimer_saude_se_aplicavel"],
    "US": ["FTC_disclosure", "CAN_SPAM_unsubscribe", "CCPA_if_california", "COPPA_if_under_13"],
    "GB": ["UK_GDPR", "ASA_compliant_claims", "right_to_cancel"],
    "MX": ["LFPDPPP", "PROFECO_derecho_arrepentimiento_5d"],
    "AR": ["AAIP", "boton_arrepentimiento"],
    "ES": ["LOPD_RGPD", "derecho_desistimiento_14d"],
    "FR": ["CNIL", "droit_retractation_14j"],
    "DE": ["DSGVO", "Widerrufsrecht_14_Tage"],
    "IT": ["GDPR", "diritto_recesso_14gg"],
    "JP": ["APPI", "cooling_off_8d"],
    "CN": ["PIPL_consent", "data_localization"],
    "IN": ["DPDP_consent", "grievance_officer"],
}


def get_compliance(region: str) -> list[str]:
    """Retorna lista de compliance aplicável por região."""
    return COMPLIANCE_BY_REGION.get(region, COMPLIANCE_BY_REGION["BR"])


# ============================================================
# PAYMENT METHODS
# ============================================================

PAYMENT_METHODS: dict[str, list[str]] = {
    "BR": ["pix", "boleto", "cartao_12x"],
    "PT": ["mbway", "multibanco", "cartao_12x"],
    "US": ["card", "ach", "apple_pay", "google_pay", "paypal"],
    "GB": ["card", "apple_pay", "google_pay", "open_banking"],
    "MX": ["oxxo", "spei", "cartao_msi"],
    "AR": ["mercadopago", "tarjeta", "pix_cross"],
    "CO": ["pse", "tarjeta", "efecty"],
    "CL": ["webpay", "tarjeta", "khipu"],
    "ES": ["bizum", "tarjeta_12x"],
    "FR": ["cb", "sepa"],
    "DE": ["sepa", "klarna", "sofort", "giropay"],
    "IT": ["sepa", "satispay", "carta"],
    "JP": ["konbini", "card_jcb"],
    "CN": ["wechat_pay", "alipay", "unionpay"],
    "IN": ["upi", "netbanking", "card"],
}


def get_payment_methods(region: str) -> list[str]:
    """Retorna métodos de pagamento preferidos por região."""
    return PAYMENT_METHODS.get(region, PAYMENT_METHODS["BR"])


# ============================================================
# ORCHESTRATOR
# ============================================================

def get_i18n_context(text: str, target_date: date | None = None) -> dict[str, Any]:
    """Orquestrador: retorna contexto i18n completo para uso em qualquer skill.

    Args:
        text: input do usuário
        target_date: data atual (default = hoje)

    Returns:
        dict com idioma, região, moeda, idade, sazonalidade, compliance, métodos
    """
    if target_date is None:
        target_date = date.today()

    lang, conf = detect_language(text)
    region = detect_region(text, lang)
    currency = detect_currency(region)
    age = detect_age_audience(text)
    season = detect_seasonality(target_date, region)
    compliance = get_compliance(region)
    payments = get_payment_methods(region)

    # Tom cultural baseado no idioma
    tom_map: dict[str, str] = {
        "pt-BR": "confiante-emocional-direto",
        "pt-PT": "formal-sobrio-educado",
        "en-US": "confiante-aspiracional",
        "en-UK": "polite-understated",
        "es-MX": "caloroso-familiar-humor",
        "es-AR": "dramalhao-caloroso-vos",
        "es-ES": "formal-sobrio",
        "fr-FR": "formal-intelectual-vous",
        "de-DE": "direto-factual-sie",
        "it-IT": "caloroso-gesticulante",
        "ja-JP": "polido-hierarquico-keigo",
        "zh-CN": "respetoso-formal",
    }

    return {
        "$schema": "skill-produtor2.0/i18n/v1",
        "input_original": text,
        "detectado": {
            "idioma": lang,
            "idioma_confidence": conf,
            "regiao": region,
            "moeda": currency["code"],
            "idade_publico": age,
        },
        "copy": {
            "tom": tom_map.get(lang, "neutro"),
            "compliance": compliance,
        },
        "moeda_detalhes": currency,
        "sazonalidade": season,
        "metodos_pagamento": payments,
        "compliance_necessario": compliance,
    }
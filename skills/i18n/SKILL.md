# /i18n — Detecção Automática de Idioma + Cultura + Moeda + Sazonalidade

Módulo **GLOBAL** consultado automaticamente por **todas as skills** do bundle. Detecta idioma/região/idade/sazonalidade do input e adapta copy, moeda, referências culturais, datas comemorativas e métodos de pagamento.

**Carregado automaticamente por:** `/pesquisar-nicho`, `/criar-lowticket`, `/AGENTE-COPY`, `/AGENTE-CRIATIVO`, `/AGENTE-PAGINA`, `/checkout-setup`, `/fop-install`.

---

## Como funciona (1 input → 9 dimensões detectadas)

```
INPUT: "ebook de receitas para diabéticos, público 40+, quero vender no Brasil"
       ↓
DETECÇÃO:
  1. Idioma:        pt-BR
  2. Região:        BR (Brasil)
  3. Moeda:         BRL (R$)
  4. Cultura:       brasileira (formal, emotiva, gírias leves)
  5. Idade:         40+ (adulto maduro/sênior)
  6. Sazonalidade:  [calculada por data atual]
  7. Feriados:      [filtrados por região]
  8. Métodos local: Pix, Boleto, cartão até 12x
  9. Compliance:    LGPD, ANVISA (se saúde)

       ↓
OUTPUT: contexto i18n aplicado em TODA skill
```

---

## 1. Detecção de Idioma (12 suportados)

| Idioma | Heurística de detecção | Variações aceitas |
|---|---|---|
| **pt-BR** | -ão, -ões, ç, "você", "tá", gírias BR | Brasil |
| **pt-PT** | -ções, "tu", "estás", gírias PT, "propina" | Portugal |
| **en-US** | "the", "is", "are", $-price, "$" | EUA |
| **en-UK** | "colour", "favourite", £-price | Reino Unido |
| **es-MX** | "güey", "órale", "neta", "chido" | México |
| **es-AR** | "che", "boludo", "quilombo", vos | Argentina |
| **es-ES** | "vosotros", "guay", "tío" | Espanha |
| **fr-FR** | accents: é, è, ê, ç | França |
| **de-DE** | ß, ä, ö, ü, "der/die/das" | Alemanha |
| **it-IT** | "ciao", "ragazzi", doppie | Itália |
| **ja-JP** | Hiragana/Katakana/Kanji, ¥-price | Japão |
| **zh-CN** | 简体字, ¥-price | China |

**Auto-detecção via heurística:** combina palavras-chave, sufixos, caracteres especiais, símbolos de moeda, marcadores culturais. Acurácia ~90% para os 12 idiomas suportados.

**Se ambíguo:** pergunta 1 vez ("qual idioma?") e memoriza na sessão.

---

## 2. Detecção de Região/País (15 cobertos)

| Região | Código | Moeda | Gateway preferencial |
|---|---|---|---|
| 🇧🇷 Brasil | `BR` | BRL | Cakto / Asaas / Stripe |
| 🇵🇹 Portugal | `PT` | EUR | Stripe EU / Mollie |
| 🇺🇸 EUA | `US` | USD | Stripe / PayPal / LemonSqueezy |
| 🇬🇧 Reino Unido | `GB` | GBP | Stripe / Mollie |
| 🇲🇽 México | `MX` | MXN | Mercado Pago / Clip / Stripe |
| 🇦🇷 Argentina | `AR` | ARS | Mercado Pago / Stripe |
| 🇨🇴 Colômbia | `CO` | COP | Mercado Pago / Stripe |
| 🇨🇱 Chile | `CL` | CLP | Mercado Pago / Stripe |
| 🇪🇸 Espanha | `ES` | EUR | Stripe EU / Mollie |
| 🇫🇷 França | `FR` | EUR | Stripe EU / Mollie |
| 🇩🇪 Alemanha | `DE` | EUR | Stripe EU / SumUp |
| 🇮🇹 Itália | `IT` | EUR | Stripe EU |
| 🇯🇵 Japão | `JP` | JPY | Stripe (¥ zero-decimal) |
| 🇨🇳 China | `CN` | CNY | Stripe (limited) |
| 🇮🇳 Índia | `IN` | INR | Stripe / Razorpay |

**Mapeamento idioma → região provável:** pt-BR→BR, pt-PT→PT, en-US→US, en-UK→GB, es-MX→MX (default), es-AR→AR, es-ES→ES. Se o usuário força região, sobrescreve.

---

## 3. Moeda (15 suportadas)

**Conversão automática via Stripe FX Quotes API** (135+ moedas no Stripe):
- BRL (R$) — Brasil
- USD ($) — EUA
- EUR (€) — UE
- GBP (£) — Reino Unido
- MXN (Mex$) — México
- ARS ($) — Argentina
- COP (Col$) — Colômbia
- CLP (Ch$) — Chile
- PEN (S/.) — Peru
- UYU ($U) — Uruguai
- JPY (¥) — Japão — **zero-decimal**
- CNY (¥) — China — **restrito no Stripe**
- INR (₹) — Índia
- AUD (A$) — Austrália
- CAD (C$) — Canadá

**⚠️ Edge cases Stripe:**
- **JPY** é zero-decimal: cobrar ¥500 = valor 500 (não 500.00)
- **ISK** (Islândia), **HUF** (Hungria), **TWD** (Taiwan), **UGX** (Uganda): zero-decimal
- **BRL**: precisa de FX rate atualizado (alta volatilidade)

**Conversão BR → outras moedas:**
```python
# Pseudocódigo
from datetime import date
rate_brl_to_usd = stripe_fx_quote("BRL", "USD")
preco_usd = preco_brl / rate_brl_to_usd * 1.04  # +4% FX fee Stripe Adaptive
```

---

## 4. Cultura (Tom + Referências)

### 🇧🇷 pt-BR (Brasil)
- **Tom:** confiante, emocional, direto, com humor leve
- **Tratamento:** "você" (universal), evitar "tu" (arcaico BR)
- **Gírias comuns:** "mano", "galera", "tipo", "dahora", "massa", "fera", "ó", "saca só", "bora"
- **Referências culturais:** futebol, carnaval, funk/sertanejo, novelas, memes, pix, sacanagem, jeitinho brasileiro, "dar um jeito"
- **Compliance:** LGPD obrigatório, ANVISA (saúde), CDC (consumidor), Marco Civil (internet)
- **Moeda:** R$ (R$ 27,00 com vírgula)
- **Decimal:** vírgula (R$ 1.234,56)
- **Horário:** 24h (15h30)
- **Datas:** DD/MM/YYYY

### 🇵🇹 pt-PT (Portugal)
- **Tom:** mais formal, sóbrio, educado, sem gírias BR
- **Tratamento:** "tu" (informal) / "você" (raro) — variar conforme contexto
- **Gírias comuns:** "fixe", "giro/gira", "bué", "pá", "bófia", "pirolito", "ecrã", "autocarro", "comboio", "telemóvel", "propina" (mensalidade)
- **Referências:** fado, bacalhau, futebol, Fátima, Eurovisão, novelas PT (bastante inferior)
- **Compliance:** RGPD obrigatório, ASAE (regulação), Banco de Portugal
- **Moeda:** € (€ 5,00)
- **Decimal:** vírgula (€ 1.234,56)
- **Horário:** 24h (15h30)
- **Datas:** DD/MM/YYYY

### 🇺🇸 en-US (EUA)
- **Tom:** confiante, aspiracional, achievement-oriented
- **Tratamento:** "you" (universal), primeira pessoa comum
- **Gírias:** "awesome", "totally", "for sure", "y'all" (regional), "fam"
- **Referências:** Thanksgiving, Halloween, Black Friday, Super Bowl, NBA, TikTok
- **Compliance:** FTC, CAN-SPAM, CCPA (California), GDPR (CA consumers)
- **Moeda:** $ ($5.00)
- **Decimal:** ponto
- **Datas:** MM/DD/YYYY

### 🇲🇽 es-MX (México)
- **Tom:** caloroso, familiar, com humor
- **Tratamento:** "tú" / "usted" (variar), "güey" (informal)
- **Gírias:** "güey", "neta", "chido", "órale", "sale", "qué onda", "no manches"
- **Referências:** Día de Muertos, Día de la Independencia, fútbol (soccer), Lucha Libre
- **Compliance:** LFPDPPP (privacidade), PROFECO (consumidor)
- **Moeda:** $ (Mex$) — pode confundir com USD
- **Datas:** DD/MM/YYYY

### 🇦🇷 es-AR (Argentina)
- **Tom:** caloroso, dramalhão, com "vos"
- **Tratamento:** "vos" (universal), "che" frequente
- **Gírias:** "boludo", "pibe", "mina", "quilombo", "re piola", "dale"
- **Referências:** tango, asado, fútbol (Boca/River), inflación galopante
- **Moeda:** $ (ARS) — alta inflação, cuidado com display
- **Compliance:** Ley de Defensa del Consumidor, AAIP (privacidade)
- **Datas:** DD/MM/YYYY

### 🇪🇸 es-ES (Espanha)
- **Tom:** formal, sóbrio, sem "che"
- **Tratamento:** "tú" / "vosotros" (informal) / "usted" (formal)
- **Gírias:** "guay", "tío", "mola", "flipar", "curro", "pasta"
- **Referências:** La Liga, San Fermín, Nochevieja
- **Moeda:** € (€ 5,00)
- **Compliance:** LOPD, RGPD
- **Datas:** DD/MM/YYYY

### 🇫🇷 fr-FR (França)
- **Tom:** formal, intelectual, "vous" universal
- **Tratamento:** "vous" (universal), "tu" (muito informal)
- **Compliance:** CNIL, RGPD
- **Moeda:** € (€ 5,00)

### 🇩🇪 de-DE (Alemanha)
- **Tom:** direto, factual, "Sie" universal
- **Compliance:** DSGVO (GDPR), TMG
- **Moeda:** € (€ 5,00)

### 🇮🇹 it-IT (Itália)
- **Tom:** caloroso, gesticulante
- **Compliance:** GDPR
- **Moeda:** € (€ 5,00)

### 🇯🇵 ja-JP (Japão)
- **Tom:** polido, hierárquico, keigo
- **Compliance:** APPI (privacidade)
- **Moeda:** ¥ (¥ 500) — **zero-decimal**

---

## 5. Idade do público (3 buckets)

| Bucket | Idade | Linguagem | Canais preferidos | Compliance extra |
|---|---|---|---|---|
| **Jovem (Gen Z)** | 16-25 | gírias intensas, memes, TikTok lingo, "irl", "lowkey", "slay" | TikTok, Instagram Reels, Discord | COPPA (US <13), verif. idade |
| **Adulto (Millennial/Gen X)** | 26-45 | profissional com humor, "você", emojis moderados, foco em ROI/benefício | Facebook, Instagram, YouTube, Email | LGPD/RGPD padrão |
| **Sênior (Boomer+)** | 46+ | clara, sem gírias, fontes maiores, foco em confiança/segurança | Facebook, Email, WhatsApp, TV | A11y (fonte 16px+), LGPD, contraste alto |

**Heurística de detecção:**
- Input menciona "Gen Z", "jovem", "teens", "tikTok" → Jovem
- Input menciona "profissional", "adulto", "negócio" → Adulto
- Input menciona "aposentado", "60+", "sênior", "maturidade" → Sênior
- Default (sem info): Adulto

---

## 6. Sazonalidade (data atual)

**Calculada automaticamente via `datetime.now()` + tz do usuário (fallback UTC).**

| Janela | Datas (varia ano a ano) | Multiplicador de copy |
|---|---|---|
| **Volta às aulas** | 15 Jan - 28 Fev | ×1.3 (se nicho educação) |
| **Carnaval** | 4 dias antes Quarta de Cinzas (BR) | ×1.5 (BR) |
| **Dia das Mães** | 2º domingo maio (BR) | ×1.5 (BR) / ×1.2 (PT) |
| **Dia dos Namorados** | 12 Jun (BR) | ×1.4 (BR) |
| **Black Friday** | 4ª sexta nov (US/global) | ×1.5 (global) |
| **Cyber Monday** | 2ª seg após Black Friday | ×1.4 (US/EU) |
| **Singles Day** | 11 Nov (China/Asia) | ×1.6 (CN/Asia) |
| **Natal** | 20-25 Dez | ×1.5 (global) |
| **Ano Novo** | 28 Dez - 1 Jan | ×1.3 (global) |
| **Dia de São Valentim** | 14 Fev | ×1.4 (US/UK) |
| **Halloween** | 31 Out | ×1.3 (US) |
| **Thanksgiving** | 4ª qui nov (US) | ×1.4 (US) |
| **Diwali** | Out-Nov (data lunar, India) | ×1.5 (IN) |
| **Ramadan** | data lunar (varia ano) | ×1.4 (muçulmanos) |
| **Chinese New Year** | Jan-Fev (data lunar) | ×1.5 (CN/Asia) |
| **Easter / Páscoa** | Mar-Abr (cristãos) | ×1.3 (BR/PT/EU) |
| **Día de Muertos** | 1-2 Nov (MX) | ×1.4 (MX) |
| **Black Friday BR** | geralmente segue US | ×1.4 (BR) |

**Multiplicador aplicado em:** urgência do copy (countdown, escassez), preço promocional, copy hook emocional.

**Output JSON:**
```json
{
  "data_atual": "2026-11-25",
  "sazonalidade_ativa": "black-friday",
  "janela_aberta": true,
  "fechar_em": "2026-12-02",
  "multiplicador_urgencia": 1.5,
  "copy_ajuste": "Adicionar countdown + escassez de 24h + 'última chance' + 'apenas nesta Black Friday'"
}
```

---

## 7. Feriados Locais (filtrados por região)

### 🇧🇷 Brasil (15 feriados nacionais)
| Data | Feriado | Multiplicador |
|---|---|---|
| 01 Jan | Confraternização Universal | 1.0 |
| Fev/Mar | Carnaval (variável) | 1.5 |
| Fev/Mar | Quarta-feira de Cinzas | 1.0 |
| Abr/Mai | Sexta-feira Santa (variável) | 1.0 |
| 21 Abr | Tiradentes | 1.0 |
| 01 Mai | Dia do Trabalho | 1.0 |
| Jun (3º dom) | Corpus Christi (variável) | 1.0 |
| 07 Set | Independência | 1.2 |
| 12 Out | Nossa Senhora Aparecida | 1.0 |
| 02 Nov | Finados | 1.0 |
| 15 Nov | Proclamação da República | 1.0 |
| **2º dom Mai** | **Dia das Mães** | **1.5** |
| **12 Jun** | **Dia dos Namorados** | **1.4** |
| **2ª qui Ago** | **Dia dos Pais** | **1.5** |
| 25 Dez | Natal | 1.5 |

### 🇵🇹 Portugal (13 feriados nacionais)
| Data | Feriado | Multiplicador |
|---|---|---|
| 01 Jan | Ano Novo | 1.0 |
| Fev (Carnaval) | Carnaval | 1.2 |
| Abr (Sexta Santa) | Sexta-feira Santa | 1.0 |
| Abr (Domingo) | Páscoa | 1.3 |
| 25 Abr | Dia da Liberdade | 1.0 |
| 01 Mai | Dia do Trabalhador | 1.0 |
| Jun (Corpo de Deus) | Corpo de Deus | 1.0 |
| 10 Jun | Dia de Portugal | 1.0 |
| 15 Ago | Assunção | 1.0 |
| 05 Out | Implantação da República | 1.0 |
| 01 Nov | Dia de Todos os Santos | 1.0 |
| 01 Dez | Restauração da Independência | 1.0 |
| 08 Dez | Imaculada Conceição | 1.0 |
| 25 Dez | Natal | 1.5 |

### 🇺🇸 EUA (11 federais + variáveis)
Federal: New Year's Day, MLK Day, Presidents' Day, Memorial Day, Juneteenth, Independence Day (4 Jul), Labor Day, Columbus Day, Veterans Day, Thanksgiving (4ª qui Nov), Christmas.

Multiplicadores altos: **Thanksgiving ×1.4**, **Black Friday ×1.5**, **Cyber Monday ×1.4**, **Christmas ×1.5**.

### 🇲🇽 México (8 federais)
Año Nuevo (1 Jan), Día de la Constitución (1ª seg Fev), Natalicio Benito Juárez (3ª seg Mar), Día del Trabajo (1 Mai), Independencia (16 Set), Revolución Mexicana (3ª seg Nov), Navidad (25 Dez).

Multiplicadores: **Día de Muertos (1-2 Nov) ×1.4**, **Fiestas Patrias ×1.2**, **Buen Fin (nov, similar BF) ×1.4**, **Navidad ×1.5**.

### 🇦🇷 Argentina
Día de la Independencia (9 Jul), Día de la Memoria (24 Mar), Malvinas (2 Abr), Revolución de Mayo (25 Mai).

### 🇪🇸 Espanha (12 nacionais)
Año Nuevo, Reyes Magos (6 Jan), San José (19 Mar), Jueves Santo, Viernes Santo, Día del Trabajo (1 Mai), Asunción (15 Ago), Hispanidad (12 Oct), Todos los Santos (1 Nov), Constitución (6 Dez), Inmaculada (8 Dez), Navidad.

### 🇫🇷 França (11 nacionais)
Jour de l'an, Pâques, Lundi de Pâques, Fête du Travail (1 Mai), Victoire 1945 (8 Mai), Ascension, Lundi de Pentecôte, Fête Nationale (14 Jul), Assomption (15 Ago), Toussaint (1 Nov), Armistice (11 Nov), Noël.

### 🇩🇪 Alemanha (9 nacionais)
Neujahr (1 Jan), Karfreitag, Ostermontag, Tag der Arbeit (1 Mai), Christi Himmelfahrt, Pfingstmontag, Tag der Deutschen Einheit (3 Out), Weihnachtstag (25 Dez), Zweiter Weihnachtstag (26 Dez).

### 🇮🇹 Itália (12 nacionais)
Capodanno (1 Jan), Epifania (6 Jan), Pasqua, Lunedì dell'Angelo, Festa della Liberazione (25 Abr), Festa del Lavoro (1 Mai), Festa della Repubblica (2 Giu), Ferragosto (15 Ago), Ognissanti (1 Nov), Immacolata (8 Dez), Natale (25 Dez), Santo Stefano (26 Dez).

---

## 8. Métodos de Pagamento Locais

| Região | Métodos preferidos | Gateways que suportam |
|---|---|---|
| 🇧🇷 BR | **Pix**, Boleto, Cartão (até 12x) | Cakto, Asaas, Mercado Pago, Stripe (Pix global) |
| 🇵🇹 PT | MB Way, Multibanco, Cartão (até 12x) | Stripe (MB Way), Mollie, Stripe EU |
| 🇺🇸 US | Cartão, ACH, Apple Pay, Google Pay, PayPal | Stripe, PayPal, Square |
| 🇬🇧 UK | Cartão, Apple Pay, Google Pay, Open Banking | Stripe, Mollie, SumUp |
| 🇲🇽 MX | **OXXO**, SPEI, cartão (até 12x), Meses sin intereses | Mercado Pago, Clip, Stripe |
| 🇦🇷 AR | Mercado Pago, tarjeta, Pix (cross-border) | Mercado Pago, Stripe |
| 🇨🇴 CO | PSE, tarjeta, Efecty | Mercado Pago, Stripe |
| 🇨🇱 CL | Webpay, tarjeta, Khipu | Mercado Pago, Stripe |
| 🇪🇸 ES | Bizum, tarjeta (até 12x) | Stripe (Bizum), Mollie |
| 🇫🇷 FR | Carte Bancaire, SEPA | Stripe, Mollie |
| 🇩🇪 DE | SEPA, Klarna, Sofort, Giropay | Stripe, Mollie, SumUp |
| 🇮🇹 IT | SEPA, Satispay, carta | Stripe |
| 🇯🇵 JP | Konbini, cartão (JCB) | Stripe (limited) |
| 🇨🇳 CN | WeChat Pay, Alipay, UnionPay | Stripe (limited), Adyen |
| 🇮🇳 IN | UPI, Net Banking, cartão | Stripe, Razorpay |

---

## 9. Compliance por Região

| Região | Lei principal | Aplicação em copywriting |
|---|---|---|
| 🇧🇷 BR | **LGPD**, CDC, ANVISA (se saúde), Marco Civil | Não pedir dados excessivos; "clique aqui para cancelar" visível; disclaimer saúde |
| 🇵🇹 PT | **RGPD**, ASAE | Similar BR + direito de arrependimento 14d |
| 🇺🇸 US | **FTC**, CAN-SPAM, COPPA (<13), CCPA (CA) | "Results not typical" se mostrar antes/depois; unsubscribe em todos emails; age-gate <13 |
| 🇬🇧 UK | **UK GDPR**, ASA (Advertising Standards) | Igual US + ASA compliant (claims verificáveis) |
| 🇲🇽 MX | **LFPDPPP**, PROFECO | Direito de arrependimento 5 dias úteis |
| 🇦🇷 AR | Ley Defensa Consumidor, AAIP | Botão de arrepentimiento visível |
| 🇪🇸 ES | **LOPD/RGPD**, Ley General Consumidores | Derecho desistimiento 14d |
| 🇫🇷 FR | **CNIL**, Code Consommation | Délai rétractation 14j |
| 🇩🇪 DE | **DSGVO**, TMG, UWG | Widerrufsrecht 14 Tage |
| 🇮🇹 IT | **GDPR**, Codice Consumo | Diritto recesso 14gg |
| 🇯🇵 JP | **APPI**, 特定商取引法 | Cooling-off 8 días |
| 🇨🇳 CN | **PIPL**, Cyber Security Law | Localização de dados, consentimento explícito |
| 🇮🇳 IN | **DPDP Act**, IT Act 2000 | Consentimento + direito de reclamação |

---

## Output consolidado (JSON gerado)

```json
{
  "$schema": "skill-produtor2.0/i18n/v1",
  "input_original": "ebook de receitas para diabéticos, público 40+",
  "detectado": {
    "idioma": "pt-BR",
    "idioma_score": 0.97,
    "regiao": "BR",
    "moeda": "BRL",
    "cultura": "brasileira",
    "idade_publico": "senior",
    "tipo_produto": "digital",
    "nicho": "saude/alimentacao"
  },
  "copy": {
    "tom": "confiante-emocional",
    "tratamento": "voce",
    "girias_aceitas": ["mano", "galera", "tipo"],
    "referencias_culturais": ["jeitinho-brasileiro", "festa-junta-todo-mundo"],
    "compliance": ["LGPD", "ANVISA", "CDC"]
  },
  "moeda": {
    "principal": "BRL",
    "simbolo": "R$",
    "decimal": ","",
    "milhares": ".",
    "exemplo": "R$ 27,00",
    "stripe_conversao": {
      "usd_equivalente_aprox": 5.20,
      "eur_equivalente_aprox": 4.80
    }
  },
  "sazonalidade": {
    "data_atual": "2026-08-05",
    "eventos_proximos_30d": [],
    "multiplicador_geral": 1.0,
    "ajuste_copy": ""
  },
  "metodos_pagamento": ["pix", "boleto", "cartao"],
  "gateways_recomendados": ["Cakto", "Asaas", "Mercado Pago", "Stripe"],
  "compliance_necessario": ["LGPD_banner", "direito_cancelamento", "disclaimer_saude"]
}
```

---

## Aplicação automática nas skills

| Skill | O que adapta |
|---|---|
| **pesquisar-nicho** | filtra fontes por região, scoring por moeda local, sazonalidade ativa |
| **criar-lowticket** | briefing no idioma detectado, preço em moeda local, compliance |
| **AGENTE-COPY** | tom cultural, gírias, referências, idade do público, datas comemorativas |
| **AGENTE-CRIATIVO** | roteiros com sotaque regional, referências visuais locais |
| **AGENTE-PAGINA** | idioma da página, moeda exibida, ícones, cores culturalmente apropriadas |
| **checkout-setup** | ranking de gateways por região + método local + compliance |
| **fop-install** | pixel Meta/Google Ads regional, eventos customizados por país |

---

## Cache e performance

- Detecção de idioma: < 100ms (heurística local)
- Lookup de feriados: O(1) via tabela estática + cálculo de data móvel
- Cache de contexto i18n: por sessão (não recalcular em cada skill)
- FX rates: cache 24h (Stripe atualiza diariamente)

---

## Limitações conhecidas

- Detecção funciona melhor com input > 20 palavras
- Sazonalidade chinesa/israelita/muçulmana usa datas lunares — exige lookup adicional em produção
- Compliance é simplificado (sempre consultar advogado local para casos críticos)
- Gírias evoluem rápido — revalidar tabelas anualmente

---

## Referências externas

- [Stripe Adaptive Pricing](https://docs.stripe.com/payments/currencies/localize-prices/adaptive-pricing)
- [Stripe FX Quotes API](https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api)
- [Stripe Supported Currencies](https://docs.stripe.com/currencies)
- [Hotmart Content Localization](https://hotmart.com/en/blog/content-localization)
- [Babbel: BR vs PT diferenças](https://pt.babbel.com/pt/magazine/16-palavras-com-significados-diferentes)
- [Motaword: BR-PT variantes](https://www.motaword.com/pt-BR/blog/brazilian-and-european-portuguese-key-differences-explained)
- [LatinoBridge: Brazilian Portuguese Translation](https://latinobridge.com/blog/brazilian-portuguese-translation/)
- [DHL E-commerce Calendar 2026](https://www.dhl.com/discover/en-ma/e-commerce-advice/e-commerce-trends/e-commerce-marketing-calendar)
- [Shopify E-commerce Localization](https://www.shopify.com/enterprise/blog/ecommerce-localization)
- [Entrepreneur: LATAM Ecommerce Calendar](https://www.entrepreneur.com/growing-a-business/mark-your-calendars-the-key-to-latin-american-ecommerce-is/317703)
- [FlavorCloud: Global Ecommerce Calendar](https://flavorcloud.com/resources/blog/global-ecommerce-shopping-calendar-2026)
- [Hansem: Localize Ecommerce for Local Holidays](https://hansem.com/blog/how-to-localize-your-ecommerce-content-for-local-holidays/)
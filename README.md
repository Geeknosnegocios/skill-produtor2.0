# Produtor Milionário 2.0 — Skills Bundle (Multi-Idioma + Auto-Iteração)

Skills oficiais do curso **Produtor Milionário 2.0 — Era IA**, com:

- 🌍 **i18n automático** — detecta idioma (PT-BR/PT-PT/EN-US/EN-UK/ES-MX/ES-AR/ES-ES/FR/DE/IT/JP/ZH), região, moeda, cultura, idade do público, sazonalidade e compliance (LGPD/RGPD/COPPA)
- 🔄 **AUTOLOOP** — cada skill gera 3 variantes (A/B/C), você escolhe 1, refina até 3 rounds, próxima skill dispara sozinha
- 📊 **20 fontes de mercado** — Tier 1 (8: pytrends, BrasilAPI, ReceitaWS, KDP, YouTube, GNews, Books, Domainsdb) + Tier 2 (6: Reddit, HN, SO, Quora, OpenCorp, Dev.to) + Tier 3 (6: TikTok CC, Pinterest, YT Comments, Medium, Substack, 4chan)
- 💳 **20+ gateways** — pesquisa automática (Cakto, Stripe, PayPal, LemonSqueezy, Mercado Pago, Asaas, etc) ranqueando por taxa + aprovação + idioma + métodos locais

> **NOVO v2.0:** agora cada skill fala **português BR, português PT, inglês, espanhol (MX/AR/ES), francês, alemão, italiano, japonês, chinês** automaticamente. Detecta moeda, idade do público, feriados locais e datas comemorativas (Black Friday, Dia das Mães, Thanksgiving, Singles Day, etc).

---

## Instalação

### Mac / Linux

```bash
curl -fsSL https://raw.githubusercontent.com/Geeknosnegocios/skill-produtor2.0/main/install.sh | bash
```

### Windows (PowerShell)

```powershell
irm https://raw.githubusercontent.com/Geeknosnegocios/skill-produtor2.0/main/install.ps1 | iex
```

Reinicie o Claude Code após instalar.

---

## Skills incluídas (13 total)

| Skill | Comando | O que faz |
|---|---|---|
| **pesquisar-nicho** ✨🌍 | `/pesquisar-nicho` | Valida nicho via **20 fontes** + i18n auto. Tier 1 = mercado (8), Tier 2 = pessoas (6), Tier 3 = trends (6: TikTok, Pinterest, YT Comments, Medium, Substack, 4chan). Scoring 0-100. Gera 3 variantes. |
| modelar-produto | `/modelar-produto` | Modela produto completo com briefing estruturado |
| criar-lowticket | `/criar-lowticket` | Cria produto low ticket do zero (briefing + copy + estrutura) + i18n |
| **AGENTE-COPY** | `/AGENTE-COPY` | Copy black: 5 headlines, bullets, value stack, VSL, 3 hooks Meta + i18n |
| **AGENTE-PAGINA** | `/AGENTE-PAGINA` | Página HTML de vendas (10 seções, Pollinations, anti-inspeção) + i18n |
| **AGENTE-CRIATIVO** | `/AGENTE-CRIATIVO` | Kit criativos Meta: VSL + UGC + carrosseis + imagens + hooks + i18n |
| skill-copywriting | _(automática)_ | Framework Eugene Schwartz |
| **checkout-setup** 💳🌍 | `/checkout-setup` | **NOVO** — pesquisa 20+ gateways (BR+global), ranqueia por taxa+aprovação+idioma+métodos locais. Substitui o antigo `/cakto-setup`. |
| skill-frontend | _(automática)_ | Padrões de página HTML de alta conversão |
| karpathy-guidelines | _(sempre ativa)_ | Princípios: pensar antes, mudanças cirúrgicas |
| **fop-install** | `/fop-install` | **Funil de Otimização do Pixel** — MetricaGeek + GeekPixel.js + CAPI server-side. **OBRIGATÓRIO antes de subir ads.** |
| **AUTOLOOP** 🔄 | _(automático)_ | Orquestrador: 3 variantes → escolha → 3 refinamentos → auto-chain |
| **i18n** 🌍 | _(automático)_ | Detecção idioma/região/moeda/cultura/sazonalidade/compliance — carregado por TODAS as skills |

---

## 🚀 Pipeline completo (com auto-chain)

```
1. /pesquisar-nicho [palavra-chave] [idioma opcional]
   → detecta idioma/região/moeda automaticamente
   → valida calor do nicho em 20 fontes (8 Tier 1 mercado + 6 Tier 2 pessoas + 6 Tier 3 trends, adaptadas por região)
   → gera 3 variantes de posicionamento (A/B/C)
   → você escolhe, refina até 3 rounds
   → veredicto 🔥🔥🔥 dispara próxima skill

2. /criar-lowticket [ideia]
   → consome briefing.json + contexto i18n (preço em moeda local)
   → gera briefing.md + estrutura + copy inicial

3. /AGENTE-COPY
   → consome briefing + i18n (tom, gírias, referências culturais)
   → gera 5 headlines · bullets · value stack · VSL · 3 hooks · 3 captions

4. /AGENTE-PAGINA
   → consome briefing + copy + i18n (idioma da página, moeda, ícones)
   → página HTML 10 seções, imagens Pollinations, animações
   → deploy: vercel --prod

5. /AGENTE-CRIATIVO
   → consome briefing + copy + i18n (sotaque regional, referências visuais)
   → VSL 60s (3 versões) · UGC 30s · carrosseis (3 ângulos) · imagens (5) · hooks (8)

6. /checkout-setup [produto]
   → detecta idioma/região/moeda do input
   → pesquisa 20+ gateways BR + global + LATAM + EU
   → ranqueia por taxa + aprovação + idioma + métodos locais
   → recomenda melhor com setup completo

7. /fop-install
   → pixel + CAPI server-side Match Quality 9+
   → OBRIGATÓRIO antes de subir ads
```

---

## 🌍 i18n — Cobertura completa

### Idiomas detectados (12)

| Idioma | Código | Região default | Moeda |
|---|---|---|---|
| 🇧🇷 Português BR | `pt-BR` | BR | R$ BRL |
| 🇵🇹 Português PT | `pt-PT` | PT | € EUR |
| 🇺🇸 Inglês US | `en-US` | US | $ USD |
| 🇬🇧 Inglês UK | `en-UK` | GB | £ GBP |
| 🇲🇽 Espanhol MX | `es-MX` | MX | Mex$ MXN |
| 🇦🇷 Espanhol AR | `es-AR` | AR | $ ARS |
| 🇪🇸 Espanhol ES | `es-ES` | ES | € EUR |
| 🇫🇷 Francês | `fr-FR` | FR | € EUR |
| 🇩🇪 Alemão | `de-DE` | DE | € EUR |
| 🇮🇹 Italiano | `it-IT` | IT | € EUR |
| 🇯🇵 Japonês | `ja-JP` | JP | ¥ JPY |
| 🇨🇳 Chinês | `zh-CN` | CN | ¥ CNY |

### Compliance por região

- 🇧🇷 BR: LGPD, CDC, ANVISA, Marco Civil
- 🇵🇹 PT/EU: RGPD, ASAE
- 🇺🇸 US: FTC, CAN-SPAM, COPPA, CCPA
- 🇲🇽 MX: LFPDPPP, PROFECO
- 🇨🇳 CN: PIPL, Cybersecurity Law
- 🇮🇳 IN: DPDP Act
- 🇯🇵 JP: APPI, 特定商取引法

### Sazonalidade (datas comemorativas automáticas)

- 🇧🇷 BR: Carnaval, Dia das Mães, Dia dos Namorados, Dia dos Pais, Black Friday, Natal, Reveillon
- 🇺🇸 US: Thanksgiving, Black Friday, Cyber Monday, Halloween, Christmas
- 🇨🇳 CN/Asia: Chinese New Year, Singles Day
- 🇮🇳 IN: Diwali
- 🌙 Muçulmanos: Ramadan
- 🌍 Global: Easter, Christmas, New Year

**Output i18n aplicado em:** copy (tom + gírias), moeda (BRL/USD/EUR), preço, referências culturais, idade do público, compliance, gateway de pagamento, método local (Pix/OXXO/Bizum/etc), data comemorativa ativa.

---

## 🔄 AUTOLOOP — Como funciona

Cada skill, ao ser invocada:

1. **Gera 3 variantes** A/B/C (Conservador / Strong-fit / Divergente)
2. **Para**: "qual você quer? (A/B/C/refinar)"
3. **Refina SÓ a escolhida** com seu feedback (v2)
4. **Repete até 3x** (v2 → v3 → v4) ou até você dizer "pronto"
5. **Auto-chain**: depois de aprovado, próxima skill dispara sozinha

**Comandos globais:**
- `autoloop:stop` — cancela
- `autoloop:skip` — pula próxima
- `autoloop:auto` / `:manual` — liga/desliga chain
- `autoloop:reset` — começa nova sessão
- `autoloop:status` — mostra estado atual

---

## 💳 checkout-setup — 20+ gateways pesquisados

Ranqueamento por:
- **% por venda** + taxa fixa
- **Taxa de aprovação**
- **Idioma suportado** (PT-BR/EN/ES/FR/DE/etc)
- **Métodos locais** (Pix, OXXO, Bizum, MB Way, etc)
- **Compliance** da região

### 🇧🇷 Brasil (Tier 1)
- **Asaas** — 1.09% + R$0.30 Pix (menor taxa BR)
- **Mercado Pago** — 4.99% + R$0.40
- **PagBank** — 4.99% + R$0.40
- **Cakto** — 8.99% + R$1
- **Kiwify / Hotmart / Cartpanda / Eduzz / Braip / Lastlink / PerfectPay**

### 🌍 Global (Tier 1)
- **Stripe** — 2.9% + $0.30, 135+ moedas (melhor)
- **PayPal** — 3.49% + $0.49
- **LemonSqueezy / Paddle / Gumroad / FastSpring / 2Checkout**

### 🇪🇺 Europa
- **Stripe EU** (SEPA, iDEAL)
- **Mollie / SumUp**

### 🇲🇽 LATAM
- **Mercado Pago LATAM** (OXXO, SPEI, Pix cross-border)
- **Clip (MX)**

---

## 🛠️ Scripts Python (opcionais)

```bash
cd scripts
pip install -r requirements.txt

# 14 fontes de mercado (8 Tier 1 + 6 Tier 2)
python enrich.py briefing "renda extra celular" --region BR

# Detecção i18n completa
python -c "from i18n import get_i18n_context; print(get_i18n_context('ebook para 60+, Brasil'))"

# Testes
python -m pytest tests/ -v
```

**Status:** 55/55 testes passando (11 enrich + 44 i18n).

---

## Uso rápido

```bash
# 1. Validar nicho (qualquer idioma)
/pesquisar-nicho renda extra celular
/pesquisar-nicho online course for US market

# 2. Criar produto
/criar-lowticket guia financeiro para casais

# 3. Copy
/AGENTE-COPY

# 4. Página HTML
/AGENTE-PAGINA

# 5. Criativos
/AGENTE-CRIATIVO

# 6. Gateway (escolhe o melhor pra você)
/checkout-setup pixia-primeiro-pix-em-minutos

# 7. Tracking (obrigatório)
/fop-install
```

---

## Requisitos

- [Claude Code](https://claude.ai/code)
- Git
- Python 3.10+ (opcional, pra rodar scripts/)
- Conta no gateway escolhido (Stripe/Cakto/etc)

---

## Mudanças técnicas v2.0 + v2.1

**v2.1 — Pegar Pessoas:**
- `scripts/sources_v2.py` (23KB) — 6 fontes Tier 2 pra capturar pessoas/dores/linguagem
  - Reddit — dorks + subreddits + pain_signals
  - HackerNews — trends tech via Algolia
  - Stack Overflow — termos técnicos + intenção
  - Quora (via DuckDuckGo) — perguntas longas
  - OpenCorporates — empresas + sócios BR
  - Dev.to — audiência dev + tags
- `tests/test_sources_v2.py` — 24 testes TDD (24/24 verde)
- `skills/pesquisar-nicho/references/tier2-sources.md` — referência Tier 2

**Total de fontes agora:** 14 (8 Tier 1 + 6 Tier 2)
**Total de testes v2.1:** 79/79 verde (11 enrich + 44 i18n + 24 sources_v2)

**v2.2 — Arsenal Expandido (NOVO):**
- `scripts/sources_v3.py` (27KB, 540 linhas, 25 testes) — 6 fontes Tier 3:
  - TikTok Creative Center (scraping DDG — top vídeos/ads BR)
  - Pinterest Trends (scraping DDG — pins trending, audiência feminina)
  - YouTube Comments (OAuth — copy direto do público + objeções)
  - Medium tags (long-form, audiência educada)
  - Substack (audiência pagante premium)
  - 4chan (nichos virgens underground)
- `tests/test_sources_v3.py` — 25 testes TDD (25/25 verde)
- `skills/pesquisar-nicho/references/tier3-sources.md` — referência Tier 3

**Total de fontes agora:** 20 (8 Tier 1 + 6 Tier 2 + 6 Tier 3)
**Total de testes v2.2:** 104/104 verde (11 enrich + 44 i18n + 24 sources_v2 + 25 sources_v3)
**Total de testes:** 79/79 verde (11 enrich + 44 i18n + 24 sources_v2)

**Novos arquivos v2.0:**
- `skills/i18n/SKILL.md` (20KB) — referência global i18n
- `skills/AUTOLOOP.md` (5KB) — orquestrador de iteração
- `skills/checkout-setup/SKILL.md` (11KB) — 20+ gateways
- `skills/checkout-setup/references/gateways.md` (11KB) — tabela completa
- `scripts/i18n.py` (25KB, 770 linhas) — detecção automática
- `tests/test_i18n.py` (10KB, 44 testes) — TDD
- `scripts/enrich.py` (24KB, 623 linhas, 11 testes) — 8 fontes Tier 1 de mercado
- `scripts/sources_v2.py` (23KB, 540 linhas, 24 testes) — 6 fontes Tier 2 de pessoas (NOVO v2.1)
- `skills/pesquisar-nicho/references/` — sources.md, decision-matrix.md, briefing-template.md
- `.env.example` — template de API keys

**Removido:**
- `skills/cakto-setup/` — substituído por `checkout-setup` (universal + i18n)

**Atualizado:**
- 7 skills ganharam cabeçalho `i18n AUTOMÁTICO` + AUTOLOOP
- README.md reescrito
- install.sh / install.ps1 (12 → 13 skills)
- .gitignore (limpo)

---

> Acesso ao curso: [geekacademy.site](https://geekacademy.site/)

## Licença

MIT (mantida pela Geeknosnegocios).
# Produtor Milionário 2.0 — Skills Bundle (Enriched)

Skills oficiais do curso **Produtor Milionário 2.0 — Era IA**, com **inteligência de mercado multi-fonte** e **auto-chain iterativo**.

Instala 12 skills no Claude Code com 1 comando. Cada skill **gera 3 variantes, itera com você até aprovar**, e dispara a próxima automaticamente.

> 🚀 **NOVO:** `/pesquisar-nicho` agora valida nichos usando **8 fontes gratuitas** (pytrends, BrasilAPI, ReceitaWS, KDP-Intelligence, YouTube, GNews, Google Books, Domainsdb) — score 0-100 com veredicto 🔥🔥🔥/🔥🔥/🔥/❌.
>
> 🔄 **NOVO:** `AUTOLOOP.md` orquestrador — cada skill gera **3 variantes (A/B/C)**, você escolhe 1, refina até **3 rounds**, e a próxima skill dispara sozinha.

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

## Skills incluídas (12 total)

| Skill | Comando | O que faz |
|---|---|---|
| **pesquisar-nicho** ✨ | `/pesquisar-nicho` | Valida nicho via **8 fontes** (pytrends, BrasilAPI, KDP-Intelligence, YouTube, GNews, Google Books, Domainsdb, ReceitaWS). Scoring 0-100. Gera 3 variantes. |
| modelar-produto | `/modelar-produto` | Modela produto completo com briefing estruturado |
| criar-lowticket | `/criar-lowticket` | Cria produto low ticket do zero (briefing + copy + estrutura) |
| **AGENTE-COPY** | `/AGENTE-COPY` | Copy black: 5 headlines, bullets, value stack, VSL, 3 hooks Meta, captions |
| **AGENTE-PAGINA** | `/AGENTE-PAGINA` | Página HTML de vendas (10 seções, Pollinations, anti-inspeção) — pronta Vercel |
| **AGENTE-CRIATIVO** | `/AGENTE-CRIATIVO` | Kit criativos Meta: VSL 60s (3 ângulos) + UGC 30s + 3 carrosseis + 5 imagens + 8 hooks |
| skill-copywriting | _(automática)_ | Framework Eugene Schwartz — copy de resposta direta |
| cakto-setup | `/cakto-setup` | Funil completo: front + OB + 2 upsells + 2 downsells |
| skill-frontend | _(automática)_ | Padrões de página HTML de alta conversão |
| karpathy-guidelines | _(sempre ativa)_ | Princípios: pensar antes, mudanças cirúrgicas |
| **fop-install** | `/fop-install` | **Funil de Otimização do Pixel** — MetricaGeek + GeekPixel.js + CAPI server-side. **OBRIGATÓRIO antes de subir ads.** |
| **AUTOLOOP** ✨ | _(automático)_ | Orquestrador de iteração + auto-chain entre skills |

---

## 🚀 Pipeline completo (com auto-chain)

```
1. /pesquisar-nicho [palavra-chave]
   → valida calor do nicho em 8 fontes, gera 3 variantes de posicionamento
   → você escolhe A/B/C, refina até 3 rounds
   → veredicto 🔥🔥🔥 dispara próxima skill automaticamente

2. /criar-lowticket [ideia]
   → consome briefing.json do passo 1 (preço, formato, ângulo já definidos)
   → gera briefing.md + estrutura + copy inicial

3. /AGENTE-COPY
   → consome briefing.json + copy-black
   → gera 5 headlines · bullets · value stack · VSL · 3 hooks · 3 captions
   → itera com você (3 variantes A/B/C + 3 refinamentos)

4. /AGENTE-PAGINA
   → consome briefing.json + copy-black
   → página HTML 10 seções, imagens Pollinations, animações
   → deploy: vercel --prod

5. /AGENTE-CRIATIVO
   → consome briefing.json + copy-black
   → VSL 60s (3 versões) · UGC 30s · carrosseis (3 ângulos) · imagens (5) · hooks (8)

6. /cakto-setup [produto]
   → monta funil: front + OB + 2 upsells + 2 downsells

7. /fop-install
   → pixel + CAPI server-side Match Quality 9+
   → OBRIGATÓRIO antes de subir ads
```

---

## 🎯 Diferenciais desta versão

### 1. Inteligência de mercado multi-fonte

Antes: `/pesquisar-nicho` consultava **1 fonte** (Meta Ads Library via SearchAPI.io).
Agora: **8 fontes** combinam sinais pra dar score 0-100:

| Fonte | O que detecta | Custo |
|---|---|---|
| pytrends | Curva de interesse Google BR 90d | Free |
| BrasilAPI | Concorrentes BR (CNPJ/CNAE) | Free |
| ReceitaWS | Receita Federal via CNPJ | Free (3 req/min) |
| KDP-Intelligence | Demand + competition + revenue ebook | Free |
| YouTube Data API v3 | Trending BR + busca | Free quota |
| GNews | Volume de notícias 90d | Free 100/dia |
| Google Books | Livros BR-PT publicados | Free |
| Domainsdb | Domínios registrados | Free |

**Score combinado** gera veredicto 🔥🔥🔥/🔥🔥/🔥/❌ com decisão clara.

### 2. Auto-chain (sem digitação manual)

Antes: você digitava `/criar-lowticket`, depois `/AGENTE-COPY`, etc.
Agora: **a próxima skill dispara sozinha** quando você aprova a anterior (score ≥ 80%).

**Controle:**
- `autoloop:stop` — cancela tudo
- `autoloop:skip` — pula próxima skill
- `autoloop:auto` / `:manual` — liga/desliga auto-chain
- `autoloop:reset` — começa nova sessão

### 3. Iteração por skill (3 variantes + 3 refinamentos)

Antes: skill gerava 1 versão, você aceitava ou recomeçava.
Agora: skill gera **3 variantes A/B/C**, você escolhe 1, refina até **3 rounds** (v2, v3, v4) com checkpoint em cada.

**Sub-comandos por skill:**
```
/pesquisar-nicho:validar [kw]      # scoring completo
/pesquisar-nicho:expandir [kw]     # só dados brutos
/pesquisar-nicho:comparar [k1] [k2] # head-to-head

/criar-lowticket:briefing / :copy / :pagina / :full / :reset
/AGENTE-COPY:headlines / :vsl / :emails / :full
/AGENTE-CRIATIVO:vsl / :ugc / :carrossel / :estatico / :full
/AGENTE-PAGINA:hero / :full / :variants / :tweaks
/cakto-setup:front / :upsell / :downsell / :full
/fop-install:install / :verify / :repair
```

### 4. Segurança (API keys)

Antes: 1 API key **hardcoded** no `pesquisar-nicho/SKILL.md` (perigoso!).
Agora: **.env** com 6 keys opcionais. Sem keys = funciona com mocks.

```bash
# .env (NÃO commitar — já no .gitignore)
GNEWS_API_KEY=...
YOUTUBE_API_KEY=...
GOOGLE_BOOKS_API_KEY=...
KDP_INTELLIGENCE_KEY=...
SEARCHAPI_IO_KEY=...
```

---

## 🔬 Script de enriquecimento (Python opcional)

Quem quiser rodar a pesquisa de mercado **sem Claude Code**:

```bash
cd scripts
pip install -r requirements.txt

# Roda as 8 fontes e gera briefing JSON + MD
python enrich.py briefing "renda extra celular" --region BR

# Compara 2 nichos head-to-head
python enrich.py compare "emagrecimento" "renda extra"

# Saída raw de 1 fonte
python enrich.py source kdp "investimentos para iniciantes"
```

**Testes:** `python -m pytest tests/ -v` (11 testes, 100% verde)

---

## Uso rápido

```bash
# Validar nicho com 8 fontes
/pesquisar-nicho renda extra celular

# Criar produto do zero (consome briefing se existir)
/criar-lowticket guia financeiro para casais

# Copy depois do briefing
/AGENTE-COPY

# Página HTML depois da copy
/AGENTE-PAGINA

# Kit de criativos para Meta Ads
/AGENTE-CRIATIVO

# Montar funil no Cakto
/cakto-setup [nome-produto]

# Tracking avançado (obrigatório antes de subir ads)
/fop-install
```

---

## Requisitos

- [Claude Code](https://claude.ai/code) instalado
- Git instalado
- Python 3.10+ (opcional, só pra rodar `scripts/enrich.py`)
- Conta Cakto (pra `/cakto-setup`)
- Conta Google Cloud (opcional, pra YouTube + Google Books APIs)

---

## Mudanças técnicas nesta versão

- **+3 arquivos** novos em `skills/pesquisar-nicho/references/`: sources.md, decision-matrix.md, briefing-template.md
- **`skills/AUTOLOOP.md`** novo — orquestrador de iteração
- **`scripts/enrich.py`** novo — orquestrador Python das 8 fontes (623 linhas, 11 testes)
- **6 skills atualizadas** com leitura obrigatória do AUTOLOOP.md + integração com briefing
- **API key hardcoded removida** — movida pra `.env`
- **`.env.example`** criado, `.env` no `.gitignore`

---

> Acesso ao curso: [geekacademy.site](https://geekacademy.site/)

## Licença

MIT (mantida pela Geeknosnegocios).
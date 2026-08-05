# /pesquisar-nicho — Inteligência de Mercado Multi-Fonte

Valida qualquer nicho low ticket usando **8 fontes de dados** antes de criar produto. Gera 3 variantes de posicionamento, itera até você aprovar, e encadeia automaticamente com a próxima skill do pipeline.

**i18n AUTOMÁTICO:** Este skill consulta `skills/i18n/SKILL.md` para detectar idioma, região, moeda, cultura, idade e sazonalidade do input. Adapta fontes pesquisadas, scoring, gírias e compliance.

**Fontes (Tier 1 + 2, todas gratuitas):**

**Tier 1 — Inteligência de mercado (8 fontes):**
1. **pytrends** — Google Trends BR (curva 90d)
2. **BrasilAPI** — CNPJ/CEP/IBGE/Feriados (concorrentes BR)
3. **ReceitaWS** — Receita Federal via CNPJ (fallback)
4. **KDP-Intelligence** — demand/competition/revenue de nicho ebook
5. **YouTube Data API v3** — trending BR + busca
6. **GNews** — volume de notícias 90d (proxy tração editorial)
7. **Google Books** — livros BR-PT sobre nicho
8. **Domainsdb** — domínios registrados com keyword (saturação)

**Tier 2 — Pegar pessoas (6 fontes, NOVO v2.1):**
9. **Reddit** — posts + comunidades + dores (linguagem do público)
10. **HackerNews** — trends tech/empreendedorismo
11. **Stack Overflow** — termos técnicos + intenção
12. **Quora** (via DuckDuckGo) — perguntas longas (intenção profunda)
13. **OpenCorporates** — empresas + sócios + emails (concorrentes)
14. **Dev.to** — artigos + tags + reactions (dev audience)

**Tier 3 — Arsenal expandido (6 fontes, NOVO v2.2):**
15. **TikTok Creative Center** — top vídeos/ads BR + hashtags virais (scraping)
16. **Pinterest Trends** — pins trending + audiência feminina (scraping)
17. **YouTube Comments** — copy direto do público + objeções (requer YOUTUBE_API_KEY)
18. **Medium tags** — long-form + audiência educada (scraping)
19. **Substack** — newsletters = audiência pagante (scraping)
20. **4chan** — boards underground + detecção de nichos virgens (API oficial)

Detalhes em `references/tier2-sources.md` e `references/tier3-sources.md`.

---

## Como usar

```
/pesquisar-nicho [palavra-chave]
/pesquisar-nicho emagrecimento 30 dias
/pesquisar-nicho planilha casal finanças
/pesquisar-nicho reconquistar ex
```

**Sub-comandos (modo iterativo):**
```
/pesquisar-nicho:validar [kw]      # roda as 8 fontes, scoring 🔥🔥🔥/🔥🔥/🔥/❌
/pesquisar-nicho:expandir [kw]     # só dados brutos, sem scoring
/pesquisar-nicho:comparar [kw1] [kw2]  # head-to-head de 2 nichos
```

---

## O que o skill faz (loop de iteração automático)

1. **Coleta paralela** das 8 fontes via `scripts/enrich.py`
2. **Calcula scoring** conforme `references/decision-matrix.md`
3. **Gera 3 variantes** de posicionamento:
   - **A) Conservador** — ângulo seguro, preço baixo, copy emocional
   - **B) Strong-fit** — melhor interpretação dos dados, preço médio, copy técnico
   - **C) Divergente** — ângulo único, preço premium, copy disruptivo
4. **Para e pergunta**: "qual você quer? (A/B/C/refinar)"
5. **Refina SÓ a escolhida** com seu feedback (v2)
6. **Repete até 3x** (v2 → v3 → v4) ou até você dizer "pronto"
7. **Auto-chain**: se você aprovar v4 e o veredicto for 🔥🔥🔥, dispara `/criar-lowticket` automaticamente

---

## API keys (configurar 1x em `.env`)

```bash
# .env (NÃO commitar — já está no .gitignore)
GNEWS_API_KEY=...          # 100 req/dia free (gnews.io)
YOUTUBE_API_KEY=...        # Google Cloud Console (free quota generosa)
GOOGLE_BOOKS_API_KEY=...   # OAuth Google (free)
KDP_INTELLIGENCE_KEY=...   # opcional (sem key funciona com rate-limit baixo)
SEARCHAPI_IO_KEY=...       # Meta Ads Library via SearchAPI.io
```

**Sem keys configuradas:** o skill funciona com mocks/stubs + aviso `__warning__`. Você ainda vê o briefing completo, só não tem dados reais.

---

## Output esperado

```markdown
# NICHO: [palavra-chave]
DATA: [YYYY-MM-DD]

## SCORING (8 fontes)

| Fonte | Status | Dado |
|-------|--------|------|
| pytrends | ✅ | média 78, pico 2026-06-15 (em alta +12%) |
| brasilapi | ✅ | 47 empresas com CNAE relacionado |
| receitaws | ⚠️ | rate-limit 3/min, 3/47 validados |
| kdp | ✅ | demand 72, competition 45, rev $850-$2400/mês |
| youtube | ✅ | top 10 vídeos trending BR categoria Educação |
| gnews | ✅ | 234 notícias últimos 90d |
| books | ✅ | 18 livros BR-PT publicados |
| domainsdb | ✅ | 1247 domínios .com.br |

## VEREDICTO: 🔥🔥🔥 ENTRAR AGORA
MOTIVO: Alta demanda KDP + volume YouTube + 18 livros BR = mercado formado

## 3 VARIANTES

### A) CONSERVADOR — R$47 — Ebook simples
- Ângulo: "Guia prático para [dor]"
- Headline: "O método X para conseguir Y em 30 dias"
- Copy hook 3s: "Você não precisa de mais disciplina. Só do método certo."

### B) STRONG-FIT — R$97 — Ebook + planilha
- Ângulo: "Sistema completo validado em 18 fontes"
- Headline: "O sistema que [X pessoas] já usaram para [resultado Y]"
- Copy hook 3s: "Eu analisei 18 fontes. Esse é o único caminho."

### C) DIVERGENTE — R$197 — Mentoria gravada
- Ângulo: "O anti-método — porque os outros não funcionam"
- Headline: "Pare de tentar [método comum]. Faça [novo ângulo]."
- Copy hook 3s: "O que ninguém te conta sobre [nicho]."

## QUAL VOCÊ QUER? (A/B/C/refinar)
```

---

## Regra de decisão (resumo)

| Ads ativos BR | Demanda KDP | Trends BR | Veredicto |
|---|---|---|---|
| > 100 | > 70 | alta+ | 🔥🔥🔥 Entrar agora |
| > 100 | > 70 | janela | 🔥🔥🔥 Urgente |
| 50–100 | 40–70 | estável | 🔥🔥 Entrar |
| 10–50 | 20–40 | — | 🔥 Monitorar |
| < 10 | < 20 | baixa | ❌ Evitar ou virgem |

**Detalhes completos:** `references/decision-matrix.md`

---

## Script de enriquecimento (Python opcional)

Para rodar manualmente sem Claude Code:

```bash
cd scripts
pip install -r requirements.txt
python enrich.py briefing "renda extra celular" --region BR
```

**Saída:** JSON + Markdown prontos pra colar no briefing.md.

**Testes:**
```bash
python -m pytest tests/ -v
```

---

## Integração com pipeline

Depois de `/pesquisar-nicho` aprovado com 🔥🔥🔥:

```
/pesquisar-nicho  (🔥🔥🔥 aprovado)
   ↓ auto-chain
/criar-lowticket  (consome briefing.json)
   ↓
/AGENTE-COPY      (consome briefing.json + copy-black)
   ↓
/AGENTE-PAGINA    (consome briefing.json + copy-black)
   ↓
/AGENTE-CRIATIVO  (consome briefing.json + copy-black)
   ↓
/cakto-setup      (consome tudo)
   ↓
/fop-install      (obrigatório antes de subir ads)
```

Para desligar auto-chain: `autoloop:stop` (veja `AUTOLOOP.md`).
# /criar-lowticket — Criação Completa de Produto Low Ticket

Cria um produto digital low ticket do zero: estrutura, copy black, página com imagens e brief de criativo Meta.

**LEITURA OBRIGATÓRIA ANTES:** `skills/AUTOLOOP.md` (sistema de iteração 3 variantes + 3 refinamentos).

**i18n AUTOMÁTICO:** Este skill consulta `skills/i18n/SKILL.md` para detectar idioma, região, moeda, cultura, idade e sazonalidade do input. Adapta briefing, preço em moeda local e compliance.

## Como usar

```
/criar-lowticket [ideia]
/criar-lowticket ebook receitas para diabéticos
/criar-lowticket guia desparasitação natural
/criar-lowticket planilha financeira do casal
```

**Sub-comandos (modo iterativo — veja AUTOLOOP.md):**
```
/criar-lowticket:briefing [ideia]   # só briefing estruturado
/criar-lowticket:copy [ideia]       # só copy black
/criar-lowticket:pagina [ideia]     # só página HTML
/criar-lowticket:full [ideia]       # tudo de uma vez (default)
/criar-lowticket:reset              # limpa briefing-ativo e state
```

---

## Consumir briefing do /pesquisar-nicho (novo!)

Se `operacoes/lowticket/briefing/[nicho]-[data].json` existir, este skill **lê e usa** automaticamente:
- `variantes[aprovada].preco/format/angulo` → preenche título, formato, ângulo
- `fontes.youtube.top_5_videos` → usa como prova social nos bullets
- `fontes.gnews.top_manchetes` → extrai hooks emocionais
- `score` → se < 60, pede confirmação antes de prosseguir

**Sem briefing:** gera produto do zero via `/criar-lowticket [ideia]` (modo legado).

---

## O que o skill faz

1. Define o produto: título (3 opções A/B/C com ângulos distintos), subtítulo, promessa principal
2. Define público, dor principal, emoção dominante e ângulo de copy
3. Cria estrutura completa do conteúdo (índice detalhado)
4. Define formato de entrega: PDF / Planilha / HTML / Protocolo
5. Gera copy black da página de vendas (headline × 5, bullets × 7+, value stack, garantia, CTAs, hooks Meta)
6. Gera brief criativo para Meta Ads (vídeo 30s + carrossel 5 slides)
7. Adiciona automaticamente ao pipeline com `/pipeline-lowticket add`

---

## Estrutura de um produto low ticket ideal

### PDF / Ebook
- 20–60 páginas · capítulos curtos (2–4 páginas) · checklist no final
- Design simples (Canva template) · entrega via Kiwify / Hotmart

### Planilha
- Google Sheets com proteção de fórmulas · aba de instruções
- Dashboard visual automático · entrega via link de cópia protegida

### Template / Pack
- ZIP organizado + guia de uso PDF · entrega via link Drive ou Hotmart

---

## Preços por formato

| Formato | Profundidade | Preço |
|---|---|---|
| PDF simples | 15–25 páginas | R$10–17 |
| PDF robusto | 30–60 páginas + bônus | R$27–37 |
| PDF premium | 60+ páginas + checklist | R$47 |
| Planilha | Automatizada + instruções | R$27–47 |
| Pack de templates | 10–30 peças | R$17–37 |

---

## Copy black — estrutura obrigatória

Seguir skill-copywriting.md. Nível black:

1. **Headlines (5):** ego · dor · FOMO · revelação · identidade
2. **Hook Meta 3s (3 versões):** brutal, para no scroll
3. **Bullets (7+):** [resultado] + [como/sem o quê] — últimos 2 provocam medo de perder
4. **Value stack:** cada entregável com valor individual → total riscado → preço real
5. **Garantia:** seca, confiante, pode virar provocação
6. **CTAs (3):** resultado · urgência · provocação
7. **Captions Meta (3):** ego · FOMO · resultado

---

## Brief criativo — vídeo 30s (Meta)

```
[0-3s]   HOOK: afirmação brutal que para o scroll (ego ou dor)
[3-10s]  DOR: descreve a situação atual com linguagem espelho
[10-20s] SOLUÇÃO: apresenta o produto como a virada
[20-25s] PROVA: número específico, resultado concreto
[25-30s] CTA: "link na bio" / "arrasta pra cima" / "link nos comentários"
```

---

## Brief criativo — carrossel 5 slides (Meta/Instagram)

```
Slide 1: Hook visual + headline provocativa (para o scroll)
Slide 2: Dor em 3 bullets (linguagem espelho)
Slide 3: Solução — apresenta o produto
Slide 4: O que vem dentro (value stack visual)
Slide 5: Preço + urgência + CTA ManyChat keyword
```

---

## Output do skill

Cria subpasta `operacoes/lowticket/produtos-modelados/[slug]/` com:
- `briefing.md` — visão geral + público + funil
- `copy-black.md` — copy completa (headlines, bullets, value stack, hooks, captions)
- `entregavel-pdf.md` — conteúdo completo do produto

Após criar: "Quer a página HTML de vendas? Rode `/AGENTE-PAGINA`."

---

## Pipeline completo lowticket (referência)

1. `/criar-lowticket [ideia]` — briefing + copy + entregável
2. `/AGENTE-PAGINA` — página HTML pronta
3. `/AGENTE-CRIATIVO` — criativos Meta Ads
4. `/cakto-setup` (ou `/pesquisar-nicho` antes) — funil Cakto + checkout
5. **`/fop-install`** — **OBRIGATÓRIO** — Pixel + CAPI + Match Quality 9+ via MetricaGeek
6. Deploy Vercel + ativar campanhas Meta

Cada produto **DEVE** terminar com `/fop-install` antes do deploy. Sem FOP, tracking fica em Match Quality 4-6 (algoritmo Meta otimiza pior, CPM/CPA piora 20-30%).

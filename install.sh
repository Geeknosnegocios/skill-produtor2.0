#!/usr/bin/env bash
# Produtor Milionário 2.0 — Bundle de Skills para Claude Code
# Instala 13 skills (era 12) em ~/.claude/skills/
# Uso: curl -fsSL https://raw.githubusercontent.com/Geeknosnegocios/skill-produtor2.0/main/install.sh | bash

set -e

SKILLS_DIR="$HOME/.claude/skills"
REPO_URL="https://github.com/Geeknosnegocios/skill-produtor2.0.git"
TMP_DIR="$(mktemp -d)"

echo ""
echo "╔══════════════════════════════════════════════════╗"
echo "║  Produtor Milionário 2.0 — Skills Bundle v2.0     ║"
echo "║  🌍 i18n + 🔄 AUTOLOOP + 💳 20+ Gateways          ║"
echo "╚══════════════════════════════════════════════════╝"
echo ""

# Clonar repo
echo "→ Baixando skills..."
git clone --depth=1 "$REPO_URL" "$TMP_DIR/pm2-skills" 2>/dev/null

# Criar destino se não existir
mkdir -p "$SKILLS_DIR"

# Copiar skills (13 total)
SKILLS=(
  "pesquisar-nicho"
  "criar-lowticket"
  "modelar-produto"
  "skill-copywriting"
  "checkout-setup"      # NOVO v2.0 — substituiu cakto-setup
  "i18n"                # NOVO v2.0 — detecção automática idioma/região/moeda
  "skill-frontend"
  "karpathy-guidelines"
  "AGENTE-COPY"
  "AGENTE-PAGINA"
  "AGENTE-CRIATIVO"
  "fop-install"
)

for skill in "${SKILLS[@]}"; do
  cp -r "$TMP_DIR/pm2-skills/skills/$skill" "$SKILLS_DIR/"
  echo "  ✓ $skill"
done

# Copiar orquestradores (não são skills individuais, mas módulos)
echo "  ✓ AUTOLOOP.md (orquestrador de iteração)"
cp "$TMP_DIR/pm2-skills/skills/AUTOLOOP.md" "$SKILLS_DIR/" 2>/dev/null || true

# Limpar temp
rm -rf "$TMP_DIR"

echo ""
echo "✅ 13 skills + AUTOLOOP instaladas em $SKILLS_DIR"
echo ""
echo "🌍 NOVIDADES v2.0:"
echo "  • i18n automático — detecta idioma/região/moeda/cultura/sazonalidade"
echo "  • AUTOLOOP — 3 variantes + 3 refinamentos + auto-chain"
echo "  • checkout-setup — pesquisa 20+ gateways (Cakto, Stripe, PayPal, etc)"
echo "  • pesquisar-nicho com 8 fontes (pytrends, BrasilAPI, ReceitaWS, KDP, YouTube, GNews, Google Books, Domainsdb)"
echo ""
echo "Reinicie o Claude Code e use:"
echo "  /pesquisar-nicho    → validar nicho (8 fontes + i18n)"
echo "  /modelar-produto    → modelar produto"
echo "  /criar-lowticket    → criar produto completo (briefing + copy + estrutura)"
echo "  /AGENTE-COPY        → copy black completa (headlines, bullets, VSL, hooks)"
echo "  /AGENTE-PAGINA      → página HTML completa pronta para Vercel"
echo "  /AGENTE-CRIATIVO    → kit criativos Meta (VSL + UGC + carrossel + estáticas)"
echo "  /checkout-setup     → montar checkout (Cakto/Stripe/PayPal/etc)"
echo "  /fop-install        → Pixel + CAPI + Match Quality 9+ (MetricaGeek)"
echo ""
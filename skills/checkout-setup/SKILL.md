# /checkout-setup — Gateway Universal com Detecção Automática de Idioma/Moeda

Pesquisa **20+ gateways de pagamento globais + BR** e recomenda o **melhor pro seu produto** baseado em:
- **% por venda** (taxa principal)
- **Taxa de aprovação** (conversão efetiva)
- **Suporte ao idioma do input** (PT-BR, PT-PT, EN, ES, etc)
- **Moeda aceita** (BRL, USD, EUR, GBP, MXN, etc)
- **Métodos locais** (Pix, Boleto, OXXO, Multibanco, etc)

**Detecção automática:** o skill detecta o **idioma do seu input** e **adapta a recomendação + responde no mesmo idioma**.

---

## Como usar

```
/checkout-setup [descrição do produto]
/checkout-setup ebook de receitas para diabéticos (BR)
/checkout-setup online course about AI for marketers (US)
/checkout-setup curso de programación para principiantes (ES/MX)
/checkout-setup digital product for UK market
/checkout-setup SaaS recurring billing
```

**Sub-comandos:**
```
/checkout-setup:recomendar [produto]   # ranking completo
/checkout-setup:comparar [gw1] [gw2]   # head-to-head
/checkout-setup:br [produto]           # força modo Brasil
/checkout-setup:intl [produto]         # força modo internacional
/checkout-setup:recurring [produto]    # foca em gateways de assinatura
/checkout-setup:multi [produto]        # multi-moeda + i18n
```

---

## Detecção automática

Ao receber input, o skill:

1. **Detecta idioma** (PT-BR / PT-PT / EN-US / EN-UK / ES-MX / ES-AR / etc) usando heurística de palavras + caracteres
2. **Detecta moeda provável** (BRL / USD / EUR / GBP / MXN / ARS / COP / CLP / JPY / CNY / INR / AUD)
3. **Detecta região** (Brasil / LATAM / USA / EU / UK / Global)
4. **Detecta tipo de produto** (digital / físico / serviço / assinatura / evento / comunidade)
5. **Detecta prioridade** (menor taxa / mais conversão / mais simples / melhor split / recorrência)

**Exemplo:**
```
Input: "ebook de receitas para diabéticos, quero vender no Brasil com Pix"
       ↓ detecta
Idioma: pt-BR | Moeda: BRL | Região: BR | Tipo: digital | Prioridade: implícita (Pix)
       ↓ recomenda
1. Cakto (8.99% + R$1) ou Pix direto via Asaas/PagSeguro
2. Kiwify (9.99%)
3. Hotmart (9.9% + R$1)
```

```
Input: "online course for US market, want Stripe"
       ↓ detecta
Idioma: en-US | Moeda: USD | Região: US | Tipo: digital | Prioridade: Stripe
       ↓ recomenda
1. Stripe (2.9% + $0.30, approval ~95%)
2. PayPal (3.49% + $0.49, approval ~88%)
3. LemonSqueezy (5% + $0.50, approval ~94% — handles global tax)
```

---

## 20+ Gateways pesquisados (Tier 1+2)

### 🇧🇷 Brasil (taxa em BRL)
| Gateway | Taxa % | Taxa fixa | Aprovação | Pix | Boleto | Cartão | Split | Recorrência | Idioma |
|---|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Cakto** | 8.99% | R$1,00 | ~85% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR |
| **Kiwify** | 9.99% | R$0 | ~83% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR |
| **Hotmart** | 9.9% | R$1,00 | ~80% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR/EN/ES |
| **Cartpanda** | 8.99% | R$0 | ~82% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR |
| **Braip** | 9.9% | R$0 | ~78% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR |
| **Lastlink** | 9.9% | R$0 | ~80% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR |
| **Eduzz** | 9.9% | R$0 | ~75% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR |
| **PerfectPay** | 9.9% | R$0 | ~80% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR |
| **Asaas** (Pix direto) | 1.09% | R$0.30 | ~95% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR |
| **Mercado Pago** | 4.99% | R$0.40 | ~90% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR/ES |
| **PagBank / PagSeguro** | 4.99% | R$0.40 | ~88% | ✅ | ✅ | ✅ | ✅ | ✅ | PT-BR |

### 🌍 Internacional (taxa em USD)
| Gateway | Taxa % | Taxa fixa | Aprovação | Multi-moeda | i18n | Recorrência | Idioma |
|---|---:|---:|---:|:-:|:-:|:-:|:-:|
| **Stripe** | 2.9% | $0.30 | ~95% | ✅ (135+) | ✅ | ✅ | EN (todos via dashboard) |
| **PayPal** | 3.49% | $0.49 | ~88% | ✅ (25) | ✅ | ✅ | EN/ES/PT |
| **LemonSqueezy** | 5% | $0.50 | ~94% | ✅ (multi) | ✅ | ✅ | EN |
| **Gumroad** | 10% | $0 | ~92% | ✅ (multi) | ✅ | ❌ | EN |
| **Paddle** | 5% | $0.50 | ~93% | ✅ (multi) | ✅ | ✅ | EN |
| **FastSpring** | 5.9% | $0.95 | ~91% | ✅ (multi) | ✅ | ✅ | EN |
| **2Checkout** | 3.5% | $0.35 | ~89% | ✅ (multi) | ✅ | ✅ | EN |
| **SamCart** | 2% (Basic) | $0 | ~87% | ❌ (USD/EUR) | ❌ | ✅ | EN |
| **ThriveCart** | 0% (one-time) | $0 | — | ✅ | ❌ | ✅ | EN |
| **ClickFunnels** | 3.9% (Etison) | $0 | — | ❌ (USD) | ❌ | ✅ | EN |
| **Square** | 2.9% | $0.30 | ~94% | ❌ (USD/UK/AU) | ❌ | ✅ | EN |
| **Recurly** | 2.5%–10% | — | ~96% | ✅ (multi) | ❌ | ✅ (subscription) | EN |
| **Chargebee** | 0.75% | $0 | — | ✅ (multi) | ❌ | ✅ (subscription) | EN |
| **Polar** | 4% + 40¢ | — | ~93% | ✅ | ❌ | ✅ (subscription) | EN |
| **Mercado Pago INT** | 4.99% | $0.40 | ~90% | ✅ LATAM | ✅ | ✅ | PT-BR/ES |

### 🇪🇺 Europa (taxa em EUR)
| Gateway | Taxa % | Taxa fixa | Aprovação | Métodos | Idioma |
|---|---:|---:|---:|---|:-:|
| **Stripe EU** | 1.4% (SEPA) + 0.25€ | — | ~96% | SEPA, iDEAL, Bancontact | EN/DE/FR |
| **Mollie** | 1.8% (cartão) | €0.25 | ~94% | iDEAL, Bancontact, SEPA | EN/NL |
| **SumUp** | 1.69% | €0 | ~93% | cartão, Google Pay | EN/DE |
| **PayPal EU** | 3.49% | €0.49 | ~88% | PayPal, cartão | EN/DE/FR |

---

## Critérios de scoring (0-100)

```
score = (
  custo_normalized  * 0.30 +  // menor % + taxa fixa = melhor (invertido)
  aprovacao         * 0.30 +  // taxa de aprovação reportada
  idioma_match      * 0.20 +  // 100 se idioma principal, 50 se secundário, 0 se não suporta
  metodos_locais    * 0.10 +  // 100 se todos (Pix/Boleto/etc), proporcional
  facilidade_setup  * 0.10    // 0-100 baseado em onboarding docs
)
```

**Output JSON:**
```json
{
  "input_detectado": {
    "idioma": "pt-BR",
    "moeda": "BRL",
    "regiao": "BR",
    "tipo_produto": "digital",
    "prioridade": "menor_taxa"
  },
  "ranking": [
    {
      "rank": 1,
      "gateway": "Asaas (Pix direto)",
      "score": 92,
      "taxa_pct": 1.09,
      "taxa_fixa": 0.30,
      "aprovacao_pct": 95,
      "idiomas": ["pt-BR"],
      "metodos": ["pix", "boleto", "cartao"],
      "setup_min": 15,
      "url": "https://asaas.com",
      "porque": "Menor taxa + Pix nativo + recorrência + split"
    },
    { "rank": 2, "gateway": "Mercado Pago", "score": 87, "..." },
    { "rank": 3, "gateway": "PagBank", "score": 85, "..." },
    { "rank": 4, "gateway": "Cakto", "score": 81, "..." },
    { "rank": 5, "gateway": "Stripe (Pix global)", "score": 78, "..." }
  ],
  "recomendacao_final": "Asaas",
  "alternativas": ["Mercado Pago", "PagBank"],
  "red_flags": []
}
```

---

## Setup por gateway (após escolher)

```
/checkout-setup:setup asaas
/checkout-setup:setup stripe
/checkout-setup:setup cakto
```

Cada setup tem fluxo próprio:
1. **Criar conta** (link direto + instruções)
2. **Configurar produto** (preço, descrição, moeda)
3. **Webhook** (se recorrência / split)
4. **Pixel** (Meta, Google Ads, TikTok)
5. **Testar compra** (sandbox ou cartão teste)
6. **Deploy** (atualizar HTML da página)

---

## Comparação head-to-head

```
/checkout-setup:comparar cakto kiwify hotmart
/checkout-setup:comparar stripe paypal lemonsqueezy
/checkout-setup:comparar asaas mercadopago pagseguro
```

Output: tabela lado-a-lado + veredicto.

---

## Recorrência / Assinatura

Se o produto é recorrente (SaaS, membership, comunidade):

| Gateway | Melhor para | Taxa típica |
|---|---|---|
| **Stripe Billing** | SaaS B2B global | 0.5% + 2.9% + $0.30 |
| **Recurly** | Subscription Enterprise | 2.5%-10% |
| **Chargebee** | Subscription mid-market | 0.75% |
| **Paddle** | SaaS com VAT/tax incluído | 5% + $0.50 |
| **Hotmart Club** | Cursos online recorrentes | 9.9% |
| **Asaas** | Pix recorrente BR | 1.09% + R$0.30 |

---

## Multi-moeda + i18n

Se você vende em múltiplos países/moedas, priorize:

1. **Stripe** — 135+ moedas, conversão automática, melhor i18n
2. **PayPal** — 25 moedas, mais conhecido mas taxa alta
3. **Paddle** — merchant of record (eles cuidam de VAT/tax)
4. **LemonSqueezy** — merchant of record, simples, 5% taxa
5. **Mercado Pago** — LATAM forte

---

## Links úteis (todos oficiais)

- [Cakto](https://app.cakto.com.br/) · [Kiwify](https://kiwify.com.br/) · [Hotmart](https://hotmart.com) · [Cartpanda](https://cartpanda.com) · [Braip](https://braip.com) · [Lastlink](https://lastlink.com) · [Eduzz](https://eduzz.com.br) · [PerfectPay](https://perfectpay.com.br) · [Asaas](https://asaas.com) · [Mercado Pago](https://mercadopago.com.br) · [PagBank](https://pagbank.com.br)
- [Stripe](https://stripe.com) · [PayPal](https://paypal.com) · [LemonSqueezy](https://lemonsqueezy.com) · [Gumroad](https://gumroad.com) · [Paddle](https://paddle.com) · [FastSpring](https://fastspring.com) · [SamCart](https://samcart.com) · [ThriveCart](https://thrivecart.com) · [ClickFunnels](https://clickfunnels.com) · [Square](https://squareup.com) · [Recurly](https://recurly.com) · [Chargebee](https://chargebee.com) · [Polar](https://polar.sh)
- [Mollie](https://mollie.com) · [SumUp](https://sumup.com)

---

## Resposta no idioma do usuário

O skill **detecta o idioma do input** e responde no mesmo idioma:

- Input em PT-BR → resposta em PT-BR + gateways BR priorizados
- Input em EN → resposta em EN + gateways globais priorizados
- Input em ES → resposta em ES + gateways LATAM priorizados
- Input em PT-PT → resposta em PT-PT + gateways EU priorizados

**Auto-detecção via heurística:** palavras-chave, sufixos (-ção, -ment), caracteres especiais (ç, ñ, ã).

---

## Integração com pipeline

Este skill **substitui o antigo `/cakto-setup`** no pipeline. Aparece depois do `/AGENTE-PAGINA` e antes do `/AGENTE-CRIATIVO`.

```
/AGENTE-PAGINA    ──(página OK)──>  /checkout-setup  ✨
/checkout-setup   ──(gateway OK)──> /AGENTE-CRIATIVO
```

Auto-chain: se briefing tem `variantes[aprovada].preco` < R$50 → sugere Pix direto (Asaas). Se > R$50 → sugere cartão (Cakto/Stripe).

---

## Output esperado (3 variantes)

```
CHECKOUT RECOMENDADO: [gateway]
Score: [0-100] / 100

Top 3:
1. [Gateway A] — [score] — [taxa + taxa fixa] — [aprovação%] — [idioma]
2. [Gateway B] — [score] — ...
3. [Gateway C] — [score] — ...

Por que [A]?
- [critério 1]
- [critério 2]
- [critério 3]

Alternativas:
- [B] se [condição]
- [C] se [condição]

QUAL VOCÊ QUER? (A/B/C/refinar)
```

---

## Notas de versão

- **Substitui**: `/cakto-setup` (mantido como legacy por 1 versão, depois removido)
- **NOVO**: detecção automática de idioma + moeda
- **NOVO**: 20+ gateways globais + BR pesquisados
- **NOVO**: scoring por % + aprovação + idioma + métodos
- **NOVO**: setup individual por gateway após escolha
- **NOVO**: modo recorrência + multi-moeda
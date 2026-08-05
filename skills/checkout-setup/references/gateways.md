# Gateways — Tabela Completa 20+ Gateways (Tier 1+2+3)

Mantida por `checkout-setup/SKILL.md`. Cobertura: 🇧🇷 BR + 🌍 Global + 🇪🇺 EU + 🇲🇽 LATAM.

## Como usar esta referência

Esta é a fonte de verdade dos gateways pesquisados pelo `/checkout-setup`. Cada entry tem:
- **Taxa %** — porcentagem cobrada por venda
- **Taxa fixa** — valor fixo por transação
- **Aprovação %** — taxa média de aprovação (efetividade)
- **Métodos** — Pix, Boleto, cartão, iDEAL, SEPA, OXXO, etc
- **Setup (min)** — tempo médio de configuração inicial
- **Idioma** — idiomas suportados na dashboard
- **Recorrência** — suporta subscription nativa
- **Split** — suporta split de pagamento (marketplace)

## 🇧🇷 Brasil — Tier 1 (Pix nativo)

### Cakto
- **Taxa:** 8.99% + R$1,00 (cartão) | 0% Pix até 30 dias
- **Aprovação:** ~85%
- **Métodos:** Pix, Boleto, Cartão (até 12x)
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 15 min
- **Site:** https://app.cakto.com.br
- **Idioma:** PT-BR
- **Observação:** Plano Pro+ para orderbumps. Melhor custo-benefício BR.

### Kiwify
- **Taxa:** 9.99% + R$0
- **Aprovação:** ~83%
- **Métodos:** Pix, Boleto, Cartão (até 12x)
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 20 min
- **Site:** https://kiwify.com.br
- **Idioma:** PT-BR
- **Observação:** Plano Kiwify Premium. Suporte 24/7 em PT.

### Hotmart
- **Taxa:** 9.9% + R$1,00 (cartão) | 0% Pix até 30 dias
- **Aprovação:** ~80%
- **Métodos:** Pix, Boleto, Cartão (até 12x)
- **Recorrência:** ✅ (Hotmart Club)
- **Split:** ✅ (Hotmart Fire)
- **Setup:** 30 min
- **Site:** https://hotmart.com
- **Idioma:** PT-BR / EN / ES
- **Observação:** Maior player LATAM. Clube de assinatura robusto.

### Cartpanda
- **Taxa:** 8.99% + R$0
- **Aprovação:** ~82%
- **Métodos:** Pix, Boleto, Cartão
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 15 min
- **Site:** https://cartpanda.com
- **Idioma:** PT-BR
- **Observação:** UI moderna, integração fácil.

### Asaas (Pix direto)
- **Taxa:** 1.09% + R$0.30 (Pix) | 2.99% + R$0.49 (cartão)
- **Aprovação:** ~95% (Pix)
- **Métodos:** Pix, Boleto, Cartão, Transferência
- **Recorrência:** ✅ (assinatura Pix)
- **Split:** ✅
- **Setup:** 20 min
- **Site:** https://asaas.com
- **Idioma:** PT-BR
- **Observação:** **MENOR TAXA do Brasil para Pix**. Ideal se foco é Pix.

### Mercado Pago
- **Taxa:** 4.99% + R$0.40 (cartão) | 1.99% (Pix)
- **Aprovação:** ~90%
- **Métodos:** Pix, Boleto, Cartão
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 30 min
- **Site:** https://mercadopago.com.br
- **Idioma:** PT-BR / ES
- **Observação:** Marca forte, aprovação alta, UI simples.

### PagBank / PagSeguro
- **Taxa:** 4.99% + R$0.40 (cartão)
- **Aprovação:** ~88%
- **Métodos:** Pix, Boleto, Cartão
- **Recorrência:** ✅
- **Split:** ❌
- **Setup:** 30 min
- **Site:** https://pagbank.com.br
- **Idioma:** PT-BR
- **Observação:** Antigo mas estável. Boa aprovação.

### Eduzz
- **Taxa:** 9.9% + R$0
- **Aprovação:** ~75%
- **Métodos:** Pix, Boleto, Cartão
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 20 min
- **Site:** https://eduzz.com.br
- **Idioma:** PT-BR
- **Observação:** Pertence ao grupo Digibe. Plano de assinatura robusto.

### Braip
- **Taxa:** 9.9% + R$0
- **Aprovação:** ~78%
- **Métodos:** Pix, Boleto, Cartão
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 20 min
- **Site:** https://braip.com
- **Idioma:** PT-BR
- **Observação:** Coprodução (split) é destaque.

### Lastlink
- **Taxa:** 9.9% + R$0
- **Aprovação:** ~80%
- **Métodos:** Pix, Boleto, Cartão
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 15 min
- **Site:** https://lastlink.com
- **Idioma:** PT-BR
- **Observação:** Mais simples pra começar. Suporte bom.

### PerfectPay
- **Taxa:** 9.9% + R$0
- **Aprovação:** ~80%
- **Métodos:** Pix, Boleto, Cartão
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 20 min
- **Site:** https://perfectpay.com.br
- **Idioma:** PT-BR
- **Observação:** Foco em orderbumps + upsells.

## 🌍 Internacional — Tier 1+2

### Stripe
- **Taxa:** 2.9% + $0.30 (cartão US)
- **Aprovação:** ~95%
- **Métodos:** Cartão, ACH, SEPA, iDEAL, Pix (BR), Alipay, WeChat Pay
- **Moedas:** 135+
- **Recorrência:** ✅ (Stripe Billing)
- **Split:** ✅ (Stripe Connect)
- **Setup:** 30 min
- **Site:** https://stripe.com
- **Idioma:** EN (todos via dashboard traduzido)
- **Observação:** **MELHOR gateway global**. Stripe Checkout, Stripe Links, Apple Pay, Google Pay.

### PayPal
- **Taxa:** 3.49% + $0.49 (cartão US)
- **Aprovação:** ~88%
- **Métodos:** PayPal, Cartão, Pay in 4 (BNPL), Venmo
- **Moedas:** 25
- **Recorrência:** ✅
- **Split:** ✅ (Marketplace)
- **Setup:** 20 min
- **Site:** https://paypal.com
- **Idioma:** EN / ES / PT
- **Observação:** Marca mais reconhecida. Pay in 4 aumenta conversão ~20%.

### LemonSqueezy
- **Taxa:** 5% + $0.50
- **Aprovação:** ~94%
- **Métodos:** Cartão, PayPal
- **Moedas:** Multi (USD, EUR, GBP, etc)
- **Recorrência:** ✅
- **Split:** ✅ (Merchant of Record)
- **Setup:** 15 min
- **Site:** https://lemonsqueezy.com
- **Idioma:** EN
- **Observação:** **Merchant of Record** (eles cuidam de VAT/tax global). Melhor para vender sem CNPJ.

### Gumroad
- **Taxa:** 10% + $0
- **Aprovação:** ~92%
- **Métodos:** Cartão, PayPal, Apple Pay
- **Moedas:** Multi
- **Recorrência:** ❌ (só one-time)
- **Split:** ❌
- **Setup:** 10 min
- **Site:** https://gumroad.com
- **Idioma:** EN
- **Observação:** Mais simples do mundo. Sem recorrência.

### Paddle
- **Taxa:** 5% + $0.50
- **Aprovação:** ~93%
- **Métodos:** Cartão, PayPal, Apple Pay
- **Moedas:** Multi (20+)
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 30 min
- **Site:** https://paddle.com
- **Idioma:** EN
- **Observação:** **Merchant of Record** + billing completo. Bom para SaaS B2B global.

### FastSpring
- **Taxa:** 5.9% + $0.95
- **Aprovação:** ~91%
- **Métodos:** Cartão, PayPal, Apple Pay
- **Moedas:** Multi
- **Recorrência:** ✅
- **Split:** ❌
- **Setup:** 45 min
- **Site:** https://fastspring.com
- **Idioma:** EN
- **Observação:** Merchant of Record para software. Complexo mas completo.

### 2Checkout
- **Taxa:** 3.5% + $0.35
- **Aprovação:** ~89%
- **Métodos:** Cartão, PayPal
- **Moedas:** Multi (30+)
- **Recorrência:** ✅
- **Split:** ✅
- **Setup:** 45 min
- **Site:** https://2checkout.com
- **Idioma:** EN
- **Observação:** Alternativa PayPal/STripe para mercados emergentes.

### SamCart
- **Taxa:** 2% (Basic) | 1% (Pro)
- **Aprovação:** ~87%
- **Métodos:** Cartão, Stripe/PayPal integration
- **Moedas:** USD / EUR
- **Recorrência:** ✅
- **Split:** ❌
- **Setup:** 60 min (com templates)
- **Site:** https://samcart.com
- **Idioma:** EN
- **Observação:** Checkout pages otimizadas + A/B testing.

### ThriveCart
- **Taxa:** 0% (one-time payment $495 lifetime)
- **Aprovação:** —
- **Métodos:** Stripe/PayPal integration
- **Moedas:** Multi via Stripe/PayPal
- **Recorrência:** ✅
- **Split:** ❌
- **Setup:** 90 min (complexo)
- **Site:** https://thrivecart.com
- **Idioma:** EN
- **Observação:** Sem taxa por venda! Compra única. Melhor ROI longo prazo.

### ClickFunnels
- **Taxa:** 3.9% (Etison) | 0% (Platinum)
- **Aprovação:** —
- **Métodos:** Stripe/PayPal integration
- **Moedas:** USD
- **Recorrência:** ✅
- **Split:** ❌
- **Setup:** 120 min
- **Site:** https://clickfunnels.com
- **Idioma:** EN
- **Observação:** Funis prontos + templates. Caro.

### Square
- **Taxa:** 2.9% + $0.30
- **Aprovação:** ~94%
- **Métodos:** Cartão, Apple Pay, Google Pay, Cash App
- **Moedas:** USD, UK, AU, CA
- **Recorrência:** ✅
- **Split:** ❌
- **Setup:** 30 min
- **Site:** https://squareup.com
- **Idioma:** EN
- **Observação:** Bom para EUA/UK/AU. UI simples.

### Recurly
- **Taxa:** 2.5%-10% (depende do plano)
- **Aprovação:** ~96% (especializado)
- **Métodos:** Cartão, ACH, PayPal
- **Moedas:** Multi
- **Recorrência:** ✅ (especializado)
- **Split:** ❌
- **Setup:** 60 min
- **Site:** https://recurly.com
- **Idioma:** EN
- **Observação:** **Melhor para subscription Enterprise**. Churn recovery, dunning.

### Chargebee
- **Taxa:** 0.75% (sobre receita)
- **Aprovação:** —
- **Métodos:** Stripe/PayPal integration
- **Moedas:** Multi
- **Recorrência:** ✅ (especializado)
- **Split:** ❌
- **Setup:** 60 min
- **Site:** https://chargebee.com
- **Idioma:** EN
- **Observação:** Camada sobre Stripe/PayPal. Billing logic avançada.

### Polar
- **Taxa:** 4% + $0.40
- **Aprovação:** ~93%
- **Métodos:** Cartão
- **Moedas:** Multi
- **Recorrência:** ✅ (especializado)
- **Split:** ❌
- **Setup:** 30 min
- **Site:** https://polar.sh
- **Idioma:** EN
- **Observação:** Open source, foco em developers/AI.

## 🇪🇺 Europa

### Stripe EU (SEPA)
- **Taxa:** 1.4% + €0.25 (SEPA Direct Debit)
- **Aprovação:** ~96% (SEPA)
- **Métodos:** SEPA, iDEAL, Bancontact, EPS, Sofort
- **Moedas:** EUR, GBP
- **Recorrência:** ✅
- **Split:** ✅
- **Site:** https://stripe.com

### Mollie
- **Taxa:** 1.8% + €0.25 (cartão)
- **Aprovação:** ~94%
- **Métodos:** iDEAL, Bancontact, SEPA, cartão
- **Moedas:** EUR
- **Recorrência:** ✅
- **Site:** https://mollie.com

### SumUp
- **Taxa:** 1.69% + €0
- **Aprovação:** ~93%
- **Métodos:** cartão, Google Pay
- **Moedas:** EUR, GBP
- **Recorrência:** ✅
- **Site:** https://sumup.com

## 🇲🇽 LATAM

### Mercado Pago LATAM
- **Taxa:** 4.99% + moeda local
- **Aprovação:** ~90% LATAM
- **Métodos:** Pix, OXXO, Boleto, cartão, Mercado Pago Credit
- **Moedas:** BRL, MXN, ARS, COP, CLP, PEN, UYU
- **Recorrência:** ✅
- **Site:** https://mercadopago.com.br

### Clip (MX)
- **Taxa:** 3.6% + MX$0
- **Aprovação:** ~85%
- **Métodos:** cartão, OXXO, SPEI
- **Moedas:** MXN
- **Site:** https://clip.mx

## Critérios de scoring (cálculo)

```
score = (
  custo_normalized  * 0.30 +
  aprovacao         * 0.30 +
  idioma_match      * 0.20 +
  metodos_locais    * 0.10 +
  facilidade_setup  * 0.10
)

Onde:
- custo_normalized = 100 - min((taxa_pct * 10) + (taxa_fixa * 5), 100)
- aprovacao = aprovação % reportada
- idioma_match = 100 (principal) | 50 (secundário) | 0 (não suporta)
- metodos_locais = % dos métodos locais do input que o gateway aceita
- facilidade_setup = baseado em docs + UI
```

## Tier classification

- **Tier 1:** Stripe, PayPal, Cakto, Asaas, Mercado Pago (essenciais)
- **Tier 2:** LemonSqueezy, Paddle, Hotmart, Kiwify, PagBank, Gumroad
- **Tier 3:** FastSpring, 2Checkout, Mollie, SamCart, ThriveCart, ClickFunnels, Square, Recurly, Chargebee, Polar, Clip, SumUp, Eduzz, Braip, Lastlink, PerfectPay, Cartpanda
# AUTOLOOP — Orquestrador de Skills com Iteração

Lido automaticamente por todas as skills do bundle. Controla:
- **Iteração**: cada skill gera 3 variantes → você escolhe 1 → 3 rounds de refinamento
- **Auto-chain**: depois de aprovar, próxima skill do pipeline dispara sozinha
- **State**: persistido em `.claude/state/loop-state.json`

---

## Como funciona

### Fluxo de iteração (por skill)

```
1. Skill roda com briefing/contexto
2. Gera 3 variantes: A (conservador) | B (strong-fit) | C (divergente)
3. Para: "qual você quer? (A/B/C/refinar)"
4. Você responde: "B" ou "B mas com headline mais agressiva"
5. Skill refina SÓ a escolhida (v2)
6. Mostra v2 → "pronto ou mais um round? (sim/não)"
7. Se sim: refina v3 (mais um round)
8. Se sim: refina v4 (último round, máx 3 refinamentos)
9. Se sim de novo: "atingimos limite. Começar nova sessão?"
10. Depois de aprovado: auto-chain para próxima skill (se aplicável)
```

### Sub-comandos por skill

Toda skill do bundle aceita sub-comandos para controle fino:

| Skill | Sub-comandos |
|---|---|
| `/pesquisar-nicho` | `:validar` `:expandir` `:comparar` `:raw` |
| `/criar-lowticket` | `:briefing` `:copy` `:pagina` `:full` `:reset` |
| `/AGENTE-COPY` | `:headlines` `:vsl` `:emails` `:full` |
| `/AGENTE-CRIATIVO` | `:vsl` `:ugc` `:carrossel` `:estatico` `:full` |
| `/AGENTE-PAGINA` | `:hero` `:full` `:variants` `:tweaks` |
| `/cakto-setup` | `:front` `:upsell` `:downsell` `:full` |
| `/fop-install` | `:install` `:verify` `:repair` |

### Auto-chain (pipeline)

```
/pesquisar-nicho  ──(🔥🔥🔥 aprovado)──>  /criar-lowticket
/criar-lowticket  ──(briefing OK)─────>  /AGENTE-COPY
/AGENTE-COPY      ──(copy-black OK)───>  /AGENTE-PAGINA
/AGENTE-PAGINA    ──(página OK)───────>  /AGENTE-CRIATIVO
/AGENTE-CRIATIVO  ──(kit OK)──────────>  /cakto-setup
/cakto-setup      ──(funil OK)────────>  /fop-install
/fop-install      ──(pixel + CAPI OK)─>  ✅ pronto pra ads
```

**Trigger da auto-chain:** apenas quando o veredicto da skill anterior for "OK" + score de aprovação ≥ 80%.

### Controle global

| Comando | Efeito |
|---|---|
| `autoloop:stop` | Cancela iteração + auto-chain na hora |
| `autoloop:skip` | Pula próxima skill da chain (vai pra próxima depois) |
| `autoloop:reset` | Limpa state, começa nova sessão do zero |
| `autoloop:status` | Mostra skill atual, iteração, próximo passo |
| `autoloop:variant [A/B/C]` | Pré-seleciona variante sem perguntar |
| `autoloop:auto` | Liga auto-chain (default ON) |
| `autoloop:manual` | Desliga auto-chain (você dispara cada skill) |

---

## State (loop-state.json)

```json
{
  "$schema": "skill-produtor2.0/loop-state/v1",
  "session_id": "uuid-v4",
  "started_at": "ISO 8601",
  "current_skill": "/AGENTE-COPY",
  "current_iteration": "v2",
  "max_iterations": 3,
  "variant_selected": "B",
  "feedback_history": [
    "headline mais agressiva",
    "remover prova social #2"
  ],
  "auto_chain": true,
  "approved_skills": ["/pesquisar-nicho", "/criar-lowticket"],
  "next_skill": "/AGENTE-PAGINA",
  "briefing_path": "operacoes/lowticket/briefing/renda-extra-celular-2026-08-05.json"
}
```

**Localização:** `~/.claude/state/loop-state.json` (ou `%USERPROFILE%\.claude\state\` no Windows)

---

## Quando USAR autoloop vs NÃO USAR

✅ **Use autoloop quando:**
- Você tá criando produto novo do zero (precisa de iteração)
- Quer garantir coerência entre copy/página/criativo
- Quer velocidade (auto-chain elimina você digitando `/` toda hora)

❌ **NÃO use autoloop quando:**
- Você tá só ajustando 1 coisa específica (ex: trocar headline)
- Você quer testar ângulos muito diferentes em paralelo
- O briefing-ativo.md já tá pronto e você quer só executar

---

## Implementação técnica

O autoloop é puramente **prompt engineering** + convenções de nomenclatura de arquivos. Não há código Python/JS pra rodar. Cada skill, ao ser invocada:

1. Lê `loop-state.json` pra saber iteração/variante atual
2. Gera as 3 variantes + apresenta com `QUAL VOCÊ QUER? (A/B/C/refinar)`
3. Atualiza `loop-state.json` com a escolha
4. Itera até `max_iterations` ou aprovação
5. Auto-dispara próxima skill se auto_chain=true e score ≥ 80%

**Arquivos de iteração salvos:**
```
operacoes/lowticket/swipe/[skill]/[produto]-v1.md
operacoes/lowticket/swipe/[skill]/[produto]-v2.md
operacoes/lowticket/swipe/[skill]/[produto]-v3.md
operacoes/lowticket/swipe/[skill]/[produto]-v4-aprovado.md
```

**Versionamento:** cada round vira arquivo separado pra você poder comparar e rollback.

---

## Configuração

Edite `~/.claude/state/loop-state.json` ou passe flags:

```bash
# Limite de iterações (default 3)
autoloop:max-iterations 5

# Auto-chain default
autoloop:auto on

# Variante padrão (pula pergunta)
autoloop:variant B
```
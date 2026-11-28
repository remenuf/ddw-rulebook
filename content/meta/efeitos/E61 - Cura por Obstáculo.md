---
title: E61 - Cura por Obstáculo
aliases:
  - E61
type: efeito
status: ativo
tags:
  - ddw
  - efeito
---

# E61 — Cura por Obstáculo

| Campo | Valor |
| --- | --- |
| Família | Buffs, Cura e Suporte |
| Tipo | Cura |
| Gatilho | Seu turno |
| Alvo / Escala | 1 alvo |
| Custo base | PA normal da ação — mínimo **1 PA** |
| Duração | Instantâneo |
| Categorias | Milagroso |

> [!note] Revisão
> **Placar:** Balanceamento 1 · Diversão 1 · Otimização 1 · Consolidado 1 · Você 2.
> **Decisão:** o módulo é a **regra canônica de Cura** e está **sem escalonamento por nível** — o tamanho da cura é escolha do jogador, paga em Obstáculo, não em nível de Talento. O texto foi reescrito para dizer só o que a regra diz, sem "patamares" nem níveis vazios.

## Mecânica

Cura é uma **ação**, paga em PA, com **Obstáculo igual ao dano que você quer devolver**.

1. **Escolha quanto curar.** Curar uma caixa `[3]` é Obstáculo **−3**; uma `[1]`, Obstáculo **−1**.
2. **Faça a ação** com `PA + Habilidade` contra esse Obstáculo. É obrigatório investir **no mínimo 1 PA** — não existe cura com ação de 0 PA.
3. **Leia o resultado:**
   - **2 ou mais** — cura o que você pediu.
   - **1 (Complicação)** — cura **uma caixa abaixo**: pedir `[3]` devolve `[2]`.
   - **0 ou menos** — nada.

Curar `[3]` exige resultado 2, portanto `PA + Habilidade ≥ 5`.

## O que dá para curar

| Alvo | Obstáculo | Observação |
| --- | --- | --- |
| Caixa de Estresse `[1]` | **−1** | — |
| Caixa de Estresse `[2]` | **−2** | — |
| Caixa de Estresse `[3]` | **−3** | — |
| Consequência **Leve** | **−4** | em combate |
| Consequência **Média** | **−6** | só fora de combate |
| Consequência **Grave** | **−8** | só fora de combate |

## Sem escalonamento

**Não há variáveis de nível.** O Nível do Talento não muda o tamanho, o alcance nem o custo da cura: quem decide é o Obstáculo que você aceita encarar.

> O limite de um curandeiro é `PA + Habilidade`, não o nível do Talento. Um Nv 1 que investe 5 PA cura tanto quanto um Nv 5.

## Limites da Cura

- **Nunca com 0 PA.** A cura é a exceção explícita às ações de 0 PA.
- **Médias e Graves não fecham em combate** — só entre cenas.
- **A caixa continua ocupada.** Consequência curada perde a penalidade, mas o slot só é limpo ao fim da **Aventura**.
- **Não traz ninguém de volta.** Nocaute desperta com descanso; morte não tem cura.
- **Cura não é purificação.** Cura devolve dano; **purificação** remove condições e Maldições ([[E22 - Dano Recorrente|E22]], [[E23 - Ferida que Impede Descanso|E23]]).

## Sinergias e conflitos

- **A Cura atravessa o gate de descanso.** Pode devolver Estresse a qualquer momento, inclusive numa troca de cena **sem** Descanso — e é só isso que a torna diferente de recuperação automática.
- **Feridas cobram mais caro.** Contra uma ferida de [[E23 - Ferida que Impede Descanso|E23]], a mesma cura custa **+2 de Obstáculo**: `[3]` deixa de ser −3 e vira −5.
- **Maldição não sai com Cura.** Slot ocupado por Maldição só é liberado quando o autor cai, solta a ação, ou o alvo é purificado.
- **Consumíveis têm a própria via:** um preparado de nível 1 recupera uma caixa `[1]` sem ação de cura e sem teste.
- **Curar é escolha de risco:** cada cura é uma ação que não ataca, e uma Complicação devolve menos do que você pagou.
- Combina com [[E14 - Espaço Extra de Consequência|E14]]: uma caixa extra de Leve é mais uma coisa que a cura pode salvar antes do Nocaute.

## Exemplo de talento

Cura sagrada, seiva curativa, milagre de restauração. O Talento não apaga o dano — cobra fôlego por cada caixa que devolve.

## Notas relacionadas

- [[Índice de Efeitos]]
- [[Aprofundando Talentos]]
- [[Combate]]
- [[E23 - Ferida que Impede Descanso|E23]]

---
title: E02 - Banco de PA
aliases:
  - E02
type: efeito
status: ativo
tags:
  - ddw
  - efeito
---

# E02 — Banco de PA

| Campo | Valor |
| --- | --- |
| Família | Economia de Ação |
| Tipo | Meta-regra / Passivo |
| Gatilho | Início do turno (regeneração) |
| Alvo / Escala | Self |
| Custo base | — |
| Duração | Permanente (reserva) |
| Categorias | Inato/Racial; Contratual |

> [!note] Revisão
> **Placar:** Balanceamento 2 · Diversão 2 · Otimização 2 · Consolidado 2 · Você 2.
> **Decisão:** "sobra" = excedente da regeneração; reserva com teto Nível; conversão só no início do turno, respeitando máximo − comprometidos; carry entre cenas mantido; sem o câmbio 2-por-1 do Nv 5. O gatilho passou de "fim do turno" para "início do turno", porque é quando a regeneração acontece.

## Mecânica

No início do turno, ao regenerar, o PA que passaria do teto (`máximo − PA comprometidos`) vai para uma **reserva separada**, até o teto de **Nível**. A reserva não regenera sozinha e não é gasta diretamente.

Ainda no início do turno, antes de agir, converta PA da reserva em PA normal, respeitando o mesmo teto. Se você já está no máximo, não há espaço: a reserva fica parada naquele turno.

A reserva **atravessa cenas** e só esvazia se você for **nocauteado**. Ela não conta como PA comprometido.

## Variáveis de nível

| Nível | Teto da reserva |
| --- | --- |
| 1 | 1 PA |
| 3 | 3 PA |
| 5 | 5 PA |

O teto é igual ao Nível do Talento; 1, 3 e 5 são os marcos usuais.

## Variantes

**Fôlego de Continente (Umamimi).** A reserva não vem do excedente de regeneração: é **comida**. O talento tem uma reserva de **Nível PA** que só paga **correr, perseguir, fugir e resistir a cansaço, fome ou sono**; ela enche com uma refeição (1 ação), atravessa cenas e esvazia no nocaute. O **Nv 0** não tem reserva, mas a personagem aguenta um dia de viagem sem comer. A reserva não cria ações e não paga ataque, cura nem talentos fora de movimento e resistência.

## Sinergias e conflitos

- [[E01 - Conversão de Estresse em PA|E01]] não alimenta o banco: o PA convertido respeita o teto, então não gera excedente.
- Fora de cenas com ordem de turnos não há regeneração; o banco é o que carrega PA entre cenas.
- Não conta como PA comprometido: não reduz o teto de regeneração nem o máximo disponível.
- Nocaute esvazia a reserva.

## Exemplo de talento

Fôlego armazenado, pulmão mágico, bateria arcana. O Talento transforma o excesso de fôlego de uma cena de combate em recursos para a próxima.

## Notas relacionadas

- [[Índice de Efeitos]]
- [[Iniciando Ações]]
- [[E01 - Conversão de Estresse em PA|E01]]

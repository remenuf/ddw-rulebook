---
title: TODO
aliases:
  - Tarefas
type: meta
status: ativo
tags:
  - ddw
  - meta
---

# TODO — DDW 2ª Edição

Task list for the DDW review/rewrite. Keep in sync with the session todo list.

## Completed

- [x] Unify difficulty notation across the rulebook and fix the teleport scale (reconcile negative obstacles, positive crafting values, and halved teleport labels)
- [x] Tune the PA economy: per-turn regen (+2, combat only), 8-PA scene pool, remove half-recovery, committed PA for holds, keep nova tactical
- [x] Define Causalidade's starting value and progression, and clarify whether Level 4/8 attribute points include it
- [x] Define the Nocaute end-state plus death, rest, and downtime/recovery rules
- [x] Resolve the combat action-economy ambiguity (2 actions/turn, Guarda stance, planned ally defense, initiative)
- [x] Fix mechanical edge cases: Conceder o Golpe incentive, consequence severity mapping from overflow, and area-attack stress cost
- [x] Clarify healing math and make cooldown duration interact correctly with the scene-reset rule
- [x] Design a lightweight NPC/antagonist resource model (new `sistema/Inimigos e NPCs.md`: fixed statblocks, EC, tiers, bosses)
- [x] Terminology and typo pass (sessão→seção, stress/stresse→Estresse, médium/médio, accented typos, 'Habillidade Base')
- [x] Fix lore contradiction: replace removed deity Rihla in the combat example with a canon deity (Maisha)
- [x] Restructure the vault: hub/MOC (`DDW.md`), YAML frontmatter on all notes, wikilinks between notes, and `Índice de Raças.md`
- [x] Design the questing system: `sistema/Aventuras.md` (Grau/Barra de progresso/Relógio, crafting rewards, and the Saga's 7 Atos); removed the min-post requirement from progression
- [x] Consolidate the twin effect modules from the vampire round: E102 → variant inside E80 and E107 → variant inside E51, with the IDs back to **Fundido**; E106 kept as its own meta-rule (different family).
- [x] Write `racas/Slime.md`: 8 racial talents, three base abilities, climate drawback, and the effect variants.
- [x] Write `racas/Lycan.md`: 8 racial talents, three base abilities, silver drawback, and the effect variants.
- [x] Turn `meta/Criando Raças.md` into a skill: `.opencode/skills/criando-racas/` with workflow, examples, review protocol, the race template as an asset, and `scripts/validar_nota.py`.
- [x] Write `racas/Autômato.md`: 8 racial talents, three base abilities (Núcleo Preso, Troca-Peles, Corpo de Guerra), the **Corpo de Empréstimo** drawback (no healing, repair only), and the soul/core lore.
- [x] Write `racas/Merfolk.md`: 15 racial talents across four castes (Cardume, Manto, Predadores, Leviatãs), the **Pele de Sal** drawback (dry scenes lock a stress box), and the Redemoinho sea-kingdom lore.
- [x] Write `racas/Kitsune.md`: 8 racial talents, three base abilities (Ligação Espiritual, Metamorfose, Fogo Fátuo), the **Hoshi no Tama** drawback (the soul-pearl can be stolen; separation forces the fox form and locks Metamorfose and every racial talent), natural shapeshifting among the three forms via **Metamorfose** (no talent needed), **Forma Ilusória** for any creature/object appearance with no extra status, tails tied to age and history rather than level, and the Mu/Yokai lore.
- [x] Write `racas/Oni.md`: 8 racial talents, three base abilities (Força Desmedida, Corpo Inabalável, Carne que Volta), the **Chifres Preciosos** drawback (grabbing a horn imposes −2; breaking it locks every racial talent until it regrows), and the Mu/Yokai lore.
- [x] Write `racas/Umamimi.md`: 8 racial talents, three base abilities (Passo de Corrida, Casco de Guerra, Ouvido de Palco), the **Comer por Impulso** drawback (food costs an action or Stress), and the Mu/Yokai idol-racer lore.
- [x] Write the BBCode character sheet template and creation walkthrough (`sistema/Modelo de Ficha.md`), covering attributes, skills, talents, race, combat, equipment, titles and Saga.

## Pending

- [ ] Draft missing content: optional dice rule, worked play example, and remaining races
- [ ] Give every remaining race a **racial talent pool** like the vampire's and the slime's (single-effect talents, mechanics written in the note). `racas/Vampiro.md`, `racas/Slime.md`, `racas/Lycan.md`, `racas/Autômato.md`, `racas/Merfolk.md`, `racas/Kitsune.md`, `racas/Oni.md` and `racas/Umamimi.md` are done; the remaining races need the same treatment.
- [ ] Keep racial **attribute modifiers** retired: races grant abilities and talents at +0, never attribute points at creation.
- [ ] Especificar melhor como obter materiais de crafting através do sistema de aventuras.
- [ ] Checar no sistema se tem alguma regra especificando não poder compor tipos de ações diferentes da mesma ação, por exemplo juntar um talento de ataque com um talento de debuff nos mesmos PA's pra gerar um ataque que dá dano e debuff. Ou talvez analizar uma forma de regularizar esse tipo de ação composta, talvez pagando estresse ou algo do tipo.
- [ ] Definir a política de **defeitos de raça**: se ativar um defeito dá algum benefício ou só atrapalha, e se o vampiro ganha um defeito de **fome/sangue** (hoje é só ficção, sem mecânica).
- [ ] Especificar melhor que é possível utilizar o fator narrativo de talentos sem suas partes mecânicas, por exemplo utilizar a telecinese do vampiro para atacar com um equipamento sem ser feito pelo talento.

# Protocolo de revisão de uma nota de raça

Rode os passes na ordem. Cada item pede **evidência** (linha, card ou seção), não impressão. O validador cobre o Passo 1; os outros são leitura.

## Passo 0 — a raça existe em duas frases?

- [ ] Consigo dizer o que ela é na cena em **uma frase**, sem listar talentos.
- [ ] Consigo dizer a **única** fraqueza que a mesa vai cobrar em **uma frase**.
- [ ] A fraqueza não é "todo mundo odeia" nem "sofre preconceito": isso é lore. A mecânica precisa cobrar algo.
- [ ] A raça tem lugar em Erwood e relação com pelo menos duas raças ou facções já escritas.

Se o Passo 0 falhar, não adianta polir card.

## Passo 1 — estrutura

```bash
python3 scripts/validar_nota.py racas/<Nome>.md
```

- [ ] Zero erros.
- [ ] Cada aviso foi lido e aceito com motivo (ex.: passivo sem tabela de Nível).
- [ ] Seções na ordem: abertura, Linhagens (se houver), Habilidades, Dificuldade, Talentos, Notas relacionadas.
- [ ] Um card `> [!note]-` por talento, e um talento na tabela por card.
- [ ] Frontmatter: `type: raça`, `status: rascunho` (nota nova), `tags` com `ddw`, `raça` e o slug.

## Passo 2 — talento por talento

Para cada card, responda sim/não. Um "não" é uma correção, não um gosto.

**Identidade e base**

- [ ] O nome carrega significado sozinho? ("Pele de Cordeiro", não "Disfarce +2".)
- [ ] A **Habilidade Base** existe em toda linhagem que pode escolher o talento?
- [ ] Se a habilidade é exclusiva de casta, o talento também está filtrado?
- [ ] O talento é uma peça de quebra-cabeça, não o ofício inteiro? Ele não substitui a Habilidade.
- [ ] O talento muda a cena com uma mecânica, não é só um adjetivo ("não sente dor" sem escopo, origem e contra é lore).

**Efeito**

- [ ] O Efeito tem **uma frase**.
- [ ] Ele descreve a fantasia, não a consequência mecânica. ("Você veste a noite", não "você ganha voo e imunidade a corpo a corpo".)
- [ ] Ele não repete o que a Mecânica ou a tabela já dizem.
- [ ] Se o talento tem uso narrativo óbvio (parar uma flecha, segurar uma porta), isso está dito como composição de ação normal **sem bônus** — ou não precisa ser dito.

**Mecânica**

- [ ] Responde: custo (ação, PA, Estresse), jogada, defesa, alvo, duração, o que encerra.
- [ ] A ação segurada é **uma**: "segure 1 ação e comprometa N PA", e a jogada é dessa ação.
- [ ] Manter não cobra PA por turno nem tem teto de turnos por Nível.
- [ ] O contra está no mesmo parágrafo e é previsível antes de pagar.
- [ ] O texto não explica a não-interação óbvia (não precisa dizer que a Causalidade continua inteira).
- [ ] A Mecânica é prosa. Bullet só para opções reais. Custo com três faixas virou tabela.

**Escada**

- [ ] Leia o Nv 1 e o Nv 5. O Nv 5 só aumenta potência (alcance, quantidade, bônus, duração)? Se exige uma regra nova, separe em outro talento.
- [ ] O Nv 0 tem piso narrativo ou versão mínima. Não é "você sente o poder".
- [ ] Nenhum nível ganha **área** de graça.
- [ ] Nenhum nível ganha imunidade onde antes era resistência, nem ignora um custo estabelecido.

**Tipos específicos**

- [ ] **Debuff:** penalidade fixa (ex.: −2); o nível escala alcance/afetados.
- [ ] **Controle:** ocupa caixa de Consequência; saída custa **Estresse** ou purificação; cessa se o autor sofrer dano, soltar ou cair.
- [ ] **Imunidade:** escrita pela origem (mundana → mágica → divina), delimita o que continua valendo e não contradiz o corpo da raça.
- [ ] **Clone/servo:** sem turno próprio, durabilidade 1 ou Nível, limite global, área atinge todos.
- [ ] **Cura/lifesteal:** teto por Nível, só Estresse, e o custo (regeneração reduzida, caixa travada) está escrito.
- [ ] **Sentido passivo:** alcance canônico, sem custo, com o que bloqueia.
- [ ] **Disfarce/forma:** duração é a ação segurada; o que a forma **não** empresta está dito.

## Passo 3 — linguagem

Procure e resolva (use a busca do ambiente, `rg` ou `grep`):

```bash
rg -n 'kg\b|metros?\b|\+1 PA por turno|turnos? máximos?|Teto|E[0-9]{2,3}\b|meta/|pontos de progressão|Carisma|stun' racas/<Nome>.md
```

- [ ] Nenhum link para `meta/`, nenhum ID de módulo, nenhuma justificativa de design.
- [ ] Um termo por forma. Se escolheu "forma bestial", não alterne com "híbrida" e "meio-lobo".
- [ ] Vocabulário da ficha: "ações sociais" (não Carisma), "Slots de Talento" (não pontos de progressão), "caixa de Estresse" (não stress).
- [ ] Sem quilos, sem metros, sem "até 500 kg". Metas narrativas.
- [ ] Sem travessão de enfeite: no máximo um aparte por parágrafo.
- [ ] Nenhuma frase diz a mesma coisa duas vezes.
- [ ] Nomes de coluna dizem o que medem: "Total de caixas", "Por turno", "Alcance".

## Passo 4 — mesa

- [ ] Um jogador consegue escolher os três talentos sem perguntar ao Narrador.
- [ ] O Narrador consegue adjudicar cada contra sem criar regra na hora.
- [ ] Nenhum talento trivializa o nicho de outra raça pronta (Vampiro, Slime, Lycan).
- [ ] A fraqueza aparece em pelo menos uma cena de combate e uma social, ou o escopo diz por que não.
- [ ] A raça não depende de equipamento que a mesa não tem.

## Passo 5 — publicação

- [ ] `racas/Índice de Raças.md` tem a linha da raça com status e link.
- [ ] `index.md` lista a raça em **Raças**.
- [ ] **Notas relacionadas** aponta para `Índice de Raças`, `Deuses e Cosmologia` e o hub.
- [ ] O H1 bate com o `title` do frontmatter.
- [ ] Aliases incluem `Raça <Nome>` e `<Nome>`.
- [ ] Se foi portada ou rebalanceada, `meta/decisions.md` registra o **porquê** (sem duplicar o statblock).
- [ ] Se fechou um item do `meta/TODO.md`, marque.
- [ ] `status` continua `rascunho` até a revisão humana.

## Assinatura

| Passo | Evidência | OK |
| --- | --- | --- |
| 0 — duas frases | | |
| 1 — validador | | |
| 2 — talentos | | |
| 3 — linguagem | | |
| 4 — mesa | | |
| 5 — publicação | | |

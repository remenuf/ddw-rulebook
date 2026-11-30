# Exemplos e padrões das raças prontas

As três raças publicadas são a régua viva da skill. Copie a **forma**, não o conteúdo: cada raça nova precisa do próprio corpo, da própria fraqueza e do próprio pool.

| Raça | Forma | O que ela ensina |
| --- | --- | --- |
| `racas/Vampiro.md` | 5 linhagens (castas), pool filtrado, 17 talentos | Como filtrar talentos por casta e variar a Habilidade Base por linhagem |
| `racas/Slime.md` | Sem linhagens, 3 habilidades, 8 talentos | Como escrever uma raça sem castas e uma fraqueza com dois eixos |
| `racas/Lycan.md` | Sem castas, 3 habilidades, 8 talentos | Como a forma é a identidade e como portar sem traduzir literalmente |

## Anatomia na prática

**Abertura.** Imagem (se houver), citação ou provérbio, um ou dois parágrafos de lore. Lycan usa dois parágrafos e dois callouts `[!info]` ("A forma bestial", "Jogando um ômega") para resolver dúvidas de mesa sem poluir o texto. Slime usa uma citação e um parágrafo.

**Linhagens.** Lista de bullets, uma frase por linhagem, sem mecânica. Só existem se mudarem habilidade, pool ou lugar social. Se a diferença for só cor de cabelo, é lore, não linhagem.

**Habilidades.** Com linhagens, uma coluna por linhagem (Vampiro). Sem linhagens, uma linha com três nomes em negrito (Slime, Lycan). Sempre precedida do callout de que são gratuitas e começam em +0.

**Dificuldade.** Um único `[!warning]`, com nome curto. Precisa dizer quando vale, o que cobra e o que suspende. Exemplos:

- **Fora d'Água:** seca reduz a regeneração de PA em 1; frio extremo dá −2 em ações físicas; água suspende a seca por uma cena.
- **Prata:** caixas de Estresse marcadas por prata não desmarcam na cena, não importa a fonte.
- **Sol:** 1 de Estresse por turno no Sol, sem recuperar enquanto não sair.

**Talentos.** Parágrafo de abertura com "Escolha **três**…", tabela-resumo (Talento · Efeito · Habilidade Base/Castas) e um card `> [!note]-` por talento. O card é a unidade: Habilidades Base, Efeito, Mecânica, tabela de Nível.

## O card, anotado

> [!note]- Telecinese Restritiva
> **Habilidades Base:** *Em minha presença tudo controlo*.
>
> **Efeito:** você prende o corpo do alvo com a mente.
>
> **Mecânica:** gaste **1 ação de debuff**: escolha quanto **PA** investir e **comprometa** esse PA. Faça a jogada, **PA + Habilidade** contra a **Defesa** do alvo. Vencer prende o alvo, que sofre **−2 em ações físicas** e ocupa **uma caixa de Consequência** dele. Para sair, marca **1 caixa de Estresse** (ação livre), sem teste. A maldição cessa se você sofrer dano, soltar a ação, for nocauteado ou se o alvo for purificado.
>
> | Nível | Potência | Alcance |
> | --- | --- | --- |
> | 0 | Para o movimento de objetos. | — |
> | 1–2 | Imobiliza outros seres. | Curto |
> | 3–4 | Passa a afetar seres incorpóreos. | Médio |
> | 5 | — | Longo |

O que faz esse card funcionar:

- O Efeito tem uma frase e para. Ele não explica a consequência.
- A Mecânica cabe em um parágrafo e responde: custo, jogada, defesa, alvo, duração, saída e contraindicações.
- A tabela escala **alcance** e **o que afeta**, nunca a penalidade (fixa em −2).
- O Nv 0 tem piso narrativo (mover objetos), não ficção vazia.

## Números que se repetem

| Situação | Padrão da casa |
| --- | --- |
| Transformação (névoa, líquido, pele) | Segure **1 ação** + **2 PA**; dura enquanto segurar |
| Forma simples / disfarce | Segure **1 ação** + **1 PA** |
| Arma forjada (sangue, força) | Durabilidade = **PA comprometido × 2**; Nv 1/1/2/2/3 nos níveis 1–5 |
| Cura ao acertar | Cura **Estresse igual ao dano**, teto = Nível; −1 na regeneração de PA no turno seguinte |
| Controle / prender | **−2** fixo, uma caixa de Consequência, saída por **1 Estresse**, cessa se o autor sofrer dano |
| Clone / cópia | Durabilidade 1, sem turno próprio, limite = Nível, área atinge todos |
| Imunidade | Nv 0–2 mundana/alquímica · 3–4 mágica · 5 divina |
| Sentido passivo (visão, faro, audição) | Sem custo; tabela de alcance Médio → Longo → Extremo |
| Buff de aliados | 1× por cena, **1 PA por criatura**, bolsa de PA para ações físicas (máx. 2 por ação) |
| Debuff de equipamento | Reduz a Guarda em Nível; no Nv 5 ignora a Guarda de equipamento |
| Área | Nunca grátis: **1 caixa de Estresse**, como em `sistema/Combate.md` |

Nível 0 pode ser **piso narrativo** (mover o próprio sangue, separar um globo de gosma) ou **versão mínima** (curar 1 ponto, ver no escuro). O que não pode é não mudar nada na cena.

## Linhagens: quando filtrar o pool

Vampiro filtra por casta porque o sangue define o que o corpo consegue fazer. A tabela-resumo usa a coluna **Castas** no lugar de Habilidade Base, e o card lista a habilidade de cada linhagem:

```markdown
> **Habilidades Base:** *Forma da Noite* (Old Blood) · *Forma Quiróptera* (Blue e Pure) · *Criatura da Noite* (Thrall).
```

Regras práticas:

- Se uma habilidade é exclusiva de uma casta, o talento que depende dela também é.
- Um talento universal lista todas as habilidades que o habilitam, uma por linhagem.
- Não invente uma quarta habilidade só para deixar o pool simétrico.
- Se a linhagem não muda habilidade nem pool, ela é lore; não vire coluna.

## Erros que já apareceram no vault

- **Tabela-resumo que não bate com os cards.** O índice do Vampiro fala em 16 talentos, mas o pool tem 17. O validador compara tabela e cards, não o texto do índice; confira o número à mão ao editar.
- **Callout aninhado com `>>` solto.** Em `Uivo de Guerra`, uma linha começa com `>>` fora de um callout interno. Renderiza torto; o validador avisa.
- **Tabela de talento sem Nv 0.** Alguns passivos (Faro de Caçador, Audição Aguçada) vivem sem tabela; tudo bem, mas a decisão precisa ser consciente.
- **Talento que escala a penalidade.** Se a coluna de um debuff mostra −1, −2, −3 por nível, está errado: fixe a penalidade e escale alcance/afetados.
- **Duração alugada.** "+1 PA por turno" e "turnos máximos por Nível" cobram manutenção de uma ação segurada. O preço é o custo inicial.

## Vocabulário

Use os termos da ficha, não sinônimos:

- **PA comprometido**, **ação segurada**, **caixa de Estresse**, **caixa de Consequência**, **Defesa**, **Guarda**, **Obstáculo**, **Causalidade**, **Nível**, **Nv**, **Purificação**, **Descanso Curto/Longo**, **nocaute**.
- **Habilidades Base** (plural) no card; **Habilidade Base** no cabeçalho da tabela.
- **Linhagem** para casta/clã/origem; **raça** para a espécie inteira.
- **Alcance:** Toque, Curto, Médio, Longo, Extremo. **Nunca** metros.
- **Peso/volume:** "o que uma pessoa ergue", "o que uma carroça move", "o que só uma máquina de guerra move". **Nunca** quilos.

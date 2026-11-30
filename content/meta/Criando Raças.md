---
title: Criando Raças
aliases:
  - Como Criar Raças
  - Guia de Raças
  - Nota de Raça
type: meta
status: ativo
tags:
  - ddw
  - meta
  - guia
---

# Criando Raças

> [!warning] Nota interna
> Este é o **manual de escrita** das notas de raça. O jogador nunca lê esta nota: ele lê a nota da raça, que deve conter **só regra jogável**. Justificativa de design fica em [[decisions|Decisões de Design]]; chassi de efeito fica em `meta/efeitos/`.

## Princípios

- **A nota da raça é regra, não bastidor.** Nada de explicar por que a regra existe, nem de lembrar o autor de como escrever. Se a informação não serve para jogar, ela não entra.
- **Tudo que o jogador precisa está na nota.** Custo, jogada, alvo, duração, limites e contras de cada talento são escritos por extenso. A nota não pode depender de `meta/`.
- **Raça é identidade, não pacote de poder.** Ela dá capacidades e uma fraqueza clara, não um bônus numérico genérico.
- **Ficção primeiro.** Cada raça tem uma frase de abertura, um parágrafo de lore e, se houver, as linhagens. O tom é o do mundo, não o do manual.
- **Vocabulário do sistema.** **PA comprometido**, **ação segurada**, **Estresse**, **Defesa**, **Nível**. Não invente sinônimo para termo que a ficha já usa.

## Anatomia da nota

Na ordem, com `##` para as seções e um card colapsável (`> [!note]-`) por talento, como em [[Vampiro]]:

1. **Abertura** — arte da raça (se houver), citação ou gancho e um parágrafo de lore.
2. **Linhagens** — subdivisões internas da raça (castas, clãs, origens), em lista. Se não houver, pule a seção.
3. **Habilidades** — tabela das habilidades raciais, por linhagem. Sem linhagens, use uma linha com as habilidades lado a lado; o nome da habilidade já carrega o significado, sem coluna de "Domínio".
4. **Dificuldade** — a fraqueza da raça, em callout `[!warning]`.
5. **Talentos** — o pool racial, com a tabela de escolha e um card `> [!note]-` por talento.
6. **Notas relacionadas** — links de lore e do hub.

> [!tip] Esqueleto pronto
> Para não remontar a estrutura, copie [[Modelo de Raça]] e preencha. O modelo já traz o frontmatter, as seções na ordem acima e um card de talento vazio.

## O que a raça concede

| Concede | Regra |
| --- | --- |
| **Habilidades raciais** | Gratuitas, começam em **+0** e não gastam os pontos de criação nem contam no limite de 6 habilidades iniciais. |
| **Talentos raciais** | Pré-montados, **opcionais**, escolhidos na criação (até 3). Nível = nível da Habilidade Base. |
| **Dificuldade** | Uma fraqueza permanente e incondicional, que a ficção e a mecânica cobram sempre. |

> [!info] Uma fraqueza, não todas
> A ficção pode listar vários preconceitos, climas ruins e limitações. A nota escolhe **uma** para a mecânica; as outras viram lore. Escolha a que a mesa vai cobrar em jogo, não a mais bonita de escrever.

> [!warning] O que a raça não concede
> **Pontos de Atributo.** A especialização inicial vem só dos formatos de distribuição (`1/0/0/0`, `1/1/0/-1`, `2/0/0/-1`) — ver [[Atributos e Habilidades]]. Raça não mexe em Atributo na criação.

## Escrevendo os Talentos Raciais

Cada talento é um bloco com quatro partes, nesta ordem: **Habilidades Base**, **Efeito**, **Mecânica** e a tabela de **Potência**.

### Habilidades Base

Toda linhagem que pode escolher o talento precisa ter a habilidade que o habilita. Se a habilidade é exclusiva de uma casta, o talento é exclusivo dela — o pool é filtrado, não universal.

### Exceções raciais e chassis genéricos

A versão racial pode ser **mais forte** que o chassi genérico do mesmo efeito, porque a raça é a identidade da personagem. O que não pode é a força ser um bônus numérico solto: ela precisa vir da ficção da raça e manter um **contra** que a mesa possa usar.

- **A versão genérica mantém a restrição; a racial compra a exceção.** Se o chassi comum de uma forma intangível diz "não ataca", a versão racial pode atacar **se o corpo da raça justifica** (um slime que golpeia com a própria massa, por exemplo). O módulo registra a variante e o [[decisions|Decisões de Design]] registra o porquê; a nota pública só escreve a regra.
- **A exceção paga em outro lugar.** A versão racial que ataca na forma ainda tem os contras do chassi (energia, magia, espírito, fogo/frio) e um custo próprio (equipamento instável, PA comprometido, ação). Não remova o contra para "compensar" a força.
- **Não copie a exceção para o chassi.** O talento genérico continua valendo para outras raças; a exceção é da raça. Se a mesa quiser a versão forte em outra raça, ela paga o preço narrativo de ter aquele corpo.

### Efeito e Mecânica

- **Efeito:** uma frase. É o que o talento faz, e nada mais.
- **Mecânica:** a regra completa — quanto custa (ação, PA, Estresse), o que se rola, contra o que se rola, quem é o alvo, quanto dura, o que encerra o efeito.
- **Contras:** o que o talento **não** faz. Vento, sol, metal, testemunhas, velocidade — o contra é o que dá sabor e evita discussão na mesa.
- **Efeito é fantasia; Mecânica é aplicação.** O Efeito descreve o poder pelo que ele **é** na ficção ("você move o cenário com a mente"), não pelo que ele faz mecanicamente ("forja uma arma"). A arma, a maldição, o bônus são **como** a mecânica entrega a fantasia. E a frase de efeito **não explica a consequência**: "e o mundo físico deixa de alcançar você" já é mecânica. Diga o que acontece na cena e pare.
- **Corte o que o efeito já diz.** Se a mecânica já implica que o alvo não escapa, não escreva "isso não é fuga"; se a tabela já mostra o Nível, não repita no texto. E se a primeira frase já traz a condição ("seu golpe mata..."), não escreva um segundo parágrafo listando "só por sua mão, só essa caixa, só uma vez" — é a mesma frase dita três vezes. Texto curto é regra clara.
- **Não explique a não-interação óbvia.** Se o talento só mexe na Guarda de equipamento, não escreva "a Causalidade continua inteira" nem "se o alvo não usa equipamento, não funciona". A ausência de regra já é a regra; o texto só delimita o que **não** é óbvio.
- **A tabela é a fonte dos números.** Se a coluna já mostra o total, o texto diz o **ritmo** ("1 caixa por turno") e as **condições de término** ("purificação ou total atingido"), não repete "Nível caixas". Nomeie a coluna pelo que ela mede: "Total de caixas" quando é total, "Por turno" quando é ritmo. "Teto" é vago.
- **O efeito também é ficção.** Quando o poder tem uso óbvio fora da mecânica (parar um projétil, segurar uma porta), diga numa nota que ele pode compor uma ação normal **sem bônus** — mesma jogada, mesmo custo. O talento muda *como* a ação acontece, não *quanto* ela vale.
- **Sem travessão de enfeite.** O travessão serve para um aparte por parágrafo, não para toda frase. Se a frase pede dois, corte um: use ponto, vírgula ou dois-pontos. E não diga a mesma coisa duas vezes na mesma frase ("o corpo impuro não repõe partes perdidas: membro arrancado continua arrancado").
- **Talento se escreve em prosa, não em checklist.** A mecânica de um talento é um parágrafo (no máximo dois), não uma lista de bullets. Bullet só para **opções reais** — formas de um talento, categorias, linhagens —, nunca para fatiar a regra em "custo / alvo / limite". Se você sentiu vontade de usar bullet, é sinal de que a mecânica está se decompondo em duas regras.
- **A ação segurada é uma só.** Escreva "segure **1 ação** e comprometa **N PA**" e faça a jogada **dessa** ação. "Gaste 1 ação para aplicar e depois faça uma jogada de ação" lê como duas ações — e o jogador vai cobrar duas.
- **Custo com degraus vira tabela.** Três ou mais faixas de custo (comando simples / composto / contra o instinto) entram em tabela, não em prosa.
- **Duração é a ação segurada, não um contador.** Enquanto você segurar, dura; soltar encerra. Não cobre **+1 PA por turno** nem "turnos máximos por Nível": manter não gasta ação nem PA novo, e o preço já está no custo inicial. Duração por Nível é aluguel disfarçado de escada.

### Escalas

- **Alcance canônico:** **Toque → Curto → Médio → Longo → Extremo**, definido em [[Aprofundando Talentos#Alcance|Aprofundando Talentos]]. **Médio é a cena; Longo é o horizonte.** Não invente metros.
- **Sem quilos.** Não escreva "até 10 kg" nem "até 500 kg". Use metas narrativas: o que uma pessoa ergue, o que uma equipe ou carroça move, o que só uma máquina de guerra move.
- **Área é comprada, não é degrau.** O sistema já cobra área com **1 caixa de Estresse** ([[Combate#Ataques em Área|Ataques em Área]]). Um talento racial não ganha área de graça no Nv 5: se a área for o ponto, ela é paga como qualquer ataque em área.

### A escada de potência
**Um talento, um efeito.** O nível nunca acrescenta uma capacidade nova: ele aumenta a **potência** da mesma capacidade.

| Pode escalar | Não pode escalar |
| --- | --- |
| Alcance, distância | Ganhar uma regra que o talento não tinha |
| Duração, número de turnos | Trocar de tipo de efeito no meio da escada |
| Escala, volume, quantidade (em metas narrativas) | Virar imunidade onde era resistência |
| Quantidade / o que você afeta | Resolver sozinho o que a Habilidade deveria resolver |
| Bônus numérico | Ignorar um custo que a nota estabeleceu |
| Facilidade (Obstáculo menor) | Escalar a **penalidade** de um debuff |

> [!example] Teste rápido
> Se para o Nível 5 funcionar você precisa **explicar uma regra nova**, aquilo não é uma escada: é **outro talento**. Separe.

**Debuff tem teto, não escada.** Penalidade que escala com o Nível vira stun. Use um valor fixo (ex.: **−2**) e escale **o alcance** e **o que/o quem** o talento afeta. O nível não transforma "atrapalha" em "impede".

### Imunidades e resistências

- **Escreva o efeito, não a explicação.** Se a imunidade vale, a mecânica diz "o efeito não acontece: sem jogada, sem caixa". O porquê fica fora da nota.
- **Escalone pela origem da fonte, não pelo formato do debuff.** Mundana/alquímica → mágica → divina. **Maldição é formato, não fonte**: uma praga que seca o sangue pode vir de um veneno, de uma magia ou de um deus, e é a origem que decide se a imunidade cobre.
- **Delimite o escopo.** Diga o que a imunidade cobre e o que continua normal — em especial que **dano de outra origem** segue valendo. Imunidade a veneno bloqueia o dano do veneno, não o corte da lâmina.
- **Não contradiga o corpo da raça.** Se o slime é feito de ácido, ácido não é a exceção que fura a imunidade; se o corpo é de pedra, queda não é o contra. A imunidade pode ter limites, mas eles precisam fazer sentido com a ficção que a raça já estabeleceu.
- **Inato não tem "antes".** Não escreva "não limpa efeito já ativo": o corpo sempre foi assim. Essa frase só faz sentido para imunidade adquirida.
- **Imunidade não é resistência.** Se a intenção é "resiste, mas pode vencer", use Defesa/Obstáculo e diga isso — não chame de imune.

### Controle e debuffs

- **Penalidade fixa, não Nível.** Ver "A escada de potência": debuff que escala vira stun.
- **Saída custa recurso.** O alvo não pode sair só gastando **1 ação** — isso é imposto de tempo, não Maldição. A saída deve custar algo limitado: **1 caixa de Estresse** (ação livre) ou purificação. O alvo escolhe pagar, ou agir com a penalidade e manter o slot ocupado.
- **O slot é o dente.** A maldição ocupa uma caixa de Consequência; alvo sem caixa livre cai nocauteado. É aí que o controle morde, não na penalidade.
- **Quem prende fica exposto.** O controle cessa se o autor sofrer dano, soltar a ação ou for nocauteado. Escreva isso na mecânica.
- **Catalisador trivial tem teto.** Se o gatilho é banal (um olhar, um toque, uma palavra), escreva na mecânica que ele não alcança **Causalidade maior que a do autor** — é o que impede o controle barato de dobrar chefes. Gatilhos caros (nome verdadeiro, sangue, objeto pessoal) compram o direito de tentar qualquer Causalidade; ver [[Aprofundando Talentos#Selos de Controle|Selos de Controle]].

### Nível 0

Habilidade racial começa em +0, então **todo talento racial nasce em Nível 0**. O Nv 0 pode ser de dois tipos:

- **Piso narrativo:** o poder já existe na ficção, mas a mecânica tática começa no **Nv 1**. É o caso de talentos de arma/controle: a Hemocinese move o próprio sangue, a Telecinese move objetos — sem forjar arma, sem prender ninguém.
- **Versão mínima:** o efeito já funciona mecanicamente, fraco (curar 1 ponto, ver no escuro).

O que não vale é **Nv 0 vazio de ficção**: "você sente o poder" sem nada acontecer na cena.

### Clones, corpos extras e servos

Um talento que cria clones, sombras, servos ou corpos extras não cria **turnos extras**. A regra base é: cada ação do corpo extra é uma ação sua; você gasta a ação e os recursos que ela exigir (PA, Estresse), e o corpo só muda o ponto de origem.

- **Durabilidade, não ficha.** O clone tem durabilidade (1 ou Nível) e qualquer dano o desfaz. Ele não tem Estresse, Consequências nem turno próprio.
- **Pode usar suas Habilidades e Talentos?** Se sim, ele é um **ponto de origem**, não um ator novo: usa os seus níveis, gasta os seus recursos e sofre os seus custos. Se não, ele é só isca e olho. Escolha e escreva.
- **Recursão tem teto.** Se o clone pode usar o talento que o criou, o limite de corpos ativos vale para todos. Sem um teto global, a corrente não tem fim.
- **Bloqueio é um segundo efeito.** "O clone se joga na frente e anula o ataque" transforma qualquer ataque em 1 de dano e trivializa a Guarda. Ou o clone é só um corpo que pode ser atacado, ou o bloqueio vira um **talento complementar**. Não embuta os dois no mesmo talento.
- **Área é o contra natural.** Um ataque em área atinge todos os clones na área e o original. Escreva isso.

### O que fica fora da nota

- Nome de módulo de efeito (`E41`, `E80`…) e qualquer link para `meta/`.
- Justificativa, placar de revisão, comparação com a 1ª edição.
- Instruções para quem escreve a nota.

## Checklist

- [ ] A nota tem abertura, linhagens (se houver), habilidades, dificuldade, talentos e notas relacionadas.
- [ ] Nenhuma habilidade racial concede bônus de Atributo.
- [ ] Todo talento tem Habilidades Base explícitas por linhagem e um pool filtrado por casta.
- [ ] Todo talento tem **Efeito** de uma linha e **Mecânica** completa e autossuficiente.
- [ ] O **Efeito** descreve a fantasia; a **Mecânica** descreve a aplicação.
- [ ] A escada de potência não introduz regra nova em nenhum nível.
- [ ] O Nível 0 entrega piso narrativo ou versão mínima — nunca ficção vazia.
- [ ] Nenhum talento racial pede escolha de categoria na criação.
- [ ] Clones e corpos extras não têm turno próprio; cada ação deles é a do personagem.
- [ ] A tabela nomeia o que mede: total é total, por turno é por turno.
- [ ] A imunidade não contradiz o corpo da raça.
- [ ] O alcance usa a escala canônica; não há quilos.
- [ ] Nenhum degrau ganha **área** de graça; área é paga com Estresse.
- [ ] A duração é a **ação segurada** — sem +1 PA por turno e sem turnos máximos por Nível.
- [ ] Debuff tem penalidade fixa, não escalada por Nível.
- [ ] Controle tem saída que custa **Estresse** ou purificação, não só 1 ação.
- [ ] Os contras estão escritos (o que o talento não faz).
- [ ] Nenhum link para `meta/` no texto público.

## Erros comuns

- **Escada que troca de efeito.** Nv 1 dá PA, Nv 3 dá resistência, Nv 5 fura Guarda: são três talentos, não um.
- **Mecânica terceirizada.** "Funciona como o efeito X" — o jogador não tem X.
- **Talento que substitui a Habilidade.** O talento é peça de quebra-cabeça; a Habilidade é o ofício.
- **Bônus sem preço.** Toda potência tem custo (PA, ação, Estresse, duração, contra).
- **Nível 0 vazio de ficção.** "Você sente o poder" sem nada acontecer não é piso. Um Nv 0 narrativo (mover objetos, mover o próprio sangue) vale; um Nv 0 que não muda nada na cena, não.
- **Debuff que escala até virar stun.** Penalidade = Nível no Nv 5 prende o alvo de vez. Fixe o valor (ex.: **−2**) e escale o alcance e o que/o quem o talento afeta.
- **Saída de graça.** "Gasta 1 ação e sai" é imposto de tempo, não Maldição. A saída precisa custar **Estresse** ou purificação.
- **Área como degrau.** O sistema já vende área por Estresse; não dê área no Nv 5 de graça.
- **Duração alugada.** "+1 PA por turno" e "turnos máximos por Nível" cobram manutenção de uma ação segurada, que a regra já diz que não se reinveste. O preço é o custo inicial; a duração é o quanto você segura.
- **Conversão com reembolso.** Estresse → PA somado a Cura, regeneração ou lifesteal é PA de graça: qualquer acerto fecha um `[1]`. Trave a caixa marcada até o fim da cena, ou não cobre só o gatilho.
- **Número de peso.** "Até 500 kg" não é escala do sistema; use metas narrativas.
- **Raça que dá Atributo.** Já foi removido; não reintroduza por tabela de modificadores.
- **Talento que é só um adjetivo.** "Não sente dor" ou "não fica doente" sem uma mecânica que mude a cena não é talento; é lore. Se for para ser talento, dê escopo, origem de fonte e contra.
- **Escolha de categoria na criação.** Talento racial é pré-montado; não peça ao jogador para escolher "armadura ou escudo" na criação. Fixe a categoria na receita (ex.: **equipamento**) e deixe a ficção decidir o resto.
- **Bloqueio de clone como parte do clone.** Um clone que anula qualquer ataque é uma segunda defesa, não uma consequência de "estar em dois lugares". Separe em talento complementar ou remova.
- **Tabela que não diz o que mede.** "Teto" sem dizer se é por turno ou total gera a pergunta errada. Nomeie a coluna.

## Lições de design, formatação e estilo

> [!info] O que fica desta sessão
> O Lycan foi o teste. O que interessa para a próxima raça não é o lobo: são as decisões que se repetem. [[Lycan]] fica como exemplo; esta seção é a régua.

### Design

| Princípio | O que evitar | O que fazer |
| --- | --- | --- |
| A forma é identidade | Dar a forma central de graça | O talento que libera a forma é o centro da nota |
| Disfarce é identidade | Rosto novo a cada cena | Uma face fixa, escolhida na criação |
| Custo fixo, potência escalada | Custo que sobe com o Nível | 1 ação + 1 PA; o Nível muda alcance, quantidade ou bônus |
| Sem penalidade gratuita | −1 nível "porque sim" | Se a ficção permite, o talento funciona igual |
| Maldição tem dente e saída | Condição sem slot e sem fim | Slot + purificação/Estresse + Obstáculo que escala com o agressor |
| Alvo é ficção | "Qualquer humanoide" por conveniência | Só o que o lore justifica |
| Transformação de PJ é mudança de raça | "Compra talentos com pontos de progressão" | Habilidades raciais + Slots de Talento |
| Fraqueza clara | "Não pode ser curado" sem escopo | "Caixas de prata não desmarcam na cena, não importa a fonte" |
| Cena social sem regeneração | Bolsa ou custo de 5 PA | Bônus fixo e custo fixo |

### Formatação

- **Um termo por forma.** Escolha "forma bestial" e não alterne com "híbrida" e "meio-lobo".
- **Vocabulário da ficha.** "Ações sociais", não "Carisma"; "Slots de Talento", não "pontos de progressão".
- **Tabela mede uma coisa.** A coluna diz "PA reservado" ou "Disfarce +Nível"; não misture as duas.
- **Card padrão.** Efeito em uma linha; Mecânica em prosa; tabela só para escala.
- **Nv 0 com piso.** Se o talento não faz nada no Nv 0, ele não existe.
- **Autossuficiência com link.** Regra de equipamento se linka ([[Equipamentos]]), não se repete.
- **Três lugares, uma regra.** Nota da raça = regra publicada; variantes do banco = chassi; `decisions` = só sistema. Talento racial não se duplica no design log.

### Estilo de escrita

- **Ficção primeiro.** O Efeito descreve a fantasia; a Mecânica descreve a aplicação.
- **Corte o que o sistema já diz.** Se a tabela mostra o número, o texto diz o ritmo. Se a regra está em outra nota, linkie.
- **Contra é sabor, não pegadinha.** O jogador precisa ver o preço antes de pagar.
- **Nome carrega significado.** "Pele de Cordeiro", "Garras de Predador", "Audição Aguçada".
- **Lore dá lugar, não poder.** A raça precisa de um lugar no mundo; o talento não precisa de uma segunda explicação.
- **Simplificar é design.** Se um detalhe não muda a cena, corte.

> [!example] Teste rápido
> - A regra muda a cena? Se não, é lore.
> - O contra é previsível? Se o jogador só descobre depois, é pegadinha.
> - A forma é a identidade? Se o talento dá a forma de graça, o conflito evapora.
> - A tabela mede uma coisa? Se mede duas, separe.

## Notas relacionadas

- [[Talentos]] — como talentos funcionam na mesa.
- [[Aprofundando Talentos]] — categorias de efeito, selos, cura, invocação.
- [[Categorias de Talentos]] — o que cada tipo de talento pode fazer.
- [[Atributos e Habilidades]] — habilidades raciais e formatos de distribuição.
- [[Vampiro]] — nota de raça com castas, tomada como modelo.
- [[Slime]] — nota de raça sem castas, tomada como modelo para raças sem linhagens.
- [[Lycan]] — raça portada da 1ª edição; caso de estudo das lições acima.
- [[Modelo de Raça]] — esqueleto vazio para copiar ao escrever a próxima raça.
- Skill `criando-racas` (`.opencode/skills/criando-racas/`) — o fluxo executável deste guia: entrevista, escrita, revisão e validador automático.
- [[decisions|Decisões de Design]] — o porquê de cada decisão.
- [[index|Mapa de Conteúdo]] — hub do vault.

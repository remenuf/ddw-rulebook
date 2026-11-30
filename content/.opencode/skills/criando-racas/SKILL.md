---
name: criando-racas
description: Cria, revisa e porta raças jogáveis de DDW 2ª Edição (Erwood), escrevendo a nota em racas/<Nome>.md com linhagens, três habilidades raciais em +0, uma dificuldade permanente e um pool de talentos raciais pré-montados em cards. Use sempre que o usuário pedir uma nova espécie, povo ou raça jogável, uma casta/linhagem, talentos raciais, ou pedir para revisar, completar ou portar uma raça do sistema DDW — mesmo que ele não diga "skill" ou "nota de raça".
metadata:
  version: "1.0"
  language: pt-BR
  vault: DDW 2ª Edição
---

# Criando Raças — DDW 2ª Edição

Esta skill transforma um brief de ficção em uma **nota de raça publicável**: regra jogável, autossuficiente e no tom de Erwood. O trabalho difícil não é inventar poderes; é manter **uma fraqueza**, **um efeito por talento** e custos que a mesa consegue cobrar sem discussão.

O produto é sempre um arquivo em `racas/<Nome>.md`, mais a atualização do índice e do hub.

## Antes de escrever

Leia, nesta ordem, o contexto canônico. Não improvise as regras de memória.

1. `meta/Criando Raças.md` — o manual completo de escrita. É a fonte de verdade; se ele não existir ou estiver vazio, pare e avise em vez de inventar.
2. `meta/Modelo de Raça.md` — o esqueleto. Há uma cópia em `assets/Modelo de Raça.md`; use a do vault quando estiver disponível.
3. A raça-modelo que combina com a forma pedida:
   - `racas/Vampiro.md` — com linhagens (castas) e pool filtrado.
   - `racas/Slime.md` — sem linhagens, três habilidades lado a lado.
   - `racas/Lycan.md` — raça portada, com a forma como identidade.
4. `meta/Índice de Efeitos.md` e os módulos `meta/efeitos/E*.md` relevantes — antes de inventar um chassi, veja se ele já existe. Variante entra no módulo pai; não abra um `E##` quase duplicado.
5. `meta/decisions.md` — decisões anteriores que a raça não pode contradizer.
6. `lore/Deuses e Cosmologia.md` e `racas/Índice de Raças.md` — lugar da raça no mundo e o que já está ocupado.

Leia em paralelo quando possível. O guia completo manda mais que os resumos desta skill.

## Entrevista mínima

Não escreva antes de ter resposta para estas perguntas. Se o brief do usuário já respondeu, não repita a pergunta: confirme em uma linha e siga.

- **Corpo e cena:** o que a raça é fisicamente, o que ela faz que ninguém mais faz, e o que o mundo vê quando ela entra na sala?
- **Fraqueza:** qual é a **única** limitação que a mesa vai cobrar em jogo? (Preconceito e clima ruim podem ser lore; a mecânica escolhe uma.)
- **Linhagens:** existem castas, clãs ou origens internas? Se sim, quais habilidades cada uma recebe e quais talentos ficam restritos?
- **Lugar no mundo:** onde vive, do que vive, com quem briga, o que Erwood acha dela?
- **Piso Nv 0:** o que cada talento já faz na ficção antes de a mecânica tática ligar?
- **Contras:** o que a raça **não** faz? Qual contra o jogador consegue prever antes de pagar?

Se o usuário pediu só um talento ou uma linhagem, não reescreva a raça inteira: mexa só no bloco pedido e mantenha o resto.

## Fluxo de escrita

1. **Fixe a ficção em duas frases.** Uma para o corpo/identidade, uma para a fraqueza. Se não conseguir, a raça ainda não está pronta.
2. **Escolha a anatomia.** Com linhagens: tabela de habilidades por coluna e pool filtrado. Sem linhagens: uma linha com três habilidades e pool aberto. Linhagem só existe se mudar **habilidade, pool ou lugar social**; se for só estética, é lore e não vira coluna.
3. **Escreva as habilidades.** Gratuitas, começam em **+0**, não gastam pontos de criação. Três é o tamanho da casa. O nome carrega o significado; não crie coluna de "Domínio".
4. **Escreva a dificuldade.** Um callout `[!warning]`, uma fraqueza permanente e incondicional, com escopo e o que a suspende (se algo suspender). O resto vira lore.
5. **Monte o pool.** Sem linhagens, oito talentos é o tamanho da casa (Slime, Lycan); com linhagens, o pool total pode ser maior, porque cada casta enxerga um subconjunto (Vampiro), mas cada personagem ainda escolhe três. Para cada talento:
   - Nome que carrega significado ("Pele de Cordeiro", "Estômago Químico").
   - **Habilidades Base** explícitas por linhagem, separadas por `·`.
   - **Efeito** de uma frase: a fantasia, não a consequência.
   - **Mecânica** em prosa: custo (ação, PA ou Estresse), jogada, defesa, alvo, duração, o que encerra e os contras.
   - Tabela de **Nível 0–5** com **um** eixo que escala (alcance, quantidade, bônus, duração). Nv 0 tem piso narrativo ou versão mínima. Passivo puro (um sentido, uma imunidade) pode viver sem tabela, mas a Mecânica precisa dizer o que o Nível muda — ou que nada muda.
   - Se o talento usa equipamento, **fixe a categoria na receita** (ex.: escudo, arma) em vez de pedir ao jogador para escolher na criação.
6. **Copie o modelo** e preencha. Não invente seções nem reordene.
7. **Rode o validador** e corrija todo erro. Avisos são pontos de revisão, não ruído.
8. **Peça a revisão humana** antes de promover `status` para `ativo`.

## Regras que não se negociam

- **Raça não concede pontos de Atributo.** A especialização vem dos formatos de distribuição em `sistema/Atributos e Habilidades.md`. Habilidades raciais começam em +0.
- **Um talento, um efeito.** O nível escala **potência**; nunca acrescenta capacidade nova. Se o Nv 5 precisa de uma regra que o Nv 1 não tinha, são dois talentos.
- **Efeito é fantasia; Mecânica é aplicação.** O Efeito diz o que o poder **é** na cena ("você veste a noite"); a Mecânica diz como se rola, quanto custa e o que encerra.
- **A ação segurada é uma só.** "Segure **1 ação** e comprometa **N PA**" e faça a jogada **dessa** ação. Manter não gasta ação nem PA novo; a duração é enquanto você segurar. Nada de "+1 PA por turno" nem "turnos máximos por Nível".
- **Debuff tem penalidade fixa** (ex.: **−2**). O nível escala alcance e quem/o que é afetado, não a penalidade. Penalidade que escala vira stun.
- **Controle tem dente e saída.** Ocupa uma caixa de Consequência; a saída custa **1 caixa de Estresse** (ação livre) ou purificação, nunca só 1 ação. O efeito cessa se o autor sofrer dano, soltar a ação ou for nocauteado. Catalisador trivial (olhar, toque, palavra) não alcança **Causalidade maior** que a do autor; gatilhos caros (nome verdadeiro, sangue, objeto pessoal) compram o direito de tentar.
- **Área não é degrau.** O sistema cobra área com **1 caixa de Estresse** (`sistema/Combate.md#Ataques em Área`). Nenhum talento racial ganha área de graça no Nv 5.
- **Alcance canônico:** Toque → Curto → Médio → Longo → Extremo. **Médio é a cena; Longo é o horizonte.** Não invente metros nem quilos; use metas narrativas.
- **Imunidade se escreve pelo efeito e pela origem:** mundana/alquímica → mágica → divina. Diga o que continua valendo (dano de outra origem). Não contradiga o corpo da raça. Imunidade inata não tem "antes": não escreva que ela "não limpa efeito já ativo".
- **Clone não tem turno próprio.** Cada ação do clone é uma ação sua, com seus recursos. Durabilidade 1 ou Nível; dano o desfaz; área atinge todos.
- **A nota pública não fala de `meta/`.** Sem IDs de módulo (`E41`), sem link para `meta/`, sem justificativa de design, sem instrução para o autor. Isso fica em `meta/decisions.md` e nos módulos.
- **Prosa, não checklist.** A Mecânica é um parágrafo (no máximo dois). Bullet só para opções reais (formas, categorias, linhagens). Custo com três ou mais degraus vira tabela.
- **A tabela é a fonte dos números.** O texto diz o ritmo e as condições de término; a coluna diz o que mede ("Total de caixas", "Por turno"), nunca "Teto".

## Ferramentas da skill

- `scripts/validar_nota.py racas/<Nome>.md` — checagem estrutural e de linguagem. Rode depois do rascunho; erro bloqueia, aviso pede decisão.
- `assets/Modelo de Raça.md` — cópia do esqueleto para começar. A fonte é `meta/Modelo de Raça.md`.
- `references/exemplos.md` — como as três raças prontas resolvem linhagens, tabelas, custos e contras; números que se repetem.
- `references/revisao.md` — protocolo de revisão em passes, com evidência por item.

## Entrega

Ao terminar, informe:

- O caminho da nota criada ou alterada.
- Em uma linha por bloco: linhagens (se houver), habilidades, dificuldade, tamanho do pool.
- A saída do validador (erros e avisos restantes).
- O que foi atualizado fora da nota: `racas/Índice de Raças.md`, a seção **Raças** de `index.md` e, se for o caso, `meta/TODO.md`.
- O `status` do frontmatter: nota nova nasce `rascunho`; só vira `ativo` com revisão humana.

## Revisar ou portar uma raça existente

- **Preserve o nome e a identidade.** Não renomeie a raça nem troque a fraqueza sem pedido explícito.
- **Portar da 1ª edição é reconstruir, não traduzir.** Mantenha a fantasia e o lugar no mundo; reescreva a mecânica no vocabulário atual (PA comprometido, ação segurada, Estresse, Defesa, Nível). Registre o porquê em `meta/decisions.md`, não na nota.
- **Talento racial não se duplica no design log.** Nota da raça = regra publicada; módulo de efeito = chassi e variantes; `decisions` = só sistema.
- **Ao mexer em uma raça pronta,** rode o validador antes e depois para não quebrar o que já estava consistente.

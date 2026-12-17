---
title: Decisões de Design
aliases:
  - Development Decisions
  - Decisões
  - Design Log
type: meta
status: ativo
tags:
  - ddw
  - meta
---

# Decisões de Design — DDW 2ª Edição

Registro de design das mecânicas nas notas de `sistema/`. As notas de regra são a **fonte da verdade**; este arquivo guarda o **porquê** e o histórico de cada decisão. Decisões novas entram na seção correspondente.

## Convenção de Dificuldade (Obstáculos)

- Modelo canônico: obstáculos negativos são **subtraídos** — `Resultado = PA + Habilidade/Talento + Obstáculo` (o Obstáculo é um número negativo).
- Conversão para números-alvo falados em voz alta: `Alvo = 2 + |Obstáculo|`.
- Faixas de teleporte: `−2 … −18`.
- Motivo: uma fórmula consistente no livro inteiro; elimina a confusão de sinal.

## Pontos de Ação (PA) e PA Comprometido

- Reserva: **8 PA por cena**.
- Regeneração: **+2 por turno**, apenas em cenas com ordem de turnos (combate).
- Escada de custo: `0 / 1 / 2 / 4 / 8`.
- Removida a antiga cláusula de "recuperar metade ao concluir".
- Ações seguradas usam **PA comprometido** (teto `máximo − comprometidos`); PA comprometido **não regenera** enquanto preso, **não é devolvido ao liberar**, e o teto se recompõe na troca de cena.
- Sem teto de atributo para PA. `turno = post`.

## Causalidade

- Começa em **0**; sobe **apenas** por Convergências (+1 cada).
- Não se compra na criação, nem com os pontos de atributo dos Níveis 4 e 8 (o texto diz "exceto Causalidade").
- **Apoteose** em Causalidade 5.
- Motivo: recompensa personagens longevas; ficar offline nos Níveis 1–8 é intencional.

## Escala de Alcance

- Cinco faixas **ancoradas na cena**, não a metros: **Toque → Curto → Médio (a cena) → Longo (o horizonte) → Extremo**, definidas em [[Aprofundando Talentos#Alcance|Aprofundando Talentos]].
- Motivo: os módulos de efeito usavam "curto/médio/longo" em dezenas de notas **sem definição**, cada um chutando a própria intuição. Talentos precisavam de uma régua única antes de escrever escadas de alcance.
- **Alcance não é visão nem esquiva:** obstáculo no caminho continua valendo, e ataque fora do alcance simplesmente não acontece (não é penalidade).
- Talentos raciais usam a escala: a *Ecolocalização* vai de **Médio** (Nv 0–1) a **Longo** (Nv 2–4) e chega a **Extremo** só no Nv 5.

## Distribuição de Atributos na Criação

- Na criação, o jogador escolhe **um de três formatos** para os quatro atributos de foco (Arcanismo, Proeza Marcial, Fé, Genialidade): **1/0/0/0**, **1/1/0/-1** ou **2/0/0/-1**.
- Os valores são **permutáveis** entre os quatro atributos. Não existe um "orçamento" a somar: os formatos definem o **formato do investimento**, e o terceiro permite chegar a **2** em um atributo — o teto da criação sobe, em troca do **-1** em outro.
- **Formato é identidade, não build:** o **-1** existe para dar uma fraqueza declarada em troca de especialização, e cobra de verdade (afeta tudo que depende daquele atributo, incluindo Habilidades compradas).
- **Motivo:** raças **não concedem mais pontos de Atributo na criação**. O bônus racial saiu do orçamento, então os três formatos passam a carregar sozinhos a especialização da personagem — inclusive o acesso ao teto **2** na criação. Raça agora entrega apenas suas **Habilidades** (em +0, fora do limite inicial).
- Causalidade fica de fora dos formatos — continua **0** até a primeira Convergência.

## Títulos de Causalidade Condicional

- Bônus situacional ativo enquanto o título estiver equipado **e** sua condição narrativa valer.
- **+1 fixo, sem escalonamento**; não conta como progressão nem soma para a Apoteose; vale para todos os usos de Causalidade.
- Exemplos: *Clérigo Sagrado*, *Protetor dos Inocentes*, *Soberano*, *Guardião do Posto*.

## Nocaute, Morte e Recuperação

- **Nocaute** = *indefeso* (não age nem defende; ataques ignoram a Defesa). Dura até ser curado ou até um **Descanso Curto**; acordar limpa o Estresse, mas mantém as Consequências.
- Morte só por **Golpe de Misericórdia** (ataque deliberado a um alvo indefeso) ou por efeito narrativo explícito — nunca por um único golpe ou azar.
- **Última Resistência**: um PJ diante de um Golpe de Misericórdia ganha uma última ação desesperada; a morte continua possível, mas nunca arbitrária.
- Callout **Tom da Mesa**: *Heroico* / **Sombrio (padrão)** / *Brutal*; a letalidade é sempre telegrafada.
- **Descanso Curto** (pausa ao fim da cena): limpa o Estresse, desperta os caídos e cura Leve. **Descanso Longo** (entre aventuras): também cura Média. **Grave** exige uma aventura dedicada à cura.
- **Estresse é limitado por descanso, não por cena**: cenas emendadas sem pausa (combate → perseguição → combate) carregam o Estresse por todas elas.
- A coluna de recuperação da tabela de Consequências foi reescrita com os descansos nomeados.

## Economia de Ação, Guarda e Iniciativa

- **2 ações/turno** (atacar, buffar, debuffar, curar, invocar).
- Cada ação é paga com PA: `(PA ou Equipamento) + Habilidade ou Talento`; uma ação de **0 PA** custa uma caixa de Estresse.
- **Ações seguradas**: 1 ação para iniciar + PA comprometido; a manutenção custa só PA (nenhuma ação); liberar devolve o PA.
- **Defesa = Guarda**: postura segurada, **1 ação para erguer**, PA comprometido para manter, defende contra **todos** os ataques. Sem a Guarda, sobra apenas a **Defesa Passiva (Causalidade)**.
- **Sem mecânica de reação no núcleo** — defesa reativa ou de última hora é só de Talento.
- **Defender um Aliado (Guarda Compartilhada)**: a Guarda sempre cobre você; estendê-la a **um aliado** (1 ação, mesmo valor/PA); o excedente atinge o aliado atacado; proteger mais de um aliado, ou à distância, exige Talentos.
- `Postura` renomeada para **Guarda**.
- **Iniciativa**: o lado dos jogadores age primeiro, em ordem livre/acordada; inimigos ordenados por **Talento → Habilidade → Causalidade → valor da Habilidade → dado**; emboscada inverte pela narrativa.

## Equipamentos e Ações Seguradas (Durabilidade)

- Equipamento substitui PA: `Nível do Equipamento + (Habilidade ou Talento)`; Durabilidade Máx. = `Nível × 2`.
- Perda de durabilidade = **Dificuldade Final** da ação; uso consecutivo sem intervalo de PA dobra (×2, ×4…).
- Itens mágicos ganham um escudo de durabilidade por cena igual ao **Arcanismo** do usuário.
- **Equipamento em ações seguradas**: segurar drena durabilidade a cada turno — ações seguradas comuns perdem, por turno, durabilidade = dificuldade final; a **Guarda** desgasta **por impacto** (durabilidade = a dificuldade de cada ataque bloqueado). Ambos são **lineares** e isentos do multiplicador de sobrecarga.
- Princípio: **PA sustenta (pontos presos), equipamento estoura ou segura no aperto (item desgasta)**. Sombrio por escolha — um escudo é um salvamento, não uma muralha.

## Consequências — Gravidade do Excedente (B2)

- O jogador escolhe quais caixas de Estresse queimar; **excedente = o que sobra**, e a gravidade deriva dele.
- Faixas: **Leve** ≤2, **Média** ≤4, **Grave** ≤6.
- **O excedente carrega**: cada 6 pontos preenchem uma Grave, e o resto segue as faixas — 7–8 → Grave + Leve; 9–10 → Grave + Média; 11–12 → Grave + Grave; **13+** preenche os três espaços → **Nocaute**.

## Ataques em Área (C1)

- Marcar uma caixa de Estresse é a **sobretaxa por atingir vários alvos**, paga mesmo errando ou sem alvos válidos.
- O Atributo entra no cálculo da área e é dividido entre os alvos com Causalidade ≥ a do atacante.
- Sem caixas de Estresse, vale a **Regra Global de Custos** (receber uma Consequência e, então, Nocaute).

## Cooldown, Cenas e Recuperação (#8)

- **Cooldown = PA gasto (mín. 1), medido em turnos.** Um **turno = um post**, em *qualquer* cena (inclusive roleplay livre); o cooldown cai **−1 por post**.
- **Passagem de tempo** (troca de cena, viagem, espera) **limpa o cooldown restante** — na prática, o cooldown é um limitador de cena.
- **Exaustão** = marcar uma caixa de Estresse para encurtar o cooldown pelo valor dela (a caixa `[2]` limpa 2 turnos, a `[1]` limpa 1).
- **Ações seguradas entre cenas** dependem da narrativa (o Narrador decide): buffs, transformações, construtos e a Guarda tendem a persistir; efeitos instantâneos terminam.
- **Cura vence o portão do descanso**: pode restaurar Estresse sempre que houver pausa para agir (mesmo entre cenas emendadas) — é magia paga, não recuperação automática.
- **Consumíveis**: o limite de `Proeza Marcial + 1` por cena reseta **por cena** (mantido simples — o jogo importa mais que o realismo).

## Removido — Conceder o Golpe

- **Removido (em espera).** A mecânica deixava um defensor baixar a Guarda para ganhar PA, mas a recompensa era mal definida: escalava com o dano inimigo e não havia devolução sensata quando a Guarda vinha de equipamento.
- Cortado por agora; o "baixar a Guarda de graça" já cobre a intenção. Revisitar só se conquistar uma **troca distinta**.

## Aventuras (Missões)

- Nova nota `sistema/Aventuras.md`, apresentando as **Aventuras** — a camada de aventura/campanha do núcleo sem dados do DDW. Motivo: o sistema já subia de nível por "objetivos/missões" sem defini-los, e as notas de fabricação citavam "Missões" e "Grandes Feitos" sem fonte de materiais.
- **Termo genérico: Aventura.** Um motor, seis peles de facção — Aventureiros *Missão*, Dead Garden *Caçada*, Gravekeeper *Sentença*, Ignoble *Favor*, Cavaleiros *Juramento/Voto*, Nobres *Desígnio*.
- **Grau** (Menor → Épico) mapeia uma faixa sugerida de obstáculo (0/−2 → −16/−20), um **teto de progresso por Marco** (5/4/3/2/1) e **segmentos de Relógio** (4/6/8/10/12). Todos compartilham uma **Barra de progresso** de 10 caixas.
- **Marcos** resolvem com a ação normal (`PA + Habilidade/Talento + Obstáculo`); o progresso = a **escada de resultados** (Ruína 0, Fracasso 0, Complicação 1 … Singular 5) **limitada pelo Grau**. Escolhido em vez de marcar postos fixos para aproveitar a escala de sucesso existente.
- **Relógio** (novo): +1 por Marco resolvido, **+0 se vencido em Competente+** (eficiência), **+1 por rodada/post acima do orçamento de 1 rodada**, +1 extra em Fracasso, +2 em Ruína, +1 quando o adversário avança. Preenchê-lo fecha o prazo. É a válvula de pressão sem dados e o motivo de os posts ainda importarem depois de removido o portão de nível.
- **Concluir** usa a Barra de progresso como probabilidade crua (sem rolagem extra): ≥8 **Conclusão Plena**, 5–7 **Conclusão Parcial** (recompensa −1 passo + custo narrativo), ≤4 **Fracasso**. Terminar com **≥ metade do Relógio vazio** concede o **Bônus de Diligência** (+1 passo de material e/ou um Contato).
- **Abandonar** (largar uma Aventura) custa apenas os **Títulos vinculados àquela Aventura** — deliberadamente simples; retomá-la exige uma Aventura seguinte de Grau maior, e a consequência de lore (reputação, patronos, Fé) fica narrativa.
- **Recompensas** fazem a ponte com a fabricação: nível de material 1→5 por Grau, Títulos a partir de Formidável, equipamento em Extremo/Épico. Compartilhadas entre participantes. Inimigos e masmorras nomeados mantêm o teto de material de "Causalidade dobrada" de `Categorias de Talentos.md`.
- **Progressão reescrita:** o **requisito de posts mínimos foi removido**. Os Níveis 2–8 agora exigem concluir Aventuras de Grau crescente. Cada PJ possui uma **Saga** (Grau Épico) estruturada em **7 Atos = os 7 níveis**; seu Clímax é o Feito Marcante → Convergência.
- **Aventuras compartilhadas:** todos os participantes recebem progresso e recompensas; cada um conta a Aventura para sua Saga se ela for relevante.
- Escolhas estruturais: uma **Saga** pessoal (campanha de vida), um gancho inicial, quatro formas de Aventuras se conectarem (secundária / adiada / cruzada / paralela) e o teste "um Marco precisa ser uma virada".
- **A Saga é opcional:** pode ser definida na criação ou descoberta durante o jogo, e os níveis avançam com ou sem ela. Adquirir uma Saga pode reivindicar retroativamente Aventuras passadas como seus Atos iniciais; na Convergência a Saga antiga se encerra e uma **nova Saga** nasce para a personagem elevada.

## Ações Seguradas Podem Durar Indefinidamente

- **Segurar custa a ação uma única vez.** A ação é gasta para **iniciar** a manutenção; nos turnos seguintes a personagem **mantém todas as suas ações normais** e só o **PA permanece comprometido**. O preço de manter um efeito é fôlego (teto de PA reduzido), não economia de ações. Ação segurada não é "concentração".
- **Não existe teto de duração para uma ação segurada.** O PA permanece comprometido e o teto de regeneração fica reduzido (`máximo − comprometidos`) enquanto ela durar; a persistência entre cenas é narrativa (o Narrador decide), mas o tempo em si não é limitado.
- **Implicação:** todo efeito com duração "ação segurada" é, na prática, um **passivo permanente pelo preço do PA**. Exemplos: resistência elemental fixa com 5 PA presos, postura de reflexão, escudo que se refaz fora de combate, desconto em uma categoria de ação segurada.
- **Consequência para a revisão de efeitos:** ao avaliar um módulo de duração segurada, considerar o cenário de PA preso por várias cenas — o custo é real (teto menor, incluindo cenas de roleplay sem regeneração), mas o efeito também é permanente enquanto durar.
- **Feridas e condições não usam ação segurada.** Efeitos que vivem no corpo do alvo (E22, E23) persistem sem PA preso e não cessam com a queda do autor. Só Maldições propriamente ditas — debuffs mantidos pela concentração do autor — comprometem PA.

## Talentos Compostos: o Custo é a Ação

- **Um efeito não cobra PA por fora quando já se compõe numa ação.** Se o Talento é declarado como parte de uma ação — um debuff, um ataque, uma ação social —, o custo é a **ação em si**: o PA que ela exigiu e o teste que ela precisou vencer.
- **Se o efeito é segurado, o PA comprometido é o da própria ação**, não uma taxa adicional. Provocar alguém exige vencer a Defesa com a ação de debuff: o que fica preso é o PA daquela ação, não "1 ação + 1 PA por fora" (E58).
- **Efeitos que vivem no alvo sem exigir concentração não comprometem PA nenhum.** A Sugestão (E57) e as feridas (E22, E23) foram pagas uma vez, no teste que as plantou.
- **Motivo:** a taxa de ativação duplicada quebrava a leitura do sistema (`PA + Habilidade + Obstáculo = resultado`) e punia duas vezes o mesmo esforço. O custo de um controle é **vencer a Defesa** — e é isso que a ficha já cobra.

## Controle Mental: Catalisador + Selo

- **Controle mental não é efeito solto: é catalisador + selo.** O **catalisador** (nome verdadeiro, sangue, objeto pessoal, olhar, marca desenhada) é a condição sem a qual o Talento não existe: ele **permite tentar** o controle e define o alcance.
- **O catalisador não dá acerto automático.** Aplicar o selo é uma **Maldição como qualquer outra**: 1 ação, N PA comprometidos, jogada de ação (`N PA + Habilidade ou Talento`) contra a **Defesa**. Na falha o selo não se forma e o PA é liberado.
- **O selo usa o chassi de Equipamentos:** nível = **PA comprometido**, durabilidade = **nível × 2**, e cada comando queima carga (2/4/6 para simples/composto/contra o instinto). Isso dá teto ao controlador e saída ao alvo — o controle deixa de ser stun perpétuo.
- **A saída do alvo é Estresse:** marcar uma caixa reduz a durabilidade pelo valor dela, de graça e sem gastar ação. Caixas grandes (Chefe `[2][2][4]`) estilhaçam selos baratos — **Causalidade alta resiste sem cláusula de imunidade**.
- **Sem slot de Consequência:** o selo não é ferida; o preço é a carga e o PA preso. Isso o mantém mais leve que a Maldição clássica (E51).
- **Abuso corrompe o catalisador** — a chave usada como coleira fecha.
- **O selo atravessa a cena, mas decai:** depois da primeira cena ele perde **1 de durabilidade por turno**. O vínculo persiste enquanto o PA continuar preso; o que o desfaz é o tempo, não o fim do combate.
- **O antigo "vínculo permanente" do E90** virou **recompensa de Aventura**, não módulo: servidão duradoura não se compra com 2 PA.

## Autômato — Porte da 1ª Edição

- **Uma fraqueza, não quatro.** A 1ª edição listava núcleo atacável, corpo que não recebe cura, modificação permanente e preconceito. A nota cobra só **Corpo de Empréstimo** (cura não funciona; Reparação sim), porque é a que a mesa paga em toda cena de combate. O núcleo atacável virou ficção alinhada ao **Golpe de Misericórdia** (matar é contra o núcleo); permanência e preconceito ficaram na lore.
- **Sem linhagens.** Legião, encomenda e luto são origens, e não mudam habilidade, pool nem lugar social. A diferença de carcaça é o talento **Segunda Pele**, que se compra; transformá-la em casta travaria o jogador no corpo da criação.
- **Multinucleado virou núcleos de reserva, não troca de build.** Cada núcleo da 1ª edição concedia um conjunto de atributos. Raça não concede Atributo, então os núcleos extras passaram a absorver o dano que iria para as Consequências e a ficar inertes, preservando a ficção ("um núcleo danificado fica inoperante") com preço real: são material raro, precisam ser instalados e voltam por Reparação.
- **A troca de corpo não empresta ficha.** Segunda Pele muda forma, voz e altura, e nada mais: um corpo de cavaleiro não traz Proeza Marcial nem Talentos. Sem isso, a carcaça viraria um pacote de atributos disfarçado.
- **Segunda Pele não é ação segurada.** Não há manutenção a cobrar: a troca é um estado, e Consequências viajam com o núcleo para que um corpo novo não lave ferida. O padrão "segure 1 ação + 2 PA" existe para transformações que precisam ser sustentadas.
- **Palavra de Comando é uma ordem, não um selo.** O construto cumpre uma ação e volta à ordem antiga; o chassi completo de controle (catalisador + durabilidade) fica reservado aos talentos de domínio. Assim o automato comanda a máquina sem ganhar um servo permanente por 2 PA.
- **Último Núcleo pede consentimento do PJ**, como a Mordida Amaldiçoada: morte de jogador não é reescrita sem o jogador decidir.

## Merfolk — Porte da 1ª Edição

- **Quatro castas, não uma raça uniforme.** A 1ª edição já descrevia corpos de peixe, polvo, baleia e monstros marinhos. Na 2ª edição, essa variação muda **habilidade, pool e lugar social**, então virou casta — não aparência: **Cardume** (social e buffs de grupo), **Manto** (furtividade e maldição), **Predadores** (agressividade e ataque) e **Leviatãs** (defesa). O corpo é a casta: o Redemoinho lê a forma e atribui o papel. Cauda, porte e detalhes de espécie ficam na ficção; o entremeio é gancho de lore, não uma quinta casta.
- **Maré Viva é universal; as outras duas habilidades são da casta.** "Mestres da Água" é o núcleo da raça, não o nicho de uma casta, então os três talentos de água (Lança, Vórtice, Maré Perene) são compartilhados. Cada casta tem duas habilidades próprias: Cardume (Instinto de Cardume, Voz das Marés), Manto (Pele Cambiante, Tinta das Profundezas), Predadores (Fúria de Caça, Dentes do Abismo), Leviatãs (Couraça de Mar, Maré de Fundo).
- **O pool é 15 talentos: 3 compartilhados + 3 por casta.** Cada personagem vê **6** (os 3 de água + os 3 da casta) e escolhe **3**. O núcleo de água garante que todo merfolk seja um mestre da água; as escolhas de casta definem o papel. É um pool menor que o do Vampiro de propósito: seis opções por casta já dão vinte combinações de trio, e os 15 talentos cabem na mesa sem virar catálogo.
- **O corpo deixou de ser habilidade.** Respiração aquática, pressão, frio e natação básica são ficção gratuita; a antiga habilidade **Corpo de Sal** saiu. Os talentos de corpo — **Nado Relâmpago** (Predadores), **Couraça de Escamas** e **Peso da Baleia** (Leviatãs), **Mandíbula do Abismo** (Predadores) — são os que fazem o corpo importar, e cada um pertence à casta que o usa.
- **A Fala das Profundezas foi cortada.** Todo merfolk entende e é entendido pelas criaturas do mar (ficção, sem jogada), mas um talento que só estendia o alcance de uma fala gratuita era uma escolha fraca. O Cardume fica com **Canto** e **Grito**, que dão à voz um efeito social e um ataque; o Manto cobre a furtividade e a maldição; a fala comum continua na ficção.
- **Pele de Sal continua uma só fraqueza.** A 1ª edição listava clima seco, desconfiança social e gelo. A desconfiança ficou na lore (a lei da dívida do Redemoinho); o gelo virou contra dos talentos de água; o clima seco virou **Pele de Sal** — em cena seca, a menor caixa de Estresse marcada (duas em calor extremo), que Descanso Curto não apaga. Motivo: cobra toda cena seca sem repetir a regeneração reduzida do Slime nem o Sol do Vampiro, e a molha custa **1 ação**.
- **Os talentos de casta reaproveitam chassis existentes.** Lança e Mandíbula no **E80** (arma etérea), Vórtice no **E51** (imobilizar), Maré Perene e Nuvem de Tinta no **E55** (área), Nado no **E68** (mobilidade), Canto no **E53** (aura), Chamado no **E67** (bolsa de PA), Tinta Amarga no **E22** (dano recorrente). **Pele de Manto**, **Frenesi de Caça**, **Maré de Proteção** e **Peso da Baleia** não têm chassi no banco e ficam só na nota; o **Grito** é um ataque natural à distância (o E24 foi descartado) e a **Couraça** é uma regra de equipamento.
- **Nenhum talento de casta é exclusivo por acidente.** O pool é filtrado na tabela e no card; se uma habilidade é de casta, o talento também é. O jogador escolhe a casta na criação e já sabe quais seis talentos pode ver.
- **Porte é narrativo.** Cardumes vão de uma mão a um banco de praça; Mantos se esticam mais que a altura de um homem; Predadores chegam ao porte de um cavalo; Leviatãs, ao de um gigante. Não há mecânica de tamanho: um PJ de 5 m exigiria um segundo chassi de combate, e os números da raça estão na água, na voz e no corpo da casta.
- **Avianos, gnomos do mar e família Navis ficam como lore.** Não têm statblock; dão à raça lugar no mundo.

## Kitsune — Porte da 1ª Edição

- **Uma fraqueza: o Hoshi no Tama.** A 1ª edição listava o Midargo (cristal que revela a forma), o preço de mercado e o preconceito. A nota cobra só a **esfera da alma**, que vem da mitologia e foi escolhida na revisão: é a única que morde em combate (pode ser tomada por uma ação que vença a Defesa, ou arrancada de quem caiu) e em cena social (um lorde guarda a esfera numa caixa como garantia). Midargo e o mercado ficaram fora da nota para não criar uma segunda fraqueza sem regra; a caça a kitsune continua na lore. Separada, a esfera trava a **Metamorfose** além dos talentos raciais, para que a forma de raposa seja um estado real e não uma sugestão; quem a segura pode usar as Habilidades e Talentos da Kitsune roubada. Destruída, a Kitsune é rebaixada à forma de espírito, sem interação física com o mundo mortal, e só uma aventura dedicada a reconstruir a esfera a devolve ao corpo.
- **Sem linhagens.** A 1ª edição não tem castas: cauda não é sangue. A cauda deixou de ser espelho de Nível e virou **biografia**: uma a cada cem anos de vida, nona prata ou ouro, sem bônus mecânico. Criar coluna por cauda seria transformar idade em casta de poder; a nota trata o número como história da personagem.
- **Três habilidades.** Ligação Espiritual, Metamorfose e Fogo Fátuo. Viagem continua sendo **aplicação** e virou o talento **Passo Entre Mundos**, um teleporte pelo mundo espiritual; o ataque espiritual corpo a corpo virou **Golpe de Espírito**.
- **Transformação natural é habilidade, não talento.** Trocar entre as três formas naturais (raposa, pessoa, híbrida) é o núcleo da raça: basta segurar **1 ação** com **Metamorfose**, sem talento. O antigo **Peles da Raposa** foi descartado e substituído por **Forma Ilusória**, que compra a aparência de qualquer criatura ou objeto — só aparência, sem sentidos, defesas, voo, armas ou qualquer status da forma imitada, e com tamanho limitado pelo Nível do talento. Sem status extra, a forma não vira pacote de atributos nem imunidade gratuita; a forma sem corpo (poça, chama, vento) ficou de fora.
- **Oito talentos com sabor de mitologia.** Mantidos **Golpe de Espírito**, **Voz dos Espíritos** e **Passo Entre Mundos**. Entraram **Forma Ilusória** (aparência de criatura ou objeto, sem status, tamanho por Nível), **Kitsunetsuki** (posse como selo de Controle com catalisador alvo desacordado; o corpo espiritualizado entra no alvo, usa as Habilidades conhecidas dele e não escala por Nível), **Sonho Vulpino** (entrar no sonho de quem dorme ao toque; Nv 0–1 extrai informações, Nv 3 vira uma nova cena, Nv 5 leva outros junto), **Kitsunebi** (ilusão de fogo-fátuo, antiga Miragem; a dificuldade para superá-la é o PA comprometido, em combate é jogada de ataque contra a Defesa, e a área segue a escala de Produção/Área por Nível) e **Palavra da Raposa** (pacto voluntário com Consequência Média na primeira quebra). Foram descartados **Kimono de Aço** (transmutação de item fora do centro mitológico), **Olhos de Espírito** (sobrepunha Voz dos Espíritos), **Selo da Cauda** (controle de espírito que ocupava o mesmo nicho do olhar do Vampiro; a posse cobre o controle kitsune sem repetir selo) e **Fogo que Desvia** (chama que só o alvo vê; virou uma versão pior de Kitsunebi e foi cortado).
- **Passo Entre Mundos é teleporte pelo mundo espiritual.** Em vez de escada própria por Nível, usa o chassi de **Teleporte** de [[Aprofundando Talentos]]: Obstáculo pela distância (de Curto −2 a Entre planos −18), Complicação joga o destino para um lugar aleatório da mesma escala e passageiros custam **+1 PA cada** ou **8 PA** por portal de grupo; o salto não consome ação de combate.
- **Golpe de Espírito é físico e espiritual ao mesmo tempo.** Os golpes físicos da Kitsune também são espirituais, e os espirituais também são físicos, então atingem o intangível sem escolher tipo de dano. Em troca, o efeito é fixo e brando: reduz em **1** a Guarda sustentada por proteção física (armadura, escudo, pele de pedra, carapaça), sem escada de Nível; a Guarda por PA e a Causalidade continuam inteiras.
- **A esfera não é equipamento.** Não tem durabilidade e um golpe perdido não a quebra: destruí-la exige ação deliberada contra quem está indefeso, na mesma lógica do Golpe de Misericórdia. Se tivesse durabilidade, qualquer ataque inimigo viraria uma tentativa de matar a alma por 2 PA.

## Oni — Porte da 1ª Edição

- **Uma fraqueza: os chifres.** A 1ª edição listava chifres, glutonaria e preconceito. A nota cobra só **Chifres Preciosos**, porque é a que a mesa usa em combate (agarrar um chifre impõe −2; quebrá-lo exige um alvo agarrado, imobilizado ou nocauteado) e a que explica por que um Oni protege a cabeça. A fome vira o custo do **Banquete**; o preconceito fica na lore.
- **Três habilidades, três eixos do corpo.** **Força Desmedida** (o que o corpo ergue), **Corpo Inabalável** (o que o corpo recusa) e **Carne que Volta** (o que o corpo refaz). A 1ª edição tinha seis aspectos; juntá-los em três evita que cada talento precise de uma habilidade própria e mantém o pool em oito.
- **Sem linhagens.** Cor de pele, cauda e longevidade são ficção; não mudam habilidade, pool nem lugar social. A cauda virou talento (**Cauda Preênsil**) porque nem todo Oni nasce com uma, e quem quer a terceira mão paga por ela.
- **Imunidade em um só talento.** Veneno, ácido e fogo são a mesma ficção de "corpo de fornalha" e a mesma escada de origem (mundana/alquímica → mágica → divina). Separar em três talentos gastaria o pool com a mesma promessa.
- **Morre de Pé usa o chassi de espaço extra, com um degrau a mais.** O espaço aceita Leve no Nv 0–2, Média no 3–4 e Grave no 5; o custo é que ele conta para a lotação e segue a recuperação normal daquela gravidade. É a tradução de "vive até 30% dos PVs negativos" sem criar uma segunda barra de vida.
- **Carne que Volta não fecha Consequência.** A regeneração desmarca Estresse; ferimento continua sendo ferimento. Isso preserva o gate da Cura e deixa **Banquete** com o papel de recuperar o que a regeneração não alcança.
- **Banquete compra a exceção de cura com tempo e carne.** Curar uma Grave é coisa de aventura dedicada; o Oni faz isso com uma cena inteira e o dobro de comida. O preço narrativo é o recurso que o Narrador pode negar.
- **Chifres de Guerra reusa o chassi de perfurar Guarda com categoria fixa.** A categoria é **equipamento** (armadura/escudo), não uma escolha na criação; a penetração sobe −1/−2/ignora. O contra é o próprio chifre: quebrado, o talento desliga.

## Umamimi — Porte da 1ª Edição

- **Uma fraqueza: Comer por Impulso.** A 1ª edição listava comer por impulso e antipatia por sons estranhos. A nota cobra só a **comida**, porque é a que custa uma ação nas cenas em que a comida aparece e a que dá sentido à reserva de viagem. A antipatia por sons virou o **contra** de **Ouvido de Radar**: som alto ou desafinado causa 1 Estresse e desliga o bônus por um turno, sem virar uma segunda fraqueza racial.
- **Seis aspectos viraram três habilidades e dois talentos.** **Passo de Corrida** junta Atletas Natas e Cruzador de Continentes (velocidade, fôlego, iniciativa); **Casco de Guerra** fica com os chutes; **Ouvido de Palco** junta as orelhas móveis e a performance musical. Transformação e reserva de comida são **aplicações**, não capacidades que toda Umamimi usa em cena, então viraram os talentos **Três Corpos** e **Fôlego de Continente**.
- **A transformação é talento, não brinde.** O padrão é a garota com orelhas e cauda; a forma centaura e a forma de égua são o talento **Três Corpos**. Isso segue a regra "a forma é identidade" e o brief de que a raça é menos centauro e mais ídolo de pista. O **Nv 0** é disfarce; os níveis escalam **o que a forma carrega**, não uma regra nova.
- **A cultura da Grande Corrida é lore; os talentos de palco são a mecânica.** **Palco de Mu** reusa o chassi de aura (E53) com a moeda de **Canto de Maré**: Obstáculo −2 fixo para atacar o autor e +Nível social, com o nível escalando a plateia. O filtro é **Causalidade não maior**, e não "menor": a personagem nasce com Causalidade 0, e uma aura que só alcançasse Causalidade negativa seria letra morta. **Canção de Vitória** reusa o chassi de bolsa de PA (E67) para ações físicas. A fama, o preconceito e a carreira de ídolo ficam na ficção.
- **Sem linhagens.** Orelhas, cauda e formas são ficção; a forma de corrida é um talento, não uma casta. Criar coluna por forma transformaria o pool em três raças.
- **Chassis reaproveitados.** **Coice de Aço** é variante de E29 (perfurar Guarda, categoria fixa **equipamento**); **Galope Atropelador** é variante de E51 (controle com −2 fixo e saída por Estresse); **Fôlego de Continente** é variante de E02 (reserva de PA limitada a movimento e resistência, cheia ao comer); **Três Corpos** é variante de E78 (formas fixas, sem copiar ficha); **Ouvido de Radar** é variante de E46 (foco de 180° e alcance por Nível). **Linha de Chegada** não tem chassi — E94 foi descartado — e fica só na nota.

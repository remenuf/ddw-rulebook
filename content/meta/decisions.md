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

## Talentos Raciais de Vampiro

> [!info] Convenções
> A régua usada aqui está escrita em [[Criando Raças]] — anatomia da nota, o que a raça concede e como escrever a escada de potência.

- O pool nasce das **vantagens da 1ª edição** usadas como **tema**, não como lista 1:1. São **16 talentos**, um por efeito — sentidos que a 1ª edição repetia como vantagens separadas (visão noturna, aguçada, ecolocalização, fluxo sanguíneo) viraram **talentos distintos**, porque cada um é um efeito diferente.
- **Um talento, um efeito.** O nível só escala **potência** — alcance, duração, peso, quantidade, bônus. Nenhum nível pode introduzir uma regra nova: se um degrau precisaria de mecânica própria, aquilo é outro talento. Foi por isso que o *Frenesi* perdeu as camadas de resistência/perfurar Guarda e o *Regeneração* perdeu o transe (que virou *Torpor*).
- **Nem todo talento tem escada.** Quando o efeito é binário, o degrau é decorativo. *Visão Noturna* virou **flat** e ganhou sua faceta defensiva: resistência a Maldições que cegam (Defesa +2). A escada antiga ("vultos → detalhes") foi cortada porque não mudava nenhuma jogada.
- **Sem contra disfarçado de talento.** A Ecolocalização perdeu o "Lycans ouvem e rastreiam você": um talento de percepção não pode entregar, embutido, uma forma de te encontrarem. O contra fica só no que bloqueia o sentido (som absorvido, Silêncio), não em virar farol.
- **Dois sentidos, dois eixos.** A Ecolocalização mapeia **geometria** (sólidos, vazios, corredores) e é bloqueada por som absorvido. A Visão de Fluxo enxerga **vida** através da matéria e só é bloqueada por chumbo, ouro e água corrente. A primeira navega o espaço; a segunda caça corpos — nenhuma das duas substitui a outra, e a Fluxo deixou de ser uma versão pior da Eco: a penetração de matéria saiu da escada e virou regra fixa, restando ao nível só o alcance.
- **Sangue Eterno é imunidade de verdade.** Exceção racial declarada ao desenho do [[E104 - Imunidade Restrita|E104]], que usa Defesa +Nível contra fontes sobrenaturais: aqui o efeito simplesmente **não acontece**, sem jogada — inclusive o **dano** cuja fonte é a categoria imunizada (veneno, contágio, definhamento). Dano de outra origem continua normal. A escada é por **origem da fonte** (mundana/alquímica → mágica → divina), nunca por "maldição": maldição é formato de debuff, e o que decide é de onde ela vem. Como o talento é inato, não existe "efeito ativo antes da imunidade" — o corpo sempre foi assim.
- **Sede Vital é lifesteal, não Cura.** A cura vem do **dano causado** por um acerto com presas, garras ou arma de sangue — não do PA gasto nem de um Obstáculo. Isso resolve o defeito da versão anterior (era uma Cura pior, com etapas extras) e mantém o preço: arma natural gasta **PA** em vez de durabilidade de equipamento, o alvo precisa ser **vivo** (undead e construtos são contra embutido), e a regeneração cai **1** no turno seguinte. Consequências nunca fecham, então o vampiro adia o Nocaute, não o cancela.
- **Telecinese virou dois talentos.** A força que **fere** e a força que **prende** são efeitos diferentes: forjar armas (**Ofensiva** → variante de [[E80 - Arma Etérea|E80]]) e imobilizar (**Restritiva** → variante de [[E51 - Imobilizar|E51]]). As duas compartilham a **manipulação simples** de objetos e **nenhuma usa número de peso**: a escala é narrativa (o que uma pessoa ergue / o que uma equipe ou carroça move / o que só uma máquina de guerra move). A Ofensiva segue a Hemocinese: no **Nv 0** só move objetos simples, e a arma começa no **Nv 1**, escalando o **alcance** (Curto → Médio → Longo); a Restritiva escala **o que você afeta** (objetos → seres → incorpóreos) e o **alcance**, com a penalidade fixa em **−2** — simétrica aos talentos que dão **+2 de Defesa**, e escalar a penalidade por Nível virava stun — e a saída custando **1 caixa de Estresse** (ação livre), não 1 ação. A **Hemocinese** ganhou o mesmo eixo de alcance, com a arma de sangue podendo ser uma lâmina ou um golpe sem forma — um ataque com o sangue em si, à distância do nível. O antigo arremesso de projéteis volta como **alcance**, não como ataque separado: é a mesma arma, só que longe. Uma arma que também prendesse o alvo no mesmo nível seria dois efeitos no mesmo talento.
- **Forma Alada é transformação, não escada.** O talento troca o corpo — **morcego** ou **asas coriáceas** — e o voo vale o mesmo em qualquer Nível, com a distância deixada para a ficção (sem metros, sem tabela): voar mais longe não é degrau de identidade. Os contras de **armadura pesada** e **vento forte** saíram (o que limita é a cena, não uma regra extra), e a imunidade a corpo a corpo de quem não alcança continua porque ela é a ficção do voo, não um número. O **morcego** descreve o que perde (manipular); a entrada **asas coriáceas** fica de propósito **sem descrição** — é só “asas”, e não se preenche.
- **Módulo não é segunda regra do talento.** A biblioteca serve para **criar** Talento; a nota da raça é a regra publicada. Eu abri IDs para ajustes de chassi que já existiam — E102 (gêmeo do [[E80 - Arma Etérea|E80]]) e E107 (gêmeo do [[E51 - Imobilizar|E51]]). Correção aplicada: os dois viraram seções **Variantes** dentro do pai, e os IDs voltaram a **Fundido** no índice. [[E103 - Visão Trans-material|E103]], [[E104 - Imunidade Restrita|E104]] e [[E105 - Cura por Consumo|E105]] ficaram: cobrem lacunas reais (trans-material, imunidade, lifesteal). [[E106 - Herança|E106]] também ficou — não é cópia: é meta-regra de identidade, família diferente.
- **Ação segurada não cobra manutenção.** Manter uma ação segurada **não** exige reinvestir PA nem gasta ação — o preço é só o custo inicial, e o efeito dura enquanto você segurar (`Iniciando Ações`). "+1 PA por turno" e "turnos máximos por Nível" são a mesma violação: transformam duração em aluguel.
- **Frenesi de Sangue é o [[E01 - Conversão de Estresse em PA|E01]], não uma versão melhor.** **1 caixa de Estresse → +2 PA**, em qualquer Nível. A escada +1…+5 foi removida: o [[E01 - Conversão de Estresse em PA|E01]] já decidiu que a conversão **não escala por Nível**, e um talento racial não pode vender mais PA pela mesma caixa. O que o frenesi compra com o preço é o **uso**: o PA só paga ações violentas. A caixa marcada fica **travada até o fim da cena**: sem isso, o [[E105 - Cura por Consumo|Sede Vital]] **desmarcaria** a caixa e o Frenesi viraria **+2 PA por turno de graça** — a conta não é o tamanho do dano, é que qualquer acerto já basta para **desmarcar** um `[1]`.
- **Banho de Sangue é a única exceção à trava.** Morte **por sua mão** **destrava e desmarca** a caixa do frenesi na hora, e ela volta a absorver dano no mesmo turno. Uma caixa por morte, plano em qualquer Nível: o gatilho custa uma vida, então não reabre o reembolso barato que a trava barrou (qualquer acerto). Se parecer forte em ondas de capangas, o dial é exigir alvo de Elite+ ou destravar só no fim do turno — nunca subir o PA.
- **Regeneração vampírica vale 2 caixas, não 1.** O [[E70 - Regeneração Passiva|E70]] é flat em **1 caixa** porque existe para furar o gate do descanso com o mínimo. A versão racial é uma **variante declarada** de **2 caixas** (as de menor valor): 1 caixa é 1/6 do pool e some no atrito de uma sequência de três cenas; 2 caixas são 3/6 — metade do pool, o tamanho de um acerto típico — e ainda ficam abaixo do Descanso Curto, que limpa tudo. 3 caixas igualariam o descanso e apagariam a atrição. A regeneração é **incondicional**: funciona sob dano contínuo e **desperta de Nocaute** na troca de cena — e aí vale a regra geral do Nocaute (*ao despertar, todo o Estresse é limpo; as Consequências ficam*). O vampiro levanta, mas com todos os slots de Consequência ocupados: está de pé e a um golpe de cair de novo.
- **Torpor cobra tempo, não uma cena.** Uma cena inteira de inação é punição de mesa, não de ficção — em play-by-post são quatro ou cinco posts sem jogar. A versão racial é uma **variante** do [[E92 - Descanso Acelerado|E92]] que consome a **passagem de tempo entre cenas**, num lugar tranquilo: o personagem sai da história, o mundo segue, e o jogador não perde cena. Como o preço caiu, a potência também: **1 Grave fixa**, sem escada — curar todas as Graves de graça entre cenas quebraria o gate do Combate. Duas diferenças em relação ao módulo genérico: o vampiro **repõe membro perdido** (é regeneração, não convalescença) e **não paga Estresse** por ser acordado antes da hora — o custo de ser perturbado já é perder a cura.
- **A regra mora no talento.** As notas de `meta/efeitos/` são **chassi interno** e não são publicadas: a nota de raça precisa escrever a mecânica completa (custo, jogada, alvo, duração, limites) para o jogador usar o talento sem consultar o banco. As referências de módulo ficam aqui, não no texto público.
- **Nível = Habilidade Base**, e habilidade racial começa em **+0**: todo talento racial nasce em **Nível 0** e cresce com o investimento na habilidade da casta. Raça é *identidade*, não pacote de poder.
- O pool é **filtrado por casta**: Old Blood tem as duas Telecineses e Visão de Fluxo; Half-Blood não bebe sangue (1ª ed.) e por isso fica fora de Sede Vital, ganhando Regeneração, Torpor e Herança no lugar.
- **Chassi de cada talento:** Visão Noturna → [[E41 - Visão no Escuro - Ecolocalização|E41]] (sem escada: virou resistência flat a Maldições de visão, Defesa +2) · Ecolocalização → E41 (canal audição) · Visão de Fluxo → [[E103 - Visão Trans-material|E103]] · Sangue Eterno → [[E104 - Imunidade Restrita|E104]] · Sede Vital → [[E105 - Cura por Consumo|E105]] (lifesteal por dano) · Hemocinese → [[E80 - Arma Etérea|E80]] · Telecinese Ofensiva → [[E80 - Arma Etérea|E80]] (variante de força) · Telecinese Restritiva → [[E51 - Imobilizar|E51]] (variante de aperto fixo) · Forma Alada → [[E39 - Voo|E39]] · Corpo de Névoa → [[E35 - Fase|E35]] · Domínio do Olhar → Selos de Controle · Frenesi → [[E01 - Conversão de Estresse em PA|E01]] · Regeneração → [[E70 - Regeneração Passiva|E70]] (variante de 2 caixas) · Torpor → [[E92 - Descanso Acelerado|E92]] (variante de passagem de tempo) · Herança → [[E106 - Herança|E106]].
- **Herança é a exceção declarada** ao veto de cópia racial, como o [[E92 - Descanso Acelerado|E92]] é ao gate de descanso: ela não copia o talento alheio, ela **é** o corpo. Puxa **um** talento de outra **raça humanoide** — nunca de outra linhagem vampírica: o Half-Blood já tem o pool vampírico inteiro, e a herança é o que vem da segunda origem. A escolha é **casada**: o talento precisa ter como Habilidades Base a **habilidade da segunda origem**, e cresce no nível dela — é o que resolve a escala sem inventar uma segunda escada. Corpo humanoide só: merfolk e dragão ficam fora.

## Talentos Raciais de Slime

> [!info] Convenções
> A régua usada aqui está escrita em [[Criando Raças]] — anatomia da nota, o que a raça concede e como escrever a escada de potência.

- O pool nasce dos **Aspectos Naturais da 1ª edição** usados como **tema**, não como lista 1:1. São **oito talentos**, um por efeito, distribuídos entre três habilidades raciais: **Corpo Amorfo** (forma e coesão), **Núcleo Ácido** (ácido e toxinas) e **Massa Devoradora** (engolir, assimilar e dividir). Slime não tem castas: todo slime tem as três habilidades e escolhe três talentos do pool inteiro.
- **Dificuldade escolhida: clima, não preconceito.** O preconceito da 1ª edição virou ficção (o mundo espera que todo slime seja irracional); a desvantagem mecânica é o **Fora d'Água**, porque o corpo líquido depende de umidade. Em ambiente **seco**, a regeneração de PA cai 1 por turno; em ambiente **congelante**, há **−2 em ações físicas**. Água e calor suspendem o efeito por uma cena, então a fraqueza cobra posicionamento, não uma cena inteira de inação.
- **Corpo Fluido é o [[E35 - Fase|E35]], mas a versão racial é deliberadamente mais forte.** O chassi comum da Fase não permite atacar nem usar equipamento; o slime **pode atacar, falar e usar equipamento** na forma, com a própria massa ou ácido. A aderência é instável: contra ações de desarmar, a **Defesa** sofre **−2**. A troca continua no custo (1 ação + 2 PA comprometidos) e nos contras do chassi: **energia, magia e espírito** sempre atingem, e **fogo ou frio extremo** rompem a forma. O talento é **binário**: Nv 0 é piso narrativo (escorre por frestas, mas ainda leva golpe físico); do Nv 1 em diante, a forma é completa. Não há escada de duração — a ação segurada já é a duração. **Motivo:** a imunidade física não é invulnerabilidade em Erwood; magia, energia e ataques elementais continuam valendo, e a raça precisa de uma vantagem concreta para justificar a escolha.
- **Ácido Corrosivo é o [[E22 - Dano Recorrente|E22]], não um ataque imediato.** O acerto instala a queimadura; o alvo marca 1 caixa por turno até **Nível caixas** ou purificação. O eixo de nível é o **teto** e o **alcance** (Toque → Curto → Médio → Longo), não o dano por turno. Cura limpa caixas, mas não fecha a ferida; um alvo por vez.
- **Dissolver Armadura é o [[E29 - Perfurar Guarda|E29]] com a categoria "equipamento".** O talento é pré-montado e não pede escolha na criação: reduz a Guarda sustentada por **armadura, escudo ou outro equipamento**. Nv 5 ignora essa Guarda. **Itens mágicos** de nível superior ao Talento não são corroídos. A Causalidade fica de fora porque é outra camada de defesa.
- **Engolfar é o [[E51 - Imobilizar|E51]] com aperto de gosma.** Penalidade **fixa em −2** (escalar por Nível virava stun), saída por **1 caixa de Estresse** (ação livre), e o nível escala **o que engolfa** (objetos → humano → cavalo → gigante) e o **alcance** (Toque → Curto → Médio). O engolfamento cai se o slime sofrer dano, soltar a ação, for nocauteado ou for purificado; fogo e frio extremo também forçam a soltura.
- **Engolfar abre o Ácido Corrosivo.** Alvo engolfado não pode evitar o ácido: o **Ácido Corrosivo** acerta sem teste de ataque. O custo continua sendo a ação e o PA do ácido, e o alvo ainda pode sair do engolfamento com **1 caixa de Estresse** ou se **purificar**. A ficção é contato direto, não acerto garantido de graça.
- **Devorar é o [[E105 - Cura por Consumo|E105]] com pré-condição.** A cura vem do **dano causado** e só vale contra alvo **engolfado, agarrado ou imobilizado**; é o combo com Engolfar, não um lifesteal genérico. Só Estresse, nunca Consequências; só criatura viva; só com a própria massa. O custo de −1 na regeneração do turno seguinte continua.
- **Pele Roubada é o [[E78 - Roubo de Forma|E78]] com pré-condição de devoração.** O disfarce vem completo (aparência, voz, cheiro) e dá **+Nível** social, mas não copia Habilidades, Talentos nem Causalidade. O Nv 5 troca o polimorfismo do módulo por **porte**: a forma copiada pode chegar ao tamanho de um gigante, sem copiar traços biológicos. Fora de combate, devorar um corpo é tempo, não uma rolagem; em combate, exige Devorar.
- **Replicação é o [[E74 - Sombra - Reflexo Autônomo|E74]] com corpos de gelatina.** Cada clone tem **durabilidade 1** e nenhum turno próprio: cada ação dele é a ação do original, e ele usa as Habilidades e Talentos do original, inclusive Replicação. O teto é **Nível clones** (1 a 5), 1 PA comprometido cada. Um ataque em área atinge todos os clones na área e o original. Quando um clone se desfaz, o PA reservado dele é liberado, mesmo que a ação continue segurada para manter outros clones, e o original não marca Estresse. **Motivo:** o clone é um ponto de origem, não um ator extra; a ação continua sendo uma só. O bloqueio especial saiu porque era um segundo efeito; se um clone for atacado, ele simplesmente morre como qualquer corpo de durabilidade 1.
- **Estômago Químico é uma variante estreita do [[E104 - Imunidade Restrita|E104]].** Cobre **veneno e doença**, não sono, fome ou definhamento; a escada é por **origem da fonte** (mundana/alquímica → mágica → divina), e dano de outra origem continua normal. O slime guarda a toxina na massa, mas isso é ficção, não uma segunda arma.
- **Chassi de cada talento:** Corpo Fluido → [[E35 - Fase|E35]] · Ácido Corrosivo → [[E22 - Dano Recorrente|E22]] · Dissolver Armadura → [[E29 - Perfurar Guarda|E29]] · Engolfar → [[E51 - Imobilizar|E51]] · Devorar → [[E105 - Cura por Consumo|E105]] · Pele Roubada → [[E78 - Roubo de Forma|E78]] · Replicação → [[E74 - Sombra - Reflexo Autônomo|E74]] · Estômago Químico → [[E104 - Imunidade Restrita|E104]].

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

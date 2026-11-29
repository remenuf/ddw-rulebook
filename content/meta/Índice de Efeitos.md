---
title: Índice de Efeitos
aliases:
  - Banco de Efeitos
  - Biblioteca de Efeitos
  - Efeitos
type: índice
status: ativo
tags:
  - ddw
  - efeitos
  - índice
---

# Índice de Efeitos

> [!info] Como usar
> Catálogo dos **módulos de efeito** que servem de referência para criar Talentos. Cada efeito ganha uma nota própria em `meta/efeitos/`; enquanto a nota não existe, o status é **Pendente** e a coluna **Nota** fica com "—"; as notas já escritas aparecem com status **Ativo** e link na coluna **Nota**; efeitos removidos na revisão aparecem como **Descartado**.
>
> A lista abaixo é o retrato atual da biblioteca: efeitos podem ser removidos na revisão e novos podem ser acrescentados depois. O número de módulos não é fixo.

## Convenções

- Uma nota por efeito, em `meta/efeitos/`, nomeada `<ID> - <Nome do Efeito>.md` (ex.: `E01 - Conversão de Estresse em PA.md`).
- Nomes com `/` trocam a barra por `-` no arquivo (ex.: `E79 - Montaria-Construto de Transporte.md`), porque `/` não é válido em nome de arquivo.
- O **ID** (`E01`, `E02`…) é fixo, nunca é reutilizado e é a chave de referência em Talentos, Aventuras e no catálogo CSV. Um efeito novo recebe o próximo número livre.
- A nota descreve o efeito **final**, já com os ajustes aprovados na revisão — não o texto bruto do catálogo.
- Notas de Talento apontam para o módulo com `[[E01 - Conversão de Estresse em PA|E01]]`, não repetem a mecânica. A exceção é a **nota de raça**: ela é a regra publicada e escreve a mecânica por extenso, porque o jogador não lê `meta/`.
- Dentro de tabelas, o pipe do alias precisa ser escapado: `[[E01 - Conversão de Estresse em PA\|E01]]`. Sem a barra invertida, o Markdown lê o pipe como separador e abre uma coluna a mais.
- O catálogo de origem é `meta/banco-de-efeitos-talentos.csv`; este índice é a porta de entrada da biblioteca.
- **Descartado** é definitivo: o efeito foi removido na revisão e não ganha nota. O ID continua reservado e nunca é reutilizado.
- **Fundido** aponta para o módulo que absorveu o efeito: o ID continua reservado, e a mecânica vive na nota indicada.
- **Módulo é receita, não cópia do talento.** A nota de efeito descreve a **família**: o que o chassi entrega, o que varia por nível, o que countera. A regra publicada de um talento racial vive **só** na nota da raça — repetir o texto nos dois lugares cria duas regras que divergem na primeira revisão.
- **Ajuste pontual é variante, não ID novo.** Mudar penalidade, saída ou acrescentar um eixo de alcance a um chassi que já existe vira uma seção **Variantes** dentro do módulo pai. ID novo só quando o efeito muda de **família** (lifesteal não é Cura; ver através de matéria não é visão no escuro).

## Modelo de nota

```md
---
title: E01 - Nome do Efeito
aliases:
  - E01
type: efeito
status: ativo
tags:
  - ddw
  - efeito
---

# E01 — Nome do Efeito

| Campo | Valor |
| --- | --- |
| Família | ... |
| Tipo | ... |
| Gatilho | ... |
| Alvo / Escala | ... |
| Custo base | ... |
| Duração | ... |
| Categorias | ... |

## Mecânica

...

## Variáveis de nível

...

## Variantes

...

## Sinergias e conflitos

...

## Exemplo de talento

...

## Notas relacionadas

- [[Índice de Efeitos]]
```

## Como manter a biblioteca

1. **Procure o chassi antes de abrir ID.** Confira a família no índice e o que já existe em `meta/efeitos/`. Se um módulo entrega o mesmo **tipo** de efeito, você tem um chassi — não um efeito novo.
2. **Decida pela família.** Mesmo chassi com um ajuste (penalidade, saída, eixo de alcance, material) → **Variante**. ID novo só quando o efeito muda de família.
3. **Escreva a variante como delta.** Seção `## Variantes` no módulo pai, com `**Nome da variante (Talento).**` e só o que muda. Custo, duração e sinergias que continuam iguais **não se repetem**.
4. **Ao fundir, feche o ciclo:**
   - mover o delta para `## Variantes` do pai;
   - apagar a nota filha;
   - no índice, marcar **Fundido** com link do pai;
   - atualizar `decisions.md` (bullet do talento + lista de chassis);
   - `grep` pelo ID antigo para pegar links órfãos;
   - marcar o item no `TODO.md` se a fusão nasceu de uma tarefa.
5. **Nunca reutilize ID.** `Fundido` e `Descartado` reservam o número para sempre.
6. **Fonte única.** A nota da raça escreve a regra por extenso (o jogador não lê `meta/`); o módulo guarda o chassi. Mudou a regra? Muda na raça, e o módulo registra só o delta.

> [!example] Teste
> Se o módulo só descreve **um** talento específico, ele não é módulo: é cópia. Vire variante.

## Efeitos

### Economia de Ação

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E01 | Conversão de Estresse em PA | Ativo | [[E01 - Conversão de Estresse em PA\|E01]] |
| E02 | Banco de PA | Ativo | [[E02 - Banco de PA\|E02]] |
| E03 | Empréstimo de PA | Ativo | [[E03 - Empréstimo de PA\|E03]] |
| E04 | Ação Extra | Ativo | [[E04 - Ação Extra\|E04]] |
| E05 | Concessão de Ação | Ativo | [[E05 - Concessão de Ação\|E05]] |
| E06 | Desconto em Ação Segurada | Ativo | [[E06 - Desconto em Ação Segurada\|E06]] |
| E07 | PA ao Causar Dano | Ativo | [[E07 - PA ao Causar Dano\|E07]] |
| E08 | PA ao Sofrer Dano | Ativo | [[E08 - PA ao Sofrer Dano\|E08]] |
| E09 | Isenção de Estresse | Ativo | [[E09 - Isenção de Estresse\|E09]] |
| E10 | Teto de PA Ampliado | Ativo | [[E10 - Teto de PA Ampliado\|E10]] |
| E101 | Regeneração Ampliada | Descartado | — |

### Defesa e Sobrevivência

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E11 | Escudo de Durabilidade Pessoal | Ativo | [[E11 - Escudo de Durabilidade Pessoal\|E11]] |
| E12 | Guarda sem PA | Descartado | — |
| E13 | Resistência Elemental Adaptativa | Ativo | [[E13 - Resistência Elemental Adaptativa\|E13]] |
| E14 | Espaço Extra de Consequência | Ativo | [[E14 - Espaço Extra de Consequência\|E14]] |
| E15 | Conversão de Consequência em Estresse | Ativo | [[E15 - Conversão de Consequência em Estresse\|E15]] |
| E16 | Lotação Adiada | Ativo | [[E16 - Lotação Adiada\|E16]] |
| E17 | Retaliação ao Bloquear | Ativo | [[E17 - Retaliação ao Bloquear\|E17]] |
| E18 | Reflexão de Ataque | Ativo | [[E18 - Reflexão de Ataque\|E18]] |
| E19 | Divisão de Dano | Ativo | [[E19 - Divisão de Dano\|E19]] |
| E20 | Filactério | Ativo | [[E20 - Filactério\|E20]] |
| E104 | Imunidade Restrita | Ativo | [[E104 - Imunidade Restrita\|E104]] |

### Dano e Ofensa

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E21 | Dano Seletivo | Ativo | [[E21 - Dano Seletivo\|E21]] |
| E22 | Dano Recorrente (Veneno/DoT) | Ativo | [[E22 - Dano Recorrente\|E22]] |
| E23 | Ferida que Impede Descanso | Ativo | [[E23 - Ferida que Impede Descanso\|E23]] |
| E24 | Projétil Natural | Descartado | — |
| E25 | Área sem Estresse | Ativo | [[E25 - Área sem Estresse\|E25]] |
| E26 | Agravar Consequência | Ativo | [[E26 - Agravar Consequência\|E26]] |
| E27 | Dano à Durabilidade | Descartado | — |
| E28 | Explosão de Dano Recebido | Ativo | [[E28 - Explosão de Dano Recebido\|E28]] |
| E29 | Perfurar Guarda | Ativo | [[E29 - Perfurar Guarda\|E29]] |
| E30 | Bônus contra Alvo Caído | Descartado | — |

### Movimento e Posicionamento

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E31 | Teleporte Curto | Ativo | [[E31 - Teleporte Curto\|E31]] |
| E32 | Dash | Descartado | — |
| E33 | Adesão e Escalada | Descartado | — |
| E34 | Queda Segura | Ativo | [[E34 - Queda Segura\|E34]] |
| E35 | Fase | Ativo | [[E35 - Fase\|E35]] |
| E36 | Forma de Névoa | Fundido | [[E35 - Fase\|E35]] |
| E37 | Marca de Retorno | Ativo | [[E37 - Marca de Retorno\|E37]] |
| E38 | Imobilidade Espacial | Ativo | [[E38 - Imobilidade Espacial\|E38]] |
| E39 | Voo | Ativo | [[E39 - Voo\|E39]] |
| E40 | Redirecionar Alcance | Ativo | [[E40 - Redirecionar Alcance\|E40]] |
| E102 | Telecinese Ofensiva | Fundido | [[E80 - Arma Etérea\|E80]] |

### Percepção e Informação

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E41 | Visão no Escuro / Ecolocalização | Ativo | [[E41 - Visão no Escuro - Ecolocalização\|E41]] |
| E42 | Ver o Invisível | Ativo | [[E42 - Ver o Invisível\|E42]] |
| E43 | Rastreamento | Ativo | [[E43 - Rastreamento\|E43]] |
| E44 | Sentido Sísmico | Ativo | [[E44 - Sentido Sísmico\|E44]] |
| E45 | Visão 360° | Ativo | [[E45 - Visão 360°\|E45]] |
| E46 | Audição Ampliada | Ativo | [[E46 - Audição Ampliada\|E46]] |
| E47 | Premonição de Perigo | Descartado | — |
| E48 | Ler Memória | Ativo | [[E48 - Ler Memória\|E48]] |
| E49 | Visão do Passado | Ativo | [[E49 - Visão do Passado\|E49]] |
| E50 | Comunicação à Distância | Ativo | [[E50 - Comunicação à Distância\|E50]] |
| E103 | Visão Trans-material | Ativo | [[E103 - Visão Trans-material\|E103]] |

### Controle e Debuffs

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E51 | Imobilizar | Ativo | [[E51 - Imobilizar\|E51]] |
| E52 | Cegueira / Surdez | Ativo | [[E52 - Cegueira - Surdez\|E52]] |
| E53 | Aura de Medo | Ativo | [[E53 - Aura de Medo\|E53]] |
| E54 | Silêncio | Ativo | [[E54 - Silêncio\|E54]] |
| E55 | Escuridão | Ativo | [[E55 - Escuridão\|E55]] |
| E56 | Cópia de Talento | Ativo | [[E56 - Cópia de Talento\|E56]] |
| E57 | Sugestão | Ativo | [[E57 - Sugestão\|E57]] |
| E58 | Provocação | Ativo | [[E58 - Provocação\|E58]] |
| E59 | Vínculo de Dano | Descartado | — |
| E60 | Atraso / Lentidão | Ativo | [[E60 - Atraso - Lentidão\|E60]] |
| E107 | Telecinese Restritiva | Fundido | [[E51 - Imobilizar\|E51]] |

### Buffs, Cura e Suporte

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E61 | Cura por Obstáculo | Ativo | [[E61 - Cura por Obstáculo\|E61]] |
| E62 | Transferência de Ferimento | Ativo | [[E62 - Transferência de Ferimento\|E62]] |
| E63 | Purificação | Ativo | [[E63 - Purificação\|E63]] |
| E64 | Buff de Atributo | Descartado | — |
| E65 | Guarda Compartilhada | Descartado | — |
| E66 | Resistência Elemental | Ativo | [[E66 - Resistência Elemental\|E66]] |
| E67 | Buff de Ação | Ativo | [[E67 - Buff de Ação\|E67]] |
| E68 | Buff de Mobilidade | Ativo | [[E68 - Buff de Mobilidade\|E68]] |
| E69 | Ampliar Capacidade de Reforços | Descartado | — |
| E70 | Regeneração Passiva | Ativo | [[E70 - Regeneração Passiva\|E70]] |
| E105 | Cura por Consumo | Ativo | [[E105 - Cura por Consumo\|E105]] |

### Invocação, Construtos e Cópia

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E71 | Construto Durável | Ativo | [[E71 - Construto Durável\|E71]] |
| E72 | Invocação de Enxame | Ativo | [[E72 - Invocação de Enxame\|E72]] |
| E73 | Servo com Habilidade | Ativo | [[E73 - Servo com Habilidade\|E73]] |
| E74 | Sombra/Reflexo Autônomo | Ativo | [[E74 - Sombra - Reflexo Autônomo\|E74]] |
| E75 | Simbionte Destacável | Ativo | [[E75 - Simbionte Destacável\|E75]] |
| E76 | Cópia de Talento | Descartado | — |
| E77 | Cópia de Habilidade | Ativo | [[E77 - Cópia de Habilidade\|E77]] |
| E78 | Roubo de Forma | Ativo | [[E78 - Roubo de Forma\|E78]] |
| E79 | Montaria/Construto de Transporte | Ativo | [[E79 - Montaria-Construto de Transporte\|E79]] |
| E80 | Arma Etérea | Ativo | [[E80 - Arma Etérea\|E80]] |

### Social, Identidade e Território

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E81 | Autoridade sobre Linhagem | Ativo | [[E81 - Autoridade sobre Linhagem\|E81]] |
| E82 | Detectar Mentira | Ativo | [[E82 - Detectar Mentira\|E82]] |
| E83 | Disfarce / Aparência Roubada | Descartado | — |
| E84 | Pacto com Consequência | Ativo | [[E84 - Pacto com Consequência\|E84]] |
| E85 | Domínio Territorial | Ativo | [[E85 - Domínio Territorial\|E85]] |
| E86 | Reputação Temporária | Descartado | — |
| E87 | Intimidação Paralisante | Descartado | — |
| E88 | Ler Intenções | Descartado | — |
| E89 | Rede de Informação | Ativo | [[E89 - Rede de Informação\|E89]] |
| E90 | Nome Verdadeiro | Ativo | [[E90 - Nome Verdadeiro\|E90]] |

### Meta-regras e Transformação

| ID | Efeito | Status | Nota |
| --- | --- | --- | --- |
| E91 | Converter Categoria de Consequência | Descartado | — |
| E92 | Descanso Acelerado | Ativo | [[E92 - Descanso Acelerado\|E92]] |
| E93 | Forçar Destino | Ativo | [[E93 - Forçar Destino\|E93]] |
| E94 | Antecipar Iniciativa | Descartado | — |
| E95 | Escala de Produção Variável | Descartado | — |
| E96 | Esticar Duração | Descartado | — |
| E97 | Redirecionar Alvo | Descartado | — |
| E98 | Gatilho Condicional | Ativo | [[E98 - Gatilho Condicional\|E98]] |
| E99 | Custo Alternativo | Descartado | — |
| E100 | Efeito Adiado | Ativo | [[E100 - Efeito Adiado\|E100]] |
| E106 | Herança | Ativo | [[E106 - Herança\|E106]] |
| E108 | Ignorar Penalidade de Consequência | Descartado | — |

## Notas relacionadas

- [[index|Mapa de Conteúdo]]
- [[decisions|Decisões de Design]]
- [[Talentos]]
- [[Aprofundando Talentos]]
- [[Categorias de Talentos]]

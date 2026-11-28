# Análise Cega — Banco de Efeitos (DDW 2ª Edição)

Ferramenta web feita para celular, sem dependências, para julgar os **efeitos** de `meta/banco-de-efeitos-talentos.csv`
sem ver nenhuma avaliação anterior.

A tela mostra **apenas o catálogo original**. Nenhum veredito, nota, contagem de
distribuição ou conclusão de outra pessoa está embutido no app — as barras de
distribuição só aparecem se você marcar "Mostrar distribuição", e refletem
exclusivamente as suas próprias notas.

## Como rodar

Na pasta `ferramentas/analise-efeitos/`:

```bash
python3 app.py
```

O terminal imprime algo assim:

```
  Análise Cega — Banco de Efeitos DDW
  estado: /caminho/.../estado.json
  csv:    /caminho/.../avaliacao-ao-vivo.csv  (reescrito a cada mudança)
  local:  http://127.0.0.1:8765/
  rede:   http://192.168.0.10:8765/
```

Abra no celular a URL de **rede**, com o celular no mesmo Wi-Fi.

Opções:

| Flag | Padrão | Para quê |
|---|---|---|
| `--host` | `0.0.0.0` | `127.0.0.1` deixa só na própria máquina |
| `--port` | `8765` | muda a porta |
| `--state` | `estado.json` | caminho do arquivo de progresso |
| `--csv` | `avaliacao-ao-vivo.csv` | onde gravar o CSV atualizado ao vivo |
| `--no-csv` | — | desliga a gravação do CSV |

Para parar: `Ctrl+C`.

## Como avaliar

Um único veredito por efeito, do seu ponto de vista:

- **1 — Bom:** funciona como está.
- **2 — Ajustar:** tem valor, mas precisa de limite, custo, gatilho, duração ou redação diferente. A nota de texto é obrigatória.
- **3 — Descartar:** não vale salvar com ajuste pequeno, ou viola um pilar sem preço narrativo.

A nota fica ao lado do veredito: ela é opcional no caso 1 e no caso 3, e obrigatória
no caso 2. Tocar no mesmo botão de novo limpa o veredito.

A navegação é pela barra de baixo (Anterior / Lista / Pendente / Próximo).
No celular, arraste o card para o lado para trocar de efeito. Dá para buscar por
ID, nome, família ou mecânica, filtrar por família e por status.

## Salvamento e exportação

- Com o servidor ligado, cada mudança vai para `estado.json` (gravação atômica).
- O navegador também guarda uma cópia em `localStorage`, usada se o servidor cair.
- **Exportar CSV** baixa uma cópia **no celular**:

```
ID,Efeito,Familia,Tipo,Avaliacao,Nota
```

- **Backup JSON** / **Importar** levam o progresso de um aparelho para outro.
- **Resetar** apaga tudo — local, servidor e o CSV ao vivo.

## CSV ao vivo no computador

O servidor mantém `avaliacao-ao-vivo.csv` **sempre atualizado**: a cada nota ou
nota de texto, ele regrava o arquivo inteiro (uma linha por efeito, mesmas colunas do
export do navegador), com troca atômica — sem risco de ler um arquivo pela metade.

Isso significa que o arquivo no computador não depende de nenhum clique: se você
avaliar tudo pelo celular, o CSV na máquina já estará pronto. Ele também é
gerado na largada do servidor, refletindo o `estado.json` existente.

Para apontar para outro lugar (uma pasta sincronizada, por exemplo):

```bash
python3 app.py --csv ~/Sync/ddw-avaliacao.csv
```

Também há um download direto, sem passar pelo botão do app:

```bash
curl -O http://127.0.0.1:8765/api/export.csv
```

E uma versão JSON da avaliação, indexada por ID (útil para scripts e merges):

```bash
curl -O http://127.0.0.1:8765/api/export.json
```

```json
{
  "geradoEm": "2026-11-10T01:30:00Z",
  "total": 100,
  "efeitos": [
    {
      "id": "E01",
      "nome": "Conversão de Estresse em PA",
      "familia": "Economia de Ação",
      "tipo": "Meta-regra / Ativo",
      "avaliacao": "2",
      "nota": "limitar a 1/turno"
    }
  ]
}
```

O JSON é gerado na hora a partir do estado; o espelho em disco continua sendo o
CSV, porque é o formato da planilha de revisão e o mais fácil de comparar linha
a linha.

Estados salvos pelo formato antigo (quatro lentes por efeito) são migrados
sozinhos: vale o veredito consolidado, e as notas das outras lentes são
concatenadas para não perder texto.

Atenção: o CSV ao vivo carrega suas notas pessoais; ele está no `.gitignore` do
vault e não deve ser commitado.

## Se o celular não abrir

1. Confirme que está na mesma rede Wi-Fi do computador.
2. O firewall da máquina pode estar bloqueando a porta 8765 — libere-a, ou use outra porta com `--port`.
3. Em rede corporativa com isolamento de clientes (AP isolation), o acesso entre aparelhos pode estar bloqueado.

## Arquivos

- `app.py` — servidor HTTP (biblioteca padrão do Python, sem instalar nada).
- `index.html` — app completo, com o catálogo embutido.
- `catalogo.py` — leitura do catálogo e geração do CSV (usado pelo app e pelo build).
- `build.py` — regenera o `index.html` a partir de `src/`.
- `src/shell.html`, `src/app.js` — casca visual e lógica do front-end.
- `estado.json` — seu progresso (criado na primeira gravação).
- `avaliacao-ao-vivo.csv` — espelho do progresso em CSV (criado ao iniciar).

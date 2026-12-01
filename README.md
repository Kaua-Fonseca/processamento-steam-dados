# Painel de Jogos da Steam (Plotly Dash)

Painel interativo feito com **Plotly Dash** sobre o *Steam Games Dataset* do Kaggle
([fronkongames/steam-games-dataset](https://www.kaggle.com/datasets/fronkongames/steam-games-dataset)).

Os dados são tratados com **pandas** pelo script `preprocessamento_steam.py`, e o painel usa o resultado. O visual é escuro, inspirado na paleta da loja da Steam.

## O que o painel mostra

- **Indicadores:** total de jogos, % de gratuitos, preço médio dos pagos, % de avaliações positivas e o jogo mais avaliado.
- **Gráficos:**
  - lançamentos por ano (pagos x gratuitos)
  - gêneros com mais jogos
  - preço médio por gênero
  - aprovação por gênero
  - preço x donos estimados (barras com a média do mínimo e do máximo por faixa de preço)
  - suporte a Windows, macOS e Linux ao longo dos anos
  - mês com mais lançamentos
  - faixas de donos estimados (escala log)
- **Ranking dinâmico:** tabela com os 15 melhores jogos dentro dos filtros atuais. O seletor **Ranking por** troca o critério: mais avaliados, melhor aprovação (respeita o mínimo de avaliações), mais donos (estimativa), mais caros, maior tempo médio de jogo e lançamentos mais recentes. O título da tabela muda junto.
- **Filtros:** ano de lançamento, preço (todos/pagos/gratuitos), gêneros, sistema operacional e mínimo de avaliações (usado na aprovação). Tudo atualiza junto.

## Dataset

O projeto utiliza o **Steam Games Dataset**, disponibilizado por FronkonGames no Kaggle:

https://www.kaggle.com/datasets/fronkongames/steam-games-dataset

## Captura de tela do dashboard

![Captura de tela do Painel de Jogos da Steam](docs/dashboard.webp)

## Como rodar

Precisa de Python 3.10 ou mais novo. Testado com Python 3.13, Dash 4.5, pandas 3.0 e Plotly 7.

```bash
# 1. instalar as bibliotecas
pip install -r requirements.txt

# 2. baixar e pré-processar o dataset (só na primeira vez; precisa de internet)
python preprocessamento_steam.py

# 3. abrir o painel
python app.py
```

Depois abra **http://127.0.0.1:8050** no navegador.

- Rode os comandos **de dentro desta pasta**: os caminhos `data/...` são relativos.
- O passo 2 cria a pasta `data/` com `steam_games_original.csv` (cópia do arquivo baixado) e `steam_games_preprocessado.csv` (dados limpos).
- Se você já baixou o CSV do Kaggle, abra `preprocessamento_steam.py` e coloque o caminho em `CSV_LOCAL = 'caminho/para/games.csv'` (no topo do arquivo).
- O app roda com `debug=True` (como nos slides), o que mostra um botão de depuração no canto da tela. Para uma apresentação, troque por `app.run(debug=False)` no `app.py`.

## Estrutura do projeto

```text
painel_steam/
├── app.py                      # ponto de entrada: cria o app e junta as peças
├── callbacks.py                # o callback: filtra os dados e atualiza tudo
├── preprocessamento_steam.py   # pré-processamento com pandas (versão enxuta)
├── requirements.txt            # bibliotecas
├── README.md
├── docs/
│   └── dashboard.webp          # captura de tela do dashboard
├── assets/
│   └── style.css               # visual (cores, fontes, grade) - o Dash carrega sozinho
└── componentes/
    ├── layout.py               # monta a página juntando os componentes
    ├── cabecalho.py            # título e rodapé
    ├── filtros.py              # barra de filtros (lado direito)
    ├── kpis.py                 # cartões de indicadores
    ├── tabela.py               # ranking dinâmico (seletor + tabela)
    ├── painel.py               # moldura padrão (título + conteúdo)
    ├── dados.py                # carrega os dados e aplica os filtros
    ├── tema.py                 # cores, formatação de números e tema dos gráficos
    └── graficos/
        ├── anos.py             # lançamentos por ano
        ├── generos.py          # gêneros com mais jogos
        ├── preco_genero.py     # preço médio por gênero
        ├── aprovacao.py        # aprovação por gênero
        ├── preco_donos.py      # preço x donos estimados (mín. e máx.)
        ├── plataformas.py      # Windows / macOS / Linux por ano
        ├── meses.py            # lançamentos por mês
        └── donos.py            # faixas de donos estimados
```

## Como funciona

1. `componentes/dados.py` carrega os dados **uma única vez**, ao iniciar o app. Usa `data/steam_games_preprocessado.csv`; se ele não existir, pré-processa o original na hora.
2. Quando você muda um filtro, o `callbacks.py` roda: `filtrar(...)` -> `por_genero(...)` -> indicadores, gráficos e ranking. O seletor "Ranking por" também é entrada do callback.
3. Cada gráfico é um arquivo com a mesma forma: um `ID`, um `TITULO` e uma função `criar(dff, g, min_aval)` que devolve a figura.
   - `dff`: os jogos já filtrados;
   - `g`: os mesmos jogos com **uma linha por gênero** (`split` + `explode`, como nos slides);
   - `min_aval`: o mínimo de avaliações escolhido no filtro.

## Como personalizar

- **Visual da página** (cores, fontes, espaçamentos): `assets/style.css`.
- **Cores e tema dos gráficos:** `componentes/tema.py`.
- **Novo gráfico:**
  1. crie `componentes/graficos/meu_grafico.py` com `ID`, `TITULO` e `criar(dff, g, min_aval)` (copie um dos existentes);
  2. importe e adicione na lista `TODOS` em `componentes/graficos/__init__.py`;
  3. importe em `componentes/layout.py` e coloque `grafico(meu_grafico)` onde quiser.

  O callback já cuida do resto.
- **Novo filtro:** adicione o componente em `filtros.py` (e o id na lista `IDS`), receba o valor em `callbacks.py` e use-o em `dados.filtrar`.

## Sobre os dados: problemas encontrados e tratamento

O `preprocessamento_steam.py` faz o tratamento com técnicas de pandas:

- mantém 16 colunas úteis e renomeia para português;
- remove jogos sem nome, sem data ou sem faixa de donos, e duplicados pelo `app_id`;
- preenche desenvolvedoras, publicadoras e gêneros vazios com "Desconhecido";
- converte a data de lançamento (texto) para data de verdade;
- separa a faixa de donos (`"20000 - 50000"`) em mínimo e máximo, com expressão regular;
- remove preços negativos e trata a nota 0 do Metacritic como "sem nota";
- cria colunas novas: ano e mês de lançamento, `gratuito`, `total_avaliacoes`, `pct_positivas` e `genero_principal`.

Observações:

- A coluna `genero_principal` é, na prática, o **primeiro gênero da lista**, e o dataset traz os gêneros em ordem alfabética. Por isso os gráficos de gênero do painel **não** usam essa coluna: usam todos os gêneros de cada jogo (`explode`).
- Ao abrir o CSV no Excel em português, os dados podem aparecer numa coluna só. Use **Dados > De Texto/CSV**, com origem **UTF-8** e delimitador **vírgula**.

## Problemas comuns

| Mensagem / sintoma | O que fazer |
|---|---|
| `Rode antes: python preprocessamento_steam.py` | A pasta `data/` ainda não existe. Rode o passo 2. |
| `ModuleNotFoundError: componentes` ou `preprocessamento_steam` | Rode os comandos de dentro da pasta do projeto. |
| `KeyError: 'alguma coluna'` | A sua versão do dataset tem nomes de colunas diferentes. Ajuste `COLUNAS` e `NOMES` no `preprocessamento_steam.py`. |
| O download do Kaggle falha | Verifique a internet ou baixe o CSV manualmente e use `CSV_LOCAL`. |
| Porta 8050 ocupada | Use `app.run(debug=True, port=8051)` no `app.py`. |
| Menus e slider com visual estranho | Atualize o Dash (`pip install -U dash`); o estilo usa o tema do Dash 4. |

## Deploy

Não há link de deploy informado para esta versão do projeto. Caso o dashboard seja publicado, adicione aqui o endereço.

## Integrantes

- Kauã Fonseca Rocha
- Mateus da Cruz
- Rafael Moura Marques

## Créditos e aviso

- Dados: *Steam Games Dataset*, de FronkonGames, no Kaggle.
- Projeto acadêmico, **sem vínculo com a Valve ou a Steam**. O visual usa apenas uma paleta de cores inspirada na loja, sem logotipos ou marcas.

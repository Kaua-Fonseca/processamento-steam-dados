"""Tabela de ranking: o critério de ordenação é escolhido na própria tela."""

from dash import html, dcc, dash_table
from dash.dash_table.Format import Format, Group, Scheme, Symbol

from componentes.painel import painel
from componentes.tema import AZUL, VERMELHO, TEXTO, GRADE, abreviar

ID = 'tabela-ranking'
ID_TITULO = 'titulo-ranking'
ID_ORDEM = 'ranking-por'


RANKINGS = {
    'avaliacoes': ('Mais avaliados', 'total_avaliacoes'),
    'aprovacao': ('Melhor aprovação', 'pct_positivas'),
    'donos': ('Mais donos (estimativa)', 'donos_max'),
    'preco': ('Mais caros', 'preco_usd'),
    'tempo': ('Maior tempo médio de jogo', 'tempo_medio_min'),
    'recentes': ('Lançamentos mais recentes', 'data_lancamento'),
}

COLUNAS = [
    {'name': 'Jogo', 'id': 'nome'},
    {'name': 'Ano', 'id': 'ano_lancamento', 'type': 'numeric'},
    {'name': 'Preço', 'id': 'preco_usd', 'type': 'numeric',
     'format': Format(precision=2, scheme=Scheme.fixed,
                      decimal_delimiter=',', symbol=Symbol.yes,
                      symbol_prefix='US$ ')},
    {'name': 'Avaliações', 'id': 'total_avaliacoes', 'type': 'numeric',
     'format': Format(group=Group.yes, group_delimiter='.')},
    {'name': '% positivas', 'id': 'pct_positivas', 'type': 'numeric',
     'format': Format(precision=1, scheme=Scheme.fixed,
                      decimal_delimiter=',', symbol=Symbol.yes,
                      symbol_suffix='%')},
    {'name': 'Donos (faixa)', 'id': 'donos'},
    {'name': 'Tempo médio (h)', 'id': 'tempo_h', 'type': 'numeric',
     'format': Format(precision=1, scheme=Scheme.fixed,
                      decimal_delimiter=',')},
    {'name': 'Gêneros', 'id': 'generos'},
]


def layout():
    escolha = html.Div([
        html.Label('Ranking por'),
        html.Div(dcc.Dropdown(
            options=[{'label': nome, 'value': chave}
                     for chave, (nome, _) in RANKINGS.items()],
            value='avaliacoes', clearable=False, id=ID_ORDEM),
            className='ranking-select'),
    ], className='painel-controle')

    tabela = dash_table.DataTable(
        id=ID,
        columns=COLUNAS,
        sort_action='native',
        page_size=15,
        style_table={'overflowX': 'auto'},
        style_header={'backgroundColor': '#1b2838', 'color': AZUL,
                      'fontWeight': 'bold', 'border': 'none',
                      'borderBottom': f'1px solid {GRADE}'},
        style_cell={'backgroundColor': 'transparent', 'color': TEXTO,
                    'border': 'none', 'borderBottom': '1px solid #1f3346',
                    'padding': '8px 10px', 'textAlign': 'left',
                    'fontFamily': 'Arial, sans-serif', 'fontSize': '13px',
                    'maxWidth': '260px', 'overflow': 'hidden',
                    'textOverflow': 'ellipsis'},

        style_data_conditional=[
            {'if': {'filter_query': '{pct_positivas} >= 80',
                    'column_id': 'pct_positivas'},
             'color': AZUL, 'fontWeight': 'bold'},
            {'if': {'filter_query': '{pct_positivas} < 70',
                    'column_id': 'pct_positivas'},
             'color': VERMELHO, 'fontWeight': 'bold'},
        ],
    )
    return painel('Ranking de jogos', html.Div([escolha, tabela]),
                  id_titulo=ID_TITULO)


def titulo(ranking, min_aval):

    extra = f' (mín. {min_aval} avaliações)' if ranking == 'aprovacao' else ''
    return f'Ranking: {RANKINGS[ranking][0]}{extra}'


def dados(dff, ranking, min_aval):

    coluna = RANKINGS[ranking][1]

    base = dff
    if ranking == 'aprovacao':

        base = dff[dff['total_avaliacoes'] >= min_aval]

    criterios = [coluna] if coluna == 'total_avaliacoes' \
        else [coluna, 'total_avaliacoes']
    top = base.sort_values(criterios, ascending=False).head(15)

    top = top.assign(
        generos=top['generos'].str.replace(r'\s*,\s*', ', ', regex=True),
        donos=[f'{abreviar(a)} - {abreviar(b)}'
               for a, b in zip(top['donos_min'], top['donos_max'])],
        tempo_h=(top['tempo_medio_min'] / 60).round(1))

    return top[['nome', 'ano_lancamento', 'preco_usd', 'total_avaliacoes',
                'pct_positivas', 'donos', 'tempo_h', 'generos']
               ].to_dict('records')

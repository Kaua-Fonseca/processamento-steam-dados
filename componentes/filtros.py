"""Barra de filtros (lado direito da página, como na loja da Steam)."""

from dash import html, dcc

from componentes.dados import generos, ano_min, ano_max

IDS = ['filtro-anos', 'filtro-preco', 'filtro-genero',
       'filtro-plataforma', 'filtro-min-aval']


def layout():
    return html.Aside([
        html.Div('Filtrar por', className='filtros-titulo'),

        html.Label('Ano de lançamento'),
        dcc.RangeSlider(
            min=ano_min, max=ano_max, step=1,
            value=[ano_min, ano_max],
            marks={a: str(a) for a in range(ano_min, ano_max + 1)
                   if a % 5 == 0},
            tooltip={'placement': 'bottom', 'always_visible': True},
            id=IDS[0],
        ),

        html.Label('Preço'),
        dcc.RadioItems(options=['Todos', 'Pagos', 'Gratuitos'],
                       value='Todos', id=IDS[1]),

        html.Label('Gêneros'),
        dcc.Dropdown(options=generos, multi=True,
                     placeholder='Todos os gêneros', id=IDS[2]),

        html.Label('Disponível em'),
        dcc.Checklist(options=[{'label': 'Windows', 'value': 'windows'},
                               {'label': 'macOS', 'value': 'mac'},
                               {'label': 'Linux', 'value': 'linux'}],
                      value=[], id=IDS[3]),

        html.Label('Mínimo de avaliações (para aprovação)'),
        dcc.Dropdown(options=[{'label': f'{n}+ avaliações', 'value': n}
                              for n in (10, 50, 100, 500, 1000)],
                     value=100, clearable=False, id=IDS[4]),
    ], className='filtros')

"""Gráfico: quantos jogos são lançados em cada mês do ano."""

import plotly.express as px

from componentes.tema import AZUL, VERDE, estilizar

ID = 'grafico-meses'
TITULO = 'Em que mês os jogos são lançados'

MESES = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun',
         'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']


def criar(dff, g, min_aval):

    por_mes = (dff.groupby('mes_lancamento').size()
               .reindex(range(1, 13), fill_value=0).reset_index(name='qtd'))
    por_mes['mes'] = por_mes['mes_lancamento'].map(dict(enumerate(MESES, 1)))
    por_mes['destaque'] = por_mes['qtd'] == por_mes['qtd'].max()

    fig = px.bar(por_mes, x='mes', y='qtd', color='destaque',
                 color_discrete_map={True: VERDE, False: AZUL},
                 category_orders={'mes': MESES},
                 labels={'mes': '', 'qtd': 'Jogos'})
    fig.update_layout(showlegend=False)
    estilizar(fig, 'Verde = mês com mais lançamentos')
    fig.update_xaxes(showgrid=False)
    return fig

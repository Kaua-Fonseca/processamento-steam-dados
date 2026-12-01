"""Gráfico: % de jogos com suporte a Windows, macOS e Linux, por ano."""

import plotly.express as px

from componentes.tema import AZUL, VERDE, LARANJA, estilizar

ID = 'grafico-plataformas'
TITULO = 'Suporte a sistemas operacionais ao longo dos anos'


def criar(dff, g, min_aval):

    sistemas = dff.groupby('ano_lancamento')[['windows', 'mac', 'linux']].mean()

    sistemas = (sistemas * 100).reset_index().melt(
        id_vars='ano_lancamento', var_name='sistema', value_name='pct')
    sistemas['sistema'] = sistemas['sistema'].replace(
        {'windows': 'Windows', 'mac': 'macOS', 'linux': 'Linux'})

    fig = px.line(sistemas, x='ano_lancamento', y='pct', color='sistema',
                  labels={'ano_lancamento': 'Ano', 'pct': '% dos jogos'},
                  color_discrete_map={'Windows': AZUL, 'macOS': VERDE,
                                      'Linux': LARANJA})
    fig.update_yaxes(range=[0, 102])
    estilizar(fig, '% de jogos com suporte')
    return fig

"""Gráfico: os 10 gêneros com mais jogos."""

import plotly.express as px

from componentes.tema import AZUL, estilizar, fig_vazia

ID = 'grafico-generos'
TITULO = 'Gêneros com mais jogos'


def criar(dff, g, min_aval):
    if g.empty:
        return fig_vazia(TITULO)

    top = g['genero'].value_counts().head(10).reset_index()
    fig = px.bar(top.sort_values('count'), x='count', y='genero',
                 orientation='h', labels={'count': 'Jogos', 'genero': ''},
                 color_discrete_sequence=[AZUL])
    estilizar(fig, 'Top 10 por número de jogos')
    fig.update_yaxes(showgrid=False)
    return fig

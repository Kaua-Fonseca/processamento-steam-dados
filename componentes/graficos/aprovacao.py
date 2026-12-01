"""Gráfico: % de avaliações positivas por gênero."""

import plotly.express as px

from componentes.tema import VERDE, estilizar, fig_vazia, fmt_dec

ID = 'grafico-aprovacao'
TITULO = 'Aprovação por gênero'


def criar(dff, g, min_aval):

    ga = g[g['total_avaliacoes'] >= min_aval]
    if ga.empty:
        return fig_vazia(TITULO)

    aprov = (ga.groupby('genero')
             .agg(qtd=('nome', 'size'),
                  pos=('avaliacoes_positivas', 'sum'),
                  tot=('total_avaliacoes', 'sum'))
             .reset_index().nlargest(10, 'qtd'))
    aprov['pct'] = aprov['pos'] / aprov['tot'] * 100
    aprov = aprov.sort_values('pct')

    fig = px.bar(aprov, x='pct', y='genero', orientation='h',
                 labels={'pct': '% de avaliações positivas', 'genero': ''},
                 text=aprov['pct'].map(lambda v: f'{fmt_dec(v)}%'),
                 color_discrete_sequence=[VERDE])
    fig.update_xaxes(range=[0, 115], tickvals=[0, 20, 40, 60, 80, 100])
    fig.update_traces(textposition='outside', cliponaxis=False)
    estilizar(fig, f'Jogos com {min_aval}+ avaliações')
    fig.update_yaxes(showgrid=False)
    return fig

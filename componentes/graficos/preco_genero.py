"""Gráfico: preço médio dos jogos pagos, por gênero."""

import plotly.express as px

from componentes.tema import AZUL, estilizar, fig_vazia, fmt_dec

ID = 'grafico-preco-genero'
TITULO = 'Preço médio por gênero (jogos pagos)'


def criar(dff, g, min_aval):
    pagos = g[~g['gratuito']]
    if pagos.empty:
        return fig_vazia(TITULO)


    preco_genero = (pagos.groupby('genero')
                    .agg(qtd=('preco_usd', 'size'),
                         preco=('preco_usd', 'mean'))
                    .reset_index().nlargest(10, 'qtd')
                    .sort_values('preco'))
    fig = px.bar(preco_genero, x='preco', y='genero', orientation='h',
                 labels={'preco': 'Preço médio (US$)', 'genero': ''},
                 text=preco_genero['preco'].map(
                     lambda v: f'US$ {fmt_dec(v, 2)}'),
                 color_discrete_sequence=[AZUL])

    fig.update_xaxes(range=[0, preco_genero['preco'].max() * 1.3])
    fig.update_traces(textposition='outside', cliponaxis=False)
    estilizar(fig, 'Top 10 gêneros com mais jogos pagos')
    fig.update_yaxes(showgrid=False)
    return fig

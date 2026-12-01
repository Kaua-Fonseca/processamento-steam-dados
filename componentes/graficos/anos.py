"""Gráfico: jogos lançados por ano, pagos x gratuitos."""

import plotly.express as px

from componentes.tema import AZUL, VERDE, estilizar

ID = 'grafico-anos'
TITULO = 'Lançamentos por ano'


def criar(dff, g, min_aval):

    por_ano = (dff.groupby(['ano_lancamento', 'tipo_preco']).size()
               .reset_index(name='qtd'))
    fig = px.bar(por_ano, x='ano_lancamento', y='qtd', color='tipo_preco',
                 color_discrete_map={'Pago': AZUL, 'Gratuito': VERDE},
                 labels={'ano_lancamento': 'Ano', 'qtd': 'Jogos'})
    estilizar(fig, 'Pagos x gratuitos')
    fig.update_xaxes(showgrid=False)
    return fig

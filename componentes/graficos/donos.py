"""Gráfico: quantos jogos há em cada faixa de donos estimados."""

import plotly.express as px

from componentes.tema import AZUL, abreviar, estilizar

ID = 'grafico-donos'
TITULO = 'Quantos donos cada jogo tem (faixas estimadas)'


def criar(dff, g, min_aval):
    faixas = (dff.groupby(['donos_min', 'donos_max']).size()
              .reset_index(name='qtd').sort_values('donos_min'))
    faixas['faixa'] = [f'{abreviar(a)} - {abreviar(b)}'
                       for a, b in zip(faixas['donos_min'],
                                       faixas['donos_max'])]


    fig = px.bar(faixas, x='faixa', y='qtd', log_y=True,
                 labels={'faixa': 'Donos estimados',
                         'qtd': 'Jogos (escala log)'},
                 color_discrete_sequence=[AZUL])
    estilizar(fig, 'Eixo vertical em escala logarítmica')
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(dtick=1)
    return fig

"""Gráfico: preço x número de donos (mínimo e máximo estimados)."""

import pandas as pd
import plotly.express as px

from componentes.tema import AZUL, VERDE, abreviar, estilizar

ID = 'grafico-preco-donos'
TITULO = 'Preço x donos estimados (mínimo e máximo)'

FAIXAS = ['Grátis', 'Até US$ 5', 'US$ 5 a 10', 'US$ 10 a 20',
          'US$ 20 a 40', 'Acima de US$ 40']
LIMITES = [-0.01, 0, 5, 10, 20, 40, float('inf')]


def criar(dff, g, min_aval):

    dff = dff.assign(faixa=pd.cut(dff['preco_usd'], bins=LIMITES,
                                  labels=FAIXAS))
    resumo = (dff.groupby('faixa', observed=True)
              .agg(minimo=('donos_min', 'mean'),
                   maximo=('donos_max', 'mean'),
                   jogos=('nome', 'size'))
              .reset_index())


    longo = resumo.melt(id_vars=['faixa', 'jogos'],
                        value_vars=['minimo', 'maximo'],
                        var_name='tipo', value_name='donos')
    longo['tipo'] = longo['tipo'].replace({'minimo': 'Mínimo estimado',
                                           'maximo': 'Máximo estimado'})

    fig = px.bar(longo, x='faixa', y='donos', color='tipo', barmode='group',
                 category_orders={'faixa': FAIXAS},
                 color_discrete_map={'Mínimo estimado': AZUL,
                                     'Máximo estimado': VERDE},
                 text=longo['donos'].map(lambda v: abreviar(round(v))),
                 hover_data={'jogos': ':,d'},
                 labels={'faixa': 'Faixa de preço',
                         'donos': 'Média de donos', 'jogos': 'Jogos'})
    fig.update_traces(textposition='outside', cliponaxis=False)
    fig.update_yaxes(range=[0, longo['donos'].max() * 1.2])
    estilizar(fig, 'Média de donos por faixa de preço')
    fig.update_xaxes(showgrid=False)
    return fig

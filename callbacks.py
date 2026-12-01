"""
Callback único do painel: quando um filtro muda, filtra os dados e
atualiza os indicadores, os gráficos e a tabela de uma vez.
"""

from dash import callback, Output, Input

from componentes import kpis, filtros, tabela
from componentes.dados import filtrar, por_genero
from componentes.graficos import TODOS
from componentes.tema import fig_vazia

SAIDAS = ([Output(i, 'children') for i in kpis.IDS]
          + [Output(m.ID, 'figure') for m in TODOS]
          + [Output(tabela.ID, 'data'),
             Output(tabela.ID_TITULO, 'children')])

ENTRADAS = ([Input(i, 'value') for i in filtros.IDS]
            + [Input(tabela.ID_ORDEM, 'value')])


@callback(SAIDAS, ENTRADAS)
def atualizar(anos, preco, generos_escolhidos, plataformas, min_aval,
              ranking):
    dff = filtrar(anos, preco, generos_escolhidos, plataformas)
    titulo_ranking = tabela.titulo(ranking, min_aval)


    if dff.empty:
        return (kpis.vazios()
                + [fig_vazia(m.TITULO) for m in TODOS]
                + [[], titulo_ranking])

    g = por_genero(dff)
    return (kpis.calcular(dff)
            + [m.criar(dff, g, min_aval) for m in TODOS]
            + [tabela.dados(dff, ranking, min_aval), titulo_ranking])

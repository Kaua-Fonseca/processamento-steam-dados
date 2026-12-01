"""Monta a página juntando os componentes."""

from dash import html

from componentes import cabecalho, filtros, kpis, tabela
from componentes.graficos import (anos, generos, preco_genero, aprovacao,
                                  preco_donos, plataformas, meses, donos)
from componentes.painel import grafico


def criar_layout():
    return html.Div([
        cabecalho.layout(),

        html.Div([

            html.Main([
                kpis.layout(),
                grafico(anos),
                html.Div([grafico(generos), grafico(preco_genero)],
                         className='linha'),
                html.Div([grafico(aprovacao), grafico(preco_donos)],
                         className='linha'),
                html.Div([grafico(plataformas), grafico(meses)],
                         className='linha'),
                grafico(donos),
                tabela.layout(),
            ], className='conteudo'),

            filtros.layout(),
        ], className='pagina'),

        cabecalho.rodape(),
    ])

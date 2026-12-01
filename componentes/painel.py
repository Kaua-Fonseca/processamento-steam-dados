"""Moldura padrão dos blocos da página (título + conteúdo)."""

from dash import html, dcc


def painel(titulo, conteudo, id_titulo=None):
    
    extra = {'id': id_titulo} if id_titulo else {}
    return html.Div([
        html.Div(titulo, className='painel-titulo', **extra),
        conteudo,
    ], className='painel')


def grafico(modulo):

    return painel(modulo.TITULO,
                  dcc.Graph(id=modulo.ID, config={'displayModeBar': False}))

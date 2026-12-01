"""Cabeçalho e rodapé da página."""

from dash import html


def layout():
    return html.Header([
        html.H1('Painel de Jogos da Steam'),
        html.P('Análise do Steam Games Dataset (Kaggle) com dados '
               'pré-processados em pandas'),
    ], className='topo')


def rodape():
    return html.Footer('Dados: Steam Games Dataset (Kaggle). Projeto '
                       'acadêmico, sem vínculo com a Valve ou a Steam.',
                       className='rodape')

"""Cartões de indicadores (KPIs) no topo da página."""

from dash import html

from componentes.tema import fmt_int, fmt_dec

IDS = ['kpi-jogos', 'kpi-gratuitos', 'kpi-preco', 'kpi-aprovacao', 'kpi-top']
ROTULOS = ['Jogos', 'Gratuitos', 'Preço médio (pagos)',
           'Avaliações positivas', 'Jogo mais avaliado']


def layout():
    return html.Div([
        html.Div([
            html.Span(rotulo, className='kpi-rotulo'),
            html.Span(id=id_valor, className='kpi-valor'),
        ], className='kpi')
        for rotulo, id_valor in zip(ROTULOS, IDS)
    ], className='kpis')


def calcular(dff):

    pagos = dff[~dff['gratuito']]
    total_aval = dff['total_avaliacoes'].sum()

    jogos = fmt_int(len(dff))
    gratuitos = f"{fmt_dec(dff['gratuito'].mean() * 100)}%"
    preco = (f"US$ {fmt_dec(pagos['preco_usd'].mean(), 2)}"
             if len(pagos) else '-')
    aprovacao = (f"{fmt_dec(dff['avaliacoes_positivas'].sum() / total_aval * 100)}%"
                 if total_aval > 0 else '-')
    mais_avaliado = dff.loc[dff['total_avaliacoes'].idxmax(), 'nome']

    return [jogos, gratuitos, preco, aprovacao, mais_avaliado]


def vazios():

    return ['-'] * len(IDS)

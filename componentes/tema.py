"""Cores da paleta, formatação de números e tema escuro dos gráficos."""

import plotly.graph_objects as go


AZUL = '#66c0f4'
VERDE = '#a4d007'
VERMELHO = '#e2594f'
LARANJA = '#f5a623'
TEXTO = '#c7d5e0'
CINZA = '#8f98a0'
GRADE = '#2a475e'


def fmt_int(n):
    return f'{n:,.0f}'.replace(',', '.')


def fmt_dec(x, casas=1):

    return f'{x:.{casas}f}'.replace('.', ',')


def abreviar(n):

    if n >= 1_000_000:
        return f'{n / 1_000_000:g} mi'
    if n >= 1_000:
        return f'{n / 1_000:g} mil'
    return str(n)


def estilizar(fig, subtitulo):

    fig.update_layout(
        title=dict(text=subtitulo, x=0.01,
                   font=dict(size=12.5, color=CINZA)),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color=TEXTO, family='Arial, sans-serif'),
        margin=dict(l=50, r=24, t=50, b=40),
        legend=dict(title=None, orientation='h', y=1.14, x=1,
                    xanchor='right'),
        hoverlabel=dict(bgcolor='#171a21', font_color=TEXTO,
                        bordercolor=GRADE),
    )
    fig.update_xaxes(gridcolor=GRADE, zerolinecolor=GRADE, title_font_size=12)
    fig.update_yaxes(gridcolor=GRADE, zerolinecolor=GRADE, title_font_size=12)
    return fig


def fig_vazia(titulo):

    fig = go.Figure()
    fig.add_annotation(text='Nenhum jogo com esses filtros', showarrow=False,
                       font=dict(size=14, color=TEXTO))
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return estilizar(fig, titulo)

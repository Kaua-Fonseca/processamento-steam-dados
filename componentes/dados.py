"""Carrega os dados tratados (uma única vez) e oferece o filtro dos dados."""

import os
import re

import pandas as pd

from preprocessamento_steam import ler_csv, preparar_dados, ORIGINAL, SAIDA


def carregar():
    if os.path.exists(SAIDA):

        dados = pd.read_csv(SAIDA, parse_dates=['data_lancamento'])
    elif os.path.exists(ORIGINAL):

        dados = preparar_dados(ler_csv(ORIGINAL))
    else:
        raise SystemExit('Rode antes: python preprocessamento_steam.py')


    dados = dados[dados['ano_lancamento'].between(
        1990, pd.Timestamp.today().year)].copy()


    dados['tipo_preco'] = dados['gratuito'].map({True: 'Gratuito',
                                                 False: 'Pago'})
    return dados


df = carregar()


def por_genero(dff):

    g = dff.assign(genero=dff['generos'].str.split(',')).explode('genero')
    g['genero'] = g['genero'].str.strip()
    return g[g['genero'] != 'Desconhecido']

generos = sorted(por_genero(df)['genero'].unique())
ano_min = int(df['ano_lancamento'].min())
ano_max = int(df['ano_lancamento'].max())


def filtrar(anos, preco, generos_escolhidos, plataformas):

    dff = df[df['ano_lancamento'].between(anos[0], anos[1])]

    if preco == 'Pagos':
        dff = dff[~dff['gratuito']]
    elif preco == 'Gratuitos':
        dff = dff[dff['gratuito']]

    for sistema in plataformas:
        dff = dff[dff[sistema]]

    if generos_escolhidos:

        opcoes = '|'.join(re.escape(g) for g in generos_escolhidos)
        padrao = rf'(?:^|,)\s*(?:{opcoes})\s*(?:,|$)'
        dff = dff[dff['generos'].str.contains(padrao, na=False)]

    return dff

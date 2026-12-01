

import os
import shutil

import numpy as np
import pandas as pd

CSV_LOCAL = None

PASTA = 'data'
ORIGINAL = f'{PASTA}/steam_games_original.csv'
SAIDA = f'{PASTA}/steam_games_preprocessado.csv'


COLUNAS = [
    'AppID', 'Name', 'Release date', 'Estimated owners', 'Price',
    'Required age', 'Metacritic score', 'Positive', 'Negative',
    'Average playtime forever', 'Developers', 'Publishers', 'Genres',
    'Windows', 'Mac', 'Linux',
]


NOMES = {
    'AppID': 'app_id',
    'Name': 'nome',
    'Release date': 'data_lancamento',
    'Estimated owners': 'donos_estimados',
    'Price': 'preco_usd',
    'Required age': 'idade_minima',
    'Metacritic score': 'nota_metacritic',
    'Positive': 'avaliacoes_positivas',
    'Negative': 'avaliacoes_negativas',
    'Average playtime forever': 'tempo_medio_min',
    'Developers': 'desenvolvedoras',
    'Publishers': 'publicadoras',
    'Genres': 'generos',
    'Windows': 'windows',
    'Mac': 'mac',
    'Linux': 'linux',
}


def baixar_dataset():

    import kagglehub

    pasta = kagglehub.dataset_download('fronkongames/steam-games-dataset')
    arquivos = [f for f in os.listdir(pasta) if f.endswith('.csv')]
    if not arquivos:
        raise FileNotFoundError(f'Nenhum .csv encontrado em {pasta}')
    return os.path.join(pasta, arquivos[0])


def ler_csv(caminho):

    colunas = list(pd.read_csv(caminho, nrows=0).columns)
    if 'DiscountDLC count' in colunas:
        i = colunas.index('DiscountDLC count')
        colunas[i:i + 1] = ['Discount', 'DLC count']
        return pd.read_csv(caminho, names=colunas, header=0)
    return pd.read_csv(caminho)


def explorar(df, titulo):

    print(f'\n===== {titulo} =====')
    print('Linhas e colunas:', df.shape)
    df.info()
    ausentes = df.isna().sum()
    print('\nValores ausentes:')
    print(ausentes[ausentes > 0].to_string() or 'nenhum')
    print('Linhas duplicadas:', df.duplicated().sum())


def preparar_dados(df):

    df = df[COLUNAS].rename(columns=NOMES)


    df['nome'] = df['nome'].str.strip()


    df = df.dropna(subset=['nome', 'data_lancamento', 'donos_estimados'])

    for coluna in ['desenvolvedoras', 'publicadoras', 'generos']:
        df[coluna] = df[coluna].fillna('Desconhecido')


    df = df.drop_duplicates(subset=['app_id'])


    df['data_lancamento'] = pd.to_datetime(
        df['data_lancamento'].str.strip(), format='mixed', errors='coerce')
    df = df.dropna(subset=['data_lancamento'])
    df['ano_lancamento'] = df['data_lancamento'].dt.year
    df['mes_lancamento'] = df['data_lancamento'].dt.month

    df['donos_min'] = df['donos_estimados'].str.extract(r'^(\d+)', expand=False)
    df['donos_max'] = df['donos_estimados'].str.extract(r'-\s*(\d+)', expand=False)
    df = df.dropna(subset=['donos_min', 'donos_max'])
    df['donos_min'] = df['donos_min'].astype(int)
    df['donos_max'] = df['donos_max'].astype(int)
    df = df.drop(columns=['donos_estimados'])

    df = df[df['preco_usd'] >= 0]
    df['nota_metacritic'] = df['nota_metacritic'].replace(0, np.nan)

    # Colunas novas
    df['gratuito'] = df['preco_usd'] == 0
    df['total_avaliacoes'] = (df['avaliacoes_positivas']
                              + df['avaliacoes_negativas'])
    df['pct_positivas'] = (df['avaliacoes_positivas']
                           / df['total_avaliacoes'] * 100).round(2)

    df['genero_principal'] = df['generos'].str.split(',').str[0].str.strip()

    return df


def main(csv_local=CSV_LOCAL):
    origem = csv_local or baixar_dataset()


    os.makedirs(PASTA, exist_ok=True)
    if os.path.abspath(origem) != os.path.abspath(ORIGINAL):
        shutil.copyfile(origem, ORIGINAL)

    bruto = ler_csv(ORIGINAL)
    explorar(bruto, 'DADOS ORIGINAIS')

    limpo = preparar_dados(bruto)
    explorar(limpo, 'DADOS PRÉ-PROCESSADOS')


    limpo.to_csv(SAIDA, index=False, encoding='utf-8-sig')
    print(f'\nSalvo em {SAIDA}')


if __name__ == '__main__':
    main()

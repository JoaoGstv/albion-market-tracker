import requests
import pandas as pd

# =========================
# CARREGA O ITEMS.JSON
# =========================

items = pd.read_json('items.json')

# Cria coluna apenas com nome PT-BR
items['nome_pt'] = items['LocalizedNames'].apply(
    lambda x: x.get('PT-BR', '').lower()
    if isinstance(x, dict)
    else ''
)

# =========================
# INPUTS
# =========================

busca = input("Pesquisar item: ").lower()

tier = input(
    '\nDigite o Tier: '
).upper()

enchant = input(
    '\nDigite o encantamento '
    '(0, 1, 2, 3 ou 4)\n => '
)

quality = input(
    '\nDigite a qualidade:\n'
    '[1] Normal\n'
    '[2] Bom\n'
    '[3] Excepcional\n'
    '[4] Excelente\n'
    '[5] Obra Prima\n => '
)

# =========================
# FILTRA ITEM
# =========================

resultado = items[
    (items['nome_pt'].str.contains(busca)) &
    (items['UniqueName'].str.startswith(tier))
]

# =========================
# VERIFICA RESULTADO
# =========================

if resultado.empty:
    print('\nNenhum item encontrado.')
    exit()

# =========================
# PEGA UNIQUE NAME
# =========================

unique_name = resultado.iloc[0]['UniqueName']

# Adiciona enchant
if enchant != '0':
    unique_name = f'{unique_name}@{enchant}'

print(f'\nItem encontrado: {unique_name}')

# =========================
# URL E PARAMS
# =========================

url_price = (
    f'https://www.albion-online-data.com/api/v2/stats/prices/{unique_name}.json'
)

params_price = {
    'qualities': quality
}

# =========================
# REQUEST
# =========================

response_price = requests.get(
    url_price,
    params=params_price
)

data_price = response_price.json()

# =========================
# DATAFRAME PRINCIPAL
# =========================

tabela_price = pd.DataFrame(data_price)

# =========================
# VERIFICA SE VEIO DADO
# =========================

if tabela_price.empty:
    print('\nNenhum dado de mercado encontrado.')
    exit()

# =========================
# MAPA DE QUALIDADE
# =========================

qualidades = {
    1: 'Normal',
    2: 'Bom',
    3: 'Excepcional',
    4: 'Excelente',
    5: 'Obra Prima'
}

# =========================
# CONVERTE QUALIDADE
# =========================

tabela_price['quality_nome'] = tabela_price['quality'].map(qualidades)

# =========================
# EXIBE RESULTADO
# =========================

print('\n===== MERCADO =====\n')

print(
    tabela_price[
        [
            'city',
            'quality_nome',
            'sell_price_min',
            'sell_price_max',
            'buy_price_max',
            'sell_price_min_date',
            'buy_price_max_date'
        ]
    ]
)
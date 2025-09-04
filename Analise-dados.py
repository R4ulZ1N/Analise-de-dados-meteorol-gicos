import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import folium
from folium.plugins import HeatMap

# Abrindo o arquivo e limpando-o antes da análise.
def carregar_e_limpar_dados(arquivo):
    df = pd.read_csv(arquivo)
    # Convertendo os tipos de dados, e tratando os erros.
    df["data_fundacao"] = pd.to_datetime(df["data_fundacao"], errors="coerce")
    df["altitude"] = pd.to_numeric(df["altitude"], errors="coerce")

    # Preenchendo os "NaN" na altitude para a média dela.
    df["altitude"] = df["altitude"].fillna(df["altitude"].mean())

    print("Dados Limpos:")
    print(df.head())

    return df

def analises_descritivas(df):
    # Principais Estatísticas
    print("Estatísticas:")
    print(df[["latitude", "longitude", "altitude"]].describe())

    # Contagem por município
    print("Contagem por Município:")
    contagem_muni = df.groupby("id_municipio")["estacao"].count().reset_index()
    contagem_muni.rename(columns={"estacao": "numero_de_estacoes"}, inplace=True)
    print(contagem_muni.head())
    
    return contagem_muni


# Criando mapa de calor e salvando em um arquivo html.
def criar_mapa_de_calor(df):
    mapa = folium.Map(location=[df['latitude'].mean(), df['longitude'].mean()], zoom_start=12)
    HeatMap(data=df[['latitude', 'longitude']].values).add_to(mapa)
    mapa.save("mapa_calor_estacoes.html")
    print("Mapa salvo!")

# Analisando a Evolução temporal das fundações das estações, por ano.
def evolucao_temporal(df):
    df["ano_fundacao"] = df["data_fundacao"].dt.year
    contagem_ano = df["ano_fundacao"].value_counts().sort_index()
    plt.figure(figsize=(8,5))
    contagem_ano.plot(kind='bar', color='skyblue', edgecolor="black")
    plt.title("Evolução da Criação das Estações por Ano", fontsize=16)
    plt.xlabel("Ano de Fundação", fontsize=12)
    plt.ylabel("Número de Estações", fontsize=12)
    plt.xticks(rotation=45, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.tight_layout()
    plt.savefig("Tabela_Evolução_Temporal.png")
    plt.show()

def main():
    df = carregar_e_limpar_dados("dados.csv")
    analises_descritivas(df)
    criar_mapa_de_calor(df)
    evolucao_temporal(df)
    print("Analise Concluida")

if __name__ == "__main__":
    main()
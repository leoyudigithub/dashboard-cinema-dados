import os
import matplotlib.pyplot as plt
import numpy as np
from src.obterDados import extrair_e_salvar
import pandas as pd
import streamlit as st

# Configuração de layout
st.set_page_config(page_title="Dashboard Cinema Global & Brasil", layout="wide")
plt.style.use("seaborn-v0_8-whitegrid")


# ==========================================
# CARREGAMENTO E LINK COM A EXTRAÇÃO
# ==========================================
@st.cache_data
def carregar_dados():
  if not os.path.exists("dados/filmes_tmdb.csv"):
    extrair_e_salvar()

  df = pd.read_csv("dados/filmes_tmdb.csv")

  # Cálculos financeiros
  df["Lucro"] = df["Bilheteria"] - df["Orçamento"]
  df["ROI (%)"] = ((df["Bilheteria"] - df["Orçamento"]) / df["Orçamento"]) * 100

  # Faixas de Orçamento
  bins = [0, 5_000_000, 20_000_000, 80_000_000, np.inf]
  labels = [
      "Baixo (< $5M)",
      "Médio ($5M - $20M)",
      "Alto ($20M - $80M)",
      "Blockbuster (> $80M)",
  ]
  df["Faixa de Orçamento"] = pd.cut(df["Orçamento"], bins=bins, labels=labels)

  return df


df = carregar_dados()

# ==========================================
# SIDEBAR (FILTROS E CONTROLES DE ESCALA)
# ==========================================
st.sidebar.header("Controles do Dashboard")

if st.sidebar.button("🔄 Atualizar Dados da API"):
  extrair_e_salvar()
  st.cache_data.clear()
  st.rerun()

paises = ["Todos"] + sorted(df["País de Origem"].dropna().unique().tolist())
pais_selecionado = st.sidebar.selectbox("Filtrar por País:", paises)

cortar_outliers = st.sidebar.checkbox(
    "Ocultar ROIs extremos (> 1000%)", value=True
)
filtrar_min_filmes = st.sidebar.checkbox(
    "Apenas países com mais de 10 filmes (Gráfico 4)", value=False
)

st.sidebar.divider()
st.sidebar.subheader("Ajuste de Escala (Gráficos 5 e 6)")
max_orcamento = st.sidebar.slider(
    "Orçamento Máximo (Milhões US$):", 50, 500, 350, step=25
)
max_popularidade = st.sidebar.slider(
    "Popularidade Máxima (TMDB):", 20, 500, 150, step=10
)

# Aplicação dos filtros gerais
df_filtrado = df.copy()
if pais_selecionado != "Todos":
  df_filtrado = df_filtrado[df_filtrado["País de Origem"] == pais_selecionado]

if cortar_outliers:
  df_filtrado = df_filtrado[df_filtrado["ROI (%)"] <= 1000]

# ==========================================
# TÍTULO E KPIs
# ==========================================
st.title("🎬 Economia e Recepção da Indústria Cinematográfica")
st.markdown(
    "Análise de rentabilidade (ROI), orçamento, avaliações do público e o"
    " cenário do cinema brasileiro."
)

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Filmes Analisados", len(df_filtrado))
kpi2.metric("Orçamento Médio", f"US$ {df_filtrado['Orçamento'].mean():,.0f}")
kpi3.metric("Bilheteria Média", f"US$ {df_filtrado['Bilheteria'].mean():,.0f}")
kpi4.metric("ROI Mediano", f"{df_filtrado['ROI (%)'].median():.1f}%")

st.divider()

# ==========================================
# GRÁFICOS EM MATPLOTLIB (GRID 2x3)
# ==========================================

# --- LINHA 1 ---
col1, col2 = st.columns(2)

# 1 - Orçamento x ROI (em faixas de orçamento)
with col1:
  st.subheader("1. Faixa de Orçamento x ROI Mediano")
  dados_g1 = df_filtrado.groupby("Faixa de Orçamento", observed=False)[
      "ROI (%)"
  ].median()

  fig1, ax1 = plt.subplots(figsize=(7, 4))
  barras1 = ax1.bar(
      dados_g1.index.astype(str),
      dados_g1.values,
      color=["#4C72B0", "#55A868", "#DD8452", "#8172B2"],
      edgecolor="black",
  )
  ax1.set_ylabel("ROI Mediano (%)")
  ax1.axhline(0, color="red", linestyle="--", linewidth=0.8)
  ax1.tick_params(axis="x", rotation=15)

  for barra in barras1:
    altura = barra.get_height()
    if not np.isnan(altura):
      ax1.annotate(
          f"{altura:.0f}%",
          xy=(barra.get_x() + barra.get_width() / 2, altura),
          xytext=(0, 3),
          textcoords="offset points",
          ha="center",  
          fontweight="bold",
      )
  st.pyplot(fig1)

# 2 - Gênero x ROI (usando explode para considerar todos os gêneros do filme)
with col2:
  st.subheader("2. Gênero x ROI Mediano (Top 10)")
  df_generos = df_filtrado.dropna(subset=["Gêneros"]).copy()
  df_generos["Gênero"] = df_generos["Gêneros"].str.split(", ")
  df_generos = df_generos.explode("Gênero")

  dados_g2 = (
      df_generos.groupby("Gênero")["ROI (%)"]
      .median()
      .sort_values(ascending=True)
      .tail(10)
  )

  fig2, ax2 = plt.subplots(figsize=(7, 4))
  ax2.barh(dados_g2.index, dados_g2.values, color="#2B5C8F", edgecolor="black")
  ax2.set_xlabel("ROI Mediano (%)")
  ax2.axvline(0, color="red", linestyle="--", linewidth=0.8)
  st.pyplot(fig2)

st.divider()

# --- LINHA 2 ---
col3, col4 = st.columns(2)

# 3 - Nota x Orçamento (em faixas de orçamento)
with col3:
  st.subheader("3. Faixa de Orçamento x Nota Média")
  dados_g3 = df_filtrado.groupby("Faixa de Orçamento", observed=False)[
      "Média de Votos"
  ].mean()

  fig3, ax3 = plt.subplots(figsize=(7, 4))
  barras3 = ax3.bar(
      dados_g3.index.astype(str),
      dados_g3.values,
      color="#E17C05",
      edgecolor="black",
  )
  ax3.set_ylabel("Nota Média (0 a 10)")
  ax3.set_ylim(0, 10)
  ax3.tick_params(axis="x", rotation=15)

  for barra in barras3:
    altura = barra.get_height()
    if not np.isnan(altura):
      ax3.annotate(
          f"{altura:.2f}",
          xy=(barra.get_x() + barra.get_width() / 2, altura),
          xytext=(0, 3),
          textcoords="offset points",
          ha="center",
          fontweight="bold",
      )
  st.pyplot(fig3)

# 4 - País de origem x ROI (com destaque para o Brasil)
with col4:
  st.subheader("4. País de Origem x ROI Mediano")
  df_paises = df[df["ROI (%)"] <= 1000] if cortar_outliers else df
  contagem = df_paises["País de Origem"].value_counts()

  if filtrar_min_filmes:
    paises_validos = contagem[contagem > 10].index
  else:
    paises_validos = contagem[contagem >= 2].index

  dados_g4 = (
      df_paises[df_paises["País de Origem"].isin(paises_validos)]
      .groupby("País de Origem")["ROI (%)"]
      .median()
      .sort_values(ascending=True)
  )

  if dados_g4.empty:
    st.info("Nenhum país atende ao critério de mais de 10 filmes na base atual.")
  else:
    cores_paises = [
        "#009c3b" if p == "Brasil" else "#7f8c8d" for p in dados_g4.index
    ]

    fig4, ax4 = plt.subplots(figsize=(7, 4))
    ax4.barh(
        dados_g4.index, dados_g4.values, color=cores_paises, edgecolor="black"
    )
    ax4.set_xlabel("ROI Mediano (%) - Brasil destacado em verde")
    ax4.axvline(0, color="red", linestyle="--", linewidth=0.8)
    st.pyplot(fig4)

st.divider()

# --- LINHA 3 ---
col5, col6 = st.columns(2)

# Filtra os outliers extremos e aplica a escala definida na barra lateral para não distorcer a linha de tendência
df_dispersao = df_filtrado[
    (df_filtrado["Orçamento"] <= max_orcamento * 1_000_000)
    & (df_filtrado["Popularidade"] <= max_popularidade)
].copy()

# 5 - Nota do público x Orçamento (Sem outliers e com escala ajustada)
with col5:
  st.subheader("5. Orçamento x Nota do Público")
  fig5, ax5 = plt.subplots(figsize=(7, 4))
  x5 = df_dispersao["Orçamento"] / 1_000_000
  y5 = df_dispersao["Média de Votos"]

  ax5.scatter(x5, y5, alpha=0.65, color="#4C72B0", edgecolors="white", s=50)
  if len(x5) > 1:
    z5 = np.polyfit(x5, y5, 1)
    p5 = np.poly1d(z5)
    x5_ord = np.sort(x5)
    ax5.plot(x5_ord, p5(x5_ord), "r--", linewidth=1.8, label="Tendência")
    ax5.legend()

  ax5.set_xlim(0, max_orcamento)
  ax5.set_ylim(4, 9.5)  # Zoom vertical na faixa real das avaliações
  ax5.set_xlabel("Orçamento (Milhões de US$)")
  ax5.set_ylabel("Nota Média (TMDB)")
  st.pyplot(fig5)

# 6 - Popularidade x Bilheteria (Escala reduzida para detalhar a dispersão)
with col6:
  st.subheader("6. Popularidade x Bilheteria")
  fig6, ax6 = plt.subplots(figsize=(7, 4))
  x6 = df_dispersao["Popularidade"]
  y6 = df_dispersao["Bilheteria"] / 1_000_000

  ax6.scatter(x6, y6, alpha=0.65, color="#55A868", edgecolors="white", s=50)
  if len(x6) > 1:
    z6 = np.polyfit(x6, y6, 1)
    p6 = np.poly1d(z6)
    x6_ord = np.sort(x6)
    ax6.plot(x6_ord, p6(x6_ord), "r--", linewidth=1.8, label="Tendência")
    ax6.legend()

  ax6.set_xlim(0, max_popularidade)
  ax6.set_xlabel("Índice de Popularidade (TMDB)")
  ax6.set_ylabel("Bilheteria (Milhões de US$)")
  st.pyplot(fig6)

# Tabela formatada no rodapé
with st.expander("📋 Ver Tabela de Dados Formatada"):
  st.dataframe(
      df_filtrado[[
          "Título",
          "País de Origem",
          "Gêneros",
          "Orçamento",
          "Bilheteria",
          "Lucro",
          "ROI (%)",
          "Média de Votos",
      ]].style.format({
          "Orçamento": "US$ {:,.2f}",
          "Bilheteria": "US$ {:,.2f}",
          "Lucro": "US$ {:,.2f}",
          "ROI (%)": "{:.1f}%",
          "Média de Votos": "{:.2f}",
      }),
      use_container_width=True,
  )
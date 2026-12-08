import streamlit as st
import pandas as pd
from pathlib import Path

# Configurações da página
st.set_page_config(
    page_title="Análise de Streaming",
    page_icon="📊",
    layout="wide"
)

# Caminho do arquivo CSV
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "streaming_data.csv"

# Carregamento dos dados
df = pd.read_csv(DATA_PATH)

# Barra lateral
st.sidebar.header("Filtros")
st.sidebar.caption("Personalize a visualização dos dados")

# Filtro por gênero
generos = ["Todos"] + sorted(df["genre"].unique())

genero_selecionado = st.sidebar.selectbox(
    "Selecione um gênero:",
    generos
)

# Aplicação do filtro
if genero_selecionado == "Todos":
    df_filtrado = df
else:
    df_filtrado = df[df["genre"] == genero_selecionado]

# Filtro por dispositivo
dispositivos = ["Todos"] + sorted(df["device"].unique())

dispositivo_selecionado = st.sidebar.selectbox(
    "Selecione um dispositivo:",
    dispositivos
)

# Aplicação do filtro por dispositivo
if dispositivo_selecionado != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["device"] == dispositivo_selecionado
    ]

# Título e descrição
st.title("Análise de Comportamento de Usuários em Streaming")

st.write(
    "Explore os dados de consumo, engajamento e preferências "
    "dos usuários de uma plataforma de streaming."
)

st.caption(
    "Os dados utilizados são simulados."
)

# Indicadores principais
st.subheader("Visão geral")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="Total de sessões",
        value=f"{len(df_filtrado):,}".replace(",", ".")
    )

with col2:
    st.metric(
        label="Usuários únicos",
        value=df_filtrado["user_id"].nunique()
    )

with col3:
    st.metric(
        label="Conclusão média",
        value=(
            f"{df_filtrado['completion_rate'].mean():.2f}%"
            if not df_filtrado.empty
            else "—"
        )
    )

with col4:
    st.metric(
        label="Alto engajamento",
        value=(df_filtrado["engagement_level"] == "Alto").sum()
    )

with col5:
    avaliacoes_ausentes = df_filtrado["rating"].isna().sum()

    percentual_ausente = (
        avaliacoes_ausentes / len(df_filtrado) * 100
        if len(df_filtrado) > 0
        else 0
    )

    st.metric(
        label="Avaliações ausentes",
        value=f"{percentual_ausente:.2f}%"
    )

# Gráfico de sessões por gênero
st.divider()

st.subheader("Distribuição de sessões por gênero")

sessoes_genero = df_filtrado["genre"].value_counts()

st.bar_chart(sessoes_genero)

# Organização dos gráficos em duas colunas
st.divider()

col1, col2 = st.columns(2)

# Gráfico de conclusão por dispositivo
with col1:
    st.subheader("Conclusão média por dispositivo")

    conclusao_dispositivo = (
        df_filtrado.groupby("device")["completion_rate"]
        .mean()
        .sort_values(ascending=False)
    )

    st.bar_chart(conclusao_dispositivo)

# Gráfico de níveis de engajamento
with col2:
    st.subheader("Níveis de engajamento")

    engajamento = df_filtrado["engagement_level"].value_counts()

    ordem_engajamento = ["Baixo", "Médio", "Alto"]

    engajamento = engajamento.reindex(
        ordem_engajamento,
        fill_value=0
    )

    st.bar_chart(engajamento)

# Evolução mensal das sessões
st.divider()

st.subheader("Evolução mensal das sessões")

# Criando uma cópia para a análise temporal
dados_temporais = df_filtrado.copy()

# Convertendo a coluna para datetime
dados_temporais["started_at"] = pd.to_datetime(
    dados_temporais["started_at"]
)

# Extraindo o ano e mês
dados_temporais["mes"] = (
    dados_temporais["started_at"]
    .dt.to_period("M")
    .astype(str)
)

# Contando as sessões por mês
sessoes_por_mes = dados_temporais.groupby("mes").size()

# Exibindo o gráfico
st.line_chart(sessoes_por_mes)

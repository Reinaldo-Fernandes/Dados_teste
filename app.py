import streamlit as st
import pandas as pd
import plotly.express as px

# --- Configuração da Página ---
st.set_page_config(
    page_title="Relatório de pesquisa sobre bem-estar auditivo",
    page_icon="📊",
    layout="wide",
)

# --- Criando um DataFrame a partir dos dados do relatório ---
# Como o arquivo CSV original é um relatório, vamos criar nosso próprio DataFrame.
dados_idade = {
    'Faixa Etária': ['18-25', '26-35', '36-45', '46-55', 'Mais de 55'],
    'Número de Participantes': [150, 200, 120, 80, 50],
    'Porcentagem': [25, 33.3, 20, 13.3, 8.3]
}
df = pd.DataFrame(dados_idade)

# --- Título do Dashboard ---
st.title('Dashboard de Análise de Saúde Auditiva')
st.markdown("Análise simplificada com dados de distribuição por faixa etária.")

# --- Exibindo os dados brutos ---
st.header('Dados Brutos')
st.write("Estes dados foram extraídos do relatório e organizados em uma tabela.")
st.dataframe(df)

# --- Criando um gráfico de barras ---
st.header('Gráfico de Distribuição por Faixa Etária')

# O gráfico agora usa as colunas 'Faixa Etária' e 'Número de Participantes'
fig = px.bar(
    df, 
    x='Faixa Etária', 
    y='Número de Participantes', 
    title='Distribuição de Participantes por Faixa Etária',
    labels={'Faixa Etária': 'Faixa Etária', 'Número de Participantes': 'Número de Participantes'},
    color='Faixa Etária' # Adiciona cores diferentes para cada barra
)
st.plotly_chart(fig, use_container_width=True)

# --- Criando um gráfico de pizza para a porcentagem ---
st.header('Gráfico de Proporção (%)')
fig_pie = px.pie(
    df, 
    values='Porcentagem', 
    names='Faixa Etária', 
    title='Proporção de Participantes por Faixa Etária',
    hole=0.4 # Adiciona um buraco para fazer um gráfico de rosca
)
fig_pie.update_traces(textinfo='percent+label') # Mostra porcentagem e rótulo no gráfico
st.plotly_chart(fig_pie, use_container_width=True)
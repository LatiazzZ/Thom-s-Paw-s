import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. Configuração da Página
st.set_page_config(
    page_title="Thom's Paws - Estratégia & Dados",
    page_icon="🐾",
    layout="wide"
)

# Estilização básica via Markdown para melhorar o visual
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    </style>
    """, unsafe_allow_html=True)

# Título e Header Principal
st.title("🐾 Thom's Paws: Business Intelligence & Inovação")
st.markdown("---")

# Definição das Abas
tab1, tab2, tab3, tab4 = st.tabs([
    "🎯 Visão Geral & RH ESG", 
    "🚚 Logística Sustentável", 
    "📊 Ciência de Dados", 
    "💡 Gestão Inovadora"
])

# --- ABA 1: VISÃO GERAL & RH NA AGENDA ESG ---
with tab1:
    st.header("O Desafio: Superando a 'Síndrome do Mais do Mesmo'")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Análise Estratégica")
        st.write("""
        Muitos petshops falham ao focar apenas no preço. Na Thom's Paws, a diferenciação ocorre através da 
        **Hiper-Segmentação** e do compromisso real com o **ESG (Environmental, Social, and Governance)**.
        """)
        
        st.info("💡 **Diferencial Competitivo:** Transmitir ao cliente que cada compra financia uma cadeia logística limpa e o bem-estar animal local.")
        
        st.subheader("Checklist de Diferenciação")
        check_branding = st.checkbox("Identidade Visual Disruptiva (Pet-Friendly & Eco-Chic)")
        check_model = st.checkbox("Modelo de Assinatura com Logística Reversa")
        check_niche = st.checkbox("Foco em Pets com Necessidades Especiais (Nicho)")
        
        if check_branding and check_model and check_niche:
            st.success("Caminho estratégico validado! Você está saindo da vala comum do mercado.")

    with col2:
        st.subheader("RH na Agenda ESG")
        st.markdown("""
        - **Treinamento Empático:** Funcionários como consultores de bem-estar.
        - **Diversidade:** Contratação inclusiva na comunidade local.
        - **Saúde Mental:** Programas de apoio aos tosadores e veterinários.
        """)

# --- ABA 2: LOGÍSTICA SUSTENTÁVEL ---
with tab2:
    st.header("Supply Chain & Eficiência Ambiental")
    
    col_l1, col_l2 = st.columns(2)
    
    with col_l1:
        st.subheader("Mapeamento de Fluxos Locais")
        fluxo_data = pd.DataFrame({
            "Tipo": ["Entrega de Bicicleta", "Moto Convencional", "Veículo Elétrico", "Retirada em Loja"],
            "Custo (R$)": [5, 15, 8, 0],
            "Emissão CO2 (g)": [0, 250, 20, 0]
        })
        st.table(fluxo_data)
        
    with col_l2:
        st.subheader("Custo Logístico vs Impacto")
        fig_log = px.scatter(fluxo_data, x="Custo (R$)", y="Emissão CO2 (g)", 
                             size="Custo (R$)", text="Tipo", color="Tipo",
                             title="Eficiência de Entrega")
        st.plotly_chart(fig_log, use_container_width=True)

    st.subheader("Identificação de Gargalos e Melhorias")
    with st.expander("Ver Análise de Rotas"):
        st.warning("⚠️ Gargalo detectado: Rotas de entregas via moto convencional geram 60% da nossa pegada de carbono.")
        st.write("""
        **Proposta de Melhoria:**
        1. Implementar 'Zonas de Entrega Verde' (Entregas via bike num raio de 3km).
        2. Substituir embalagens plásticas por bioplástico de amido de milho.
        """)

# --- ABA 3: CIÊNCIA DE DADOS & INTELIGÊNCIA ---
with tab3:
    st.header("Dashboard de Inteligência Competitiva")
    
    # Simulação de Dados
    data = {
        'Mes': ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun'],
        'CAC (R$)': [45, 42, 38, 35, 30, 28],
        'Rejeição (%)': [15, 14, 12, 10, 8, 7],
        'Cliques Preço Baixo (%)': [60, 55, 45, 30, 20, 15],
        'Brand Awareness (%)': [10, 15, 25, 40, 55, 70]
    }
    df = pd.DataFrame(data)
    
    # Métricas Principais
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("CAC Atual", "R$ 28,00", "-R$ 2,00")
    m2.metric("Brand Awareness", "70%", "+15%")
    m3.metric("Taxa de Rejeição", "7%", "-1%")
    m4.metric("Cliques 'Preço'", "15%", "-5%")

    st.subheader("Evolução dos Indicadores Estratégicos")
    fig_evol = px.line(df, x='Mes', y=['CAC (R$)', 'Brand Awareness (%)', 'Cliques Preço Baixo (%)'], 
                       markers=True, title="Transição de 'Loja de Preço' para 'Loja de Valor'")
    st.plotly_chart(fig_evol, use_container_width=True)
    
    st.success("📊 **Insight Automático:** A queda nos 'Cliques por Preço Baixo' aliada ao aumento do 'Brand Awareness' indica que o público agora busca a Thom's Paws pela marca e propósito, não apenas por promoção.")

# --- ABA 4: GESTÃO DE NEGÓCIOS INOVADORES ---
with tab4:
    st.header("Business Model Canvas: Inovação Thom's Paws")
    
    # Estrutura do Canvas usando colunas
    c1, c2, c3 = st.columns(3)
    
    with c1:
        with st.container():
            st.markdown("### 🤝 Parceiros Chave")
            st.caption("Ongs locais, fornecedores de eco-embalagens, apps de micro-logística.")
            
            st.markdown("### ⚙️ Atividades Chave")
            st.caption("Curadoria de produtos sustentáveis, Gestão de comunidade pet.")

    with c2:
        with st.container():
            st.markdown("### 💎 Proposta de Valor")
            st.info("**Experiência de Cuidado Consciente:** Não apenas produtos, mas uma jornada de consumo que regenera o meio ambiente e educa o tutor.")
            
            st.markdown("### 📱 Canais")
            st.caption("App Thom's, Totens em Condomínios, Entrega 'Last-Mile' Carbono Zero.")

    with c3:
        with st.container():
            st.markdown("### 👥 Segmentos de Clientes")
            st.caption("Tutores Geração Z e Millenials preocupados com sustentabilidade e praticidade.")
            
            st.markdown("### 💰 Fontes de Receita")
            st.caption("Assinaturas (SaaS), Venda de Produtos Premium, Taxa de Conveniência 'Eco'.")

    st.divider()
    st.subheader("Avaliação de Viabilidade Estratégica")
    viabilidade = st.slider("Grau de Prontidão da Inovação (0-100)", 0, 100, 75)
    
    if viabilidade > 70:
        st.balloons()
        st.success(f"Viabilidade em {viabilidade}%: O modelo é altamente escalável e resolve a falta de diferenciação.")
    else:
        st.warning("Ajuste os pilares de Logística para aumentar a viabilidade.")
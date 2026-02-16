# ============================================================
# 📊 TOP 3 ANALYZER - STREAMLIT VERSION
# Developed by Yassine MAHAMID
# ============================================================

import streamlit as st
import pandas as pd
import io

st.set_page_config(page_title="Top 3 Analyzer", layout="wide")

st.title("📊 Top 3 Analyzer")
st.markdown("Upload votre fichier Excel pour extraire les Top 3 par groupe (1 et 2)")

uploaded_file = st.file_uploader("📂 Charger votre fichier Excel", type=["xlsx"])

if uploaded_file is not None:
    
    df = pd.read_excel(uploaded_file, sheet_name=0)

    # Nettoyage
    if 'Unnamed: 1' in df.columns:
        df = df.drop(columns=['Unnamed: 1'])

    df['Unnamed: 2'] = (df['Unnamed: 2'] * 100).round(2)

    # Filtrer groupe 1 et 2
    filtered_df = df[df['Unnamed: 3'].isin([1, 2])]

    # Trier
    sorted_df = filtered_df.sort_values(by='Unnamed: 2', ascending=False)

    # TOP 3 GROUPE 1
    top1 = sorted_df[sorted_df['Unnamed: 3'] == 1].head(3)

    # TOP 3 GROUPE 2
    top2 = sorted_df[sorted_df['Unnamed: 3'] == 2].head(3)

    # Format pourcentage
    for dataframe in [top1, top2]:
        dataframe['Unnamed: 2'] = dataframe['Unnamed: 2'].map(
            lambda x: f"{x:.2f}".replace('.', ',')
        ) + " %"

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🏆 TOP 3 — Groupe 1")
        st.dataframe(top1, use_container_width=True)

    with col2:
        st.subheader("🥇 TOP 3 — Groupe 2")
        st.dataframe(top2, use_container_width=True)

    # Fusion pour export
    export_df = pd.concat([top1, top2])

    buffer = io.BytesIO()
    export_df.to_excel(buffer, index=False, engine='openpyxl')
    buffer.seek(0)

    st.download_button(
        label="📥 Télécharger le fichier Excel",
        data=buffer,
        file_name="top3_results.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

st.markdown("---")
st.markdown("### Smart Analytics Tool")
st.markdown("Developed by **Yassine MAHAMID** 🚀")

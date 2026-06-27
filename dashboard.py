import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

st.set_page_config(
    page_title="Dashboard Observabilidad — DUOC UC",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Dashboard de Observabilidad — Agente DUOC UC")
st.markdown("Monitoreo de métricas del agente conversacional basado en LangGraph + RAG")

@st.cache_data
def cargar_datos():
    try:
        df = pd.read_csv("agent_metrics.csv")
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df["respuesta_exitosa"] = df["respuesta_exitosa"].astype(str).str.strip().str.lower() == "true"
        df["herramienta_usada"] = df["herramienta_usada"].fillna("ninguna")
        df["error"] = df["error"].fillna("ninguno")
        return df
    except FileNotFoundError:
        st.error("❌ No se encontró agent_metrics.csv. Ejecuta primero el agente.")
        return None

df = cargar_datos()

if df is not None:

    st.subheader("📌 Resumen General")
    col1, col2, col3, col4 = st.columns(4)

    total = len(df)
    exitosas = df["respuesta_exitosa"].sum()
    latencia_prom = df["latencia_s"].mean()
    tokens_prom = df["tokens_estimados"].mean()
    tasa_error = ((total - exitosas) / total * 100) if total > 0 else 0

    col1.metric("Total de consultas", total)
    col2.metric("Latencia promedio", f"{latencia_prom:.2f}s")
    col3.metric("Tokens promedio", f"{tokens_prom:.0f}")
    col4.metric("Tasa de éxito", f"{(exitosas/total*100):.0f}%")

    st.divider()

    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("⏱️ Latencia por Consulta (segundos)")
        fig1, ax1 = plt.subplots(figsize=(7, 4))
        colores = ["#e74c3c" if l > 10 else "#3498db" for l in df["latencia_s"]]
        bars = ax1.bar(range(len(df)), df["latencia_s"], color=colores)
        ax1.set_xlabel("Consulta N°")
        ax1.set_ylabel("Latencia (s)")
        ax1.set_xticks(range(len(df)))
        ax1.set_xticklabels([f"C{i+1}" for i in range(len(df))])
        ax1.axhline(y=10, color="orange", linestyle="--", label="Umbral 10s")
        patch_normal = mpatches.Patch(color="#3498db", label="Normal (<10s)")
        patch_lento = mpatches.Patch(color="#e74c3c", label="Lento (>10s)")
        ax1.legend(handles=[patch_normal, patch_lento,
                            plt.Line2D([0], [0], color="orange",
                            linestyle="--", label="Umbral 10s")])
        ax1.set_facecolor("#f8f9fa")
        fig1.tight_layout()
        st.pyplot(fig1)

    with col_b:
        st.subheader("🔧 Uso de Herramientas")
        herramienta_counts = df["herramienta_usada"].value_counts()
        fig2, ax2 = plt.subplots(figsize=(7, 4))
        colores_pie = ["#2ecc71", "#3498db", "#e74c3c", "#f39c12"]
        wedges, texts, autotexts = ax2.pie(
            herramienta_counts.values,
            labels=herramienta_counts.index,
            autopct="%1.0f%%",
            colors=colores_pie[:len(herramienta_counts)],
            startangle=90
        )
        for text in autotexts:
            text.set_fontsize(12)
        ax2.set_facecolor("#f8f9fa")
        fig2.tight_layout()
        st.pyplot(fig2)

    st.divider()

    col_c, col_d = st.columns(2)

    with col_c:
        st.subheader("🔢 Tokens Estimados por Consulta")
        fig3, ax3 = plt.subplots(figsize=(7, 4))
        ax3.bar(range(len(df)), df["tokens_estimados"], color="#9b59b6")
        ax3.set_xlabel("Consulta N°")
        ax3.set_ylabel("Tokens estimados")
        ax3.set_xticks(range(len(df)))
        ax3.set_xticklabels([f"C{i+1}" for i in range(len(df))])
        ax3.axhline(y=df["tokens_estimados"].mean(), color="orange",
                   linestyle="--", label=f"Promedio: {tokens_prom:.0f}")
        ax3.legend()
        ax3.set_facecolor("#f8f9fa")
        fig3.tight_layout()
        st.pyplot(fig3)

    with col_d:
        st.subheader("📈 Distribución de Latencia")
        fig4, ax4 = plt.subplots(figsize=(7, 4))
        ax4.hist(df["latencia_s"], bins=8, color="#1abc9c", edgecolor="white")
        ax4.axvline(x=latencia_prom, color="red", linestyle="--",
                   label=f"Promedio: {latencia_prom:.2f}s")
        ax4.set_xlabel("Latencia (s)")
        ax4.set_ylabel("Frecuencia")
        ax4.legend()
        ax4.set_facecolor("#f8f9fa")
        fig4.tight_layout()
        st.pyplot(fig4)

    st.divider()

    st.subheader("📋 Registro Completo de Consultas")
    df_display = df[["timestamp", "consulta", "herramienta_usada",
                      "latencia_s", "tokens_estimados",
                      "error", "respuesta_exitosa"]].copy()
    df_display.columns = ["Timestamp", "Consulta", "Herramienta",
                          "Latencia (s)", "Tokens", "Error", "Exitosa"]
    st.dataframe(df_display, use_container_width=True)

    st.divider()
    st.subheader("⚠️ Anomalías Detectadas")
    anomalias = df[df["latencia_s"] > 10]
    if len(anomalias) > 0:
        st.warning(f"Se detectaron **{len(anomalias)} consultas** con latencia superior a 10 segundos.")
        st.dataframe(anomalias[["timestamp", "consulta", "latencia_s", "herramienta_usada"]],
                    use_container_width=True)
    else:
        st.success("✅ No se detectaron anomalías de latencia.")
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# --- Cargar datos ---
url = "https://datos.gob.cl/dataset/772f1357-edb4-4679-8a82-8a873f9f84c6/resource/65bea04a-062f-4aba-ad68-805040f9037c/download/establecimientos-de-optica.xlsx"
df = pd.read_excel(url)

# --- Título ---
st.title("Establecimientos de Óptica en Chile")
st.write("Datos obtenidos desde datos.gob.cl")

# --- Vista previa ---
st.subheader("Vista de datos")
st.dataframe(df.sample(20))  # muestra 20 filas aleatorias

# --- Filtro por región ---
if any(col.upper() == "REGIÓN" for col in df.columns):
    col_region = [c for c in df.columns if c.upper() == "REGIÓN"][0]
    regiones = df[col_region].dropna().unique()
    region_seleccionada = st.selectbox("Selecciona una región", regiones)

    df_filtrado = df[df[col_region] == region_seleccionada]
    st.write(f"Ópticas en la región seleccionada: {len(df_filtrado)}")

    # Slider para elegir cuántas filas mostrar
    n_filas = st.slider("Número de filas a mostrar", min_value=5, max_value=100, value=20)
    st.dataframe(df_filtrado.head(n_filas))

    # Botón para mostrar todo el dataset filtrado
    if st.button("Mostrar todos los datos filtrados"):
        st.dataframe(df_filtrado)

    # Botón para descargar CSV
    csv = df_filtrado.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Descargar datos filtrados en CSV",
        data=csv,
        file_name="opticas_filtradas.csv",
        mime="text/csv"
    )

    # --- Gráfico de comunas ---
    if any(col.upper() == "COMUNA" for col in df.columns):
        col_comuna = [c for c in df.columns if c.upper() == "COMUNA"][0]
        conteo_comuna = df_filtrado[col_comuna].value_counts().head(10)

        if st.checkbox("Mostrar gráfico de comunas"):
            tipo_grafico = st.selectbox("Selecciona tipo de gráfico", ["Barras", "Torta"])
            if tipo_grafico == "Barras":
                fig, ax = plt.subplots(figsize=(8,4))
                conteo_comuna.plot(kind="bar", ax=ax, color="skyblue")
                ax.set_title("Top 10 comunas con más ópticas")
                ax.set_xlabel("Comuna")
                ax.set_ylabel("Cantidad")
                plt.xticks(rotation=45)
                st.pyplot(fig)
            else:
                fig, ax = plt.subplots()
                conteo_comuna.plot(kind="pie", autopct="%1.1f%%", ax=ax)
                ax.set_ylabel("")  # ocultar etiqueta
                ax.set_title("Distribución de ópticas por comuna")
                st.pyplot(fig)
import streamlit as st
import google.generativeai as genai
from PIL import Image

# Configuración de la página
st.set_page_config(page_title="Iron Frame - Nico Coach", page_icon="🔥")

# Título y bienvenida
st.title("🔥 Iron Frame")
st.subheader("Objetivo: 71kg | Espalda Ancha | Panza Cero")

# Configurar la API Key de forma segura
api_key = st.sidebar.text_input("Introduce tu API Key de Gemini", type="password")

if api_key:
    genai.configure(api_key=api_key)
    
    # Selector de actividad del día
    actividad = st.selectbox("¿Qué hiciste hoy?", ["Solo caminar", "Fútbol", "Gimnasio (Pesas)", "Fútbol + Pesas", "Descanso"])
    pasos = st.number_input("¿Cuántos pasos llevas?", min_value=0, value=10000)

    # Cámara para la comida
    foto = st.camera_input("📷 Escanea tu comida, Tanque")

    if foto:
        img = Image.open(foto)
        st.image(img, caption="Analizando combustible...", use_column_width=True)
        
        # Modelo de IA
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        prompt = f"""
        Actúa como el mejor amigo y coach de Nico. 
        Contexto actual: Pesa 84kg, quiere llegar a 71kg definido.
        Hoy hizo: {actividad} y lleva {pasos} pasos.
        Analiza esta imagen y:
        1. Identifica los alimentos y estima macros (Proteína, Carbo, Grasa).
        2. Dime si encaja en su meta de 'panza cero' y 'espalda ancha'.
        3. Dale un mensaje motivador al estilo 'Iron Frame' (compañerismo y disciplina).
        """
        
        with st.spinner('Analizando con Iron Frame...'):
            response = model.generate_content([prompt, img])
            st.markdown("### 🎙️ Mensaje de tu Coach:")
            st.write(response.text)
else:
    st.warning("Por favor, introduce tu API Key en la barra lateral para activar el cerebro de la App.")

# Pie de página con progreso
st.sidebar.divider()
st.sidebar.write("📈 Progreso: 84.1kg -> 71kg")
st.sidebar.progress(20) # Iremos ajustando esto con código más adelante

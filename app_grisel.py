import streamlit as st
import datetime
import time

# Configuración de la página con estilo romántico
st.set_page_config(page_title="Feliz Cumpleaños mi Amor!", page_icon="🌹", layout="centered")

# Estilos CSS personalizados (Rojo pasión, corazones y elegancia)
st.markdown("""
    <style>
    .big-title {
        font-size:42px !important;
        font-weight: bold;
        color: #D32F2F; /* Rojo Pasión */
        text-align: center;
        text-shadow: 2px 2px 4px #0000001a;
        font-family: 'Georgia', serif;
    }
    .subtitle {
        font-size:20px !important;
        color: #5D4037;
        text-align: center;
        margin-bottom: 30px;
        font-style: italic;
    }
    .card-love {
        background-color: #FFEBEE; /* Fondo rosa suave romántico */
        padding: 25px;
        border-radius: 20px;
        border: 2px solid #FFCDD2;
        text-align: center;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.05);
    }
    </style>
""", unsafe_allow_html=True)

# Título Principal
st.markdown('<p class="big-title">🌹 Para el Amor de mi Vida 🌹</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Un detalle único para una mujer extraordinaria</p>', unsafe_allow_html=True)

# 1. CONTADOR REGRESIVO EMOCIONANTE
# Fecha del cumpleaños de Grisel: 20 de Enero de 2027
fecha_cumple = datetime.datetime(2027, 1, 20, 0, 0)
ahora = datetime.datetime.now()

if ahora < fecha_cumple:
    st.subheader("⏳ Cuenta regresiva para tus Dulces 20 de Enero...")
    diferencia = fecha_cumple - ahora
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Días restantes", value=f"{diferencia.days}")
    with col2:
        st.metric(label="Horas para celebrar", value=f"{int(diferencia.seconds // 3600)}")
    with col3:
        st.metric(label="Minutos de espera", value=f"{int((diferencia.seconds % 3600) // 60)}")
else:
    st.subheader("🎉 ¡LLEGÓ EL DÍA MÁS ESPERADO DEL AÑO! 🎉")

st.write("---")

# 2. EL MENSAJE SECRETO ENCRIPTADO
st.subheader("🔐 Tu Carta de Amor Sorpresa")
st.write("Introduce tu clave secreta (Tu fecha de cumpleaños en formato DDMMAAAA) para abrir mi corazón:")

# Clave de desbloqueo: 20012027 (o pon la de su año si prefieres, ej: 20011990)
password = st.text_input("Introduce el código secreto:", type="password")

if password == "20012027":
    # Efecto espectacular de celebración romántica (Estrellitas/Nieve que simulan magia)
    st.snow() 
    
    st.markdown("""
    <div class="card-love">
        <h3 style="color: #C2185B;">❤️ ¡TE AMO, GRISEL! ❤️</h3>
        <p style="font-size: 18px; color: #424242; line-height: 1.6;">
            <b>Mi Grisel hermosa</b>, hoy en tu cumpleaños quiero recordarte que eres el amor de mi vida 
            y la persona que ilumina cada uno de mis días. Compartir mi tiempo contigo es el regalo 
            más maravilloso que el universo me ha dado.<br><br>
            Este espacio lo programé pensando en ti, cuidando cada detalle, porque te mereces un mundo 
            lleno de magia, sorpresas y un amor infinito. Gracias por ser mi compañera, mi confidente 
            y mi felicidad entera.<br><br>
            ¡Que este nuevo año de vida te traiga puras bendiciones y sonrisas! Yo estaré aquí para 
            amarte y cuidarte siempre.<br><br>
            <b>Feliz Cumpleaños, mi reina. 👑🌹</b>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Canción nativa local para Grisel
    st.write("")
    st.subheader("🎵 Nuestra canción especial:")
    st.audio("cancion_grisel.mp3")

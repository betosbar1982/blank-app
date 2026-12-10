import streamlit as st
import datetime
import time

# Configuración de la página (estilo móvil/espectacular)
st.set_page_config(page_title="Feliz Cumpleaños Mi amor!", page_icon="✨", layout="centered")

# Estilos CSS personalizados para que se vea súper bonito y moderno
st.markdown("""
    <style>
    .big-title {
        font-size:45px !important;
        font-weight: bold;
        color: #FF69B4;
        text-align: center;
        text-shadow: 2px 2px 4px #0000001a;
        font-family: 'Helvetica Neue', sans-serif;
    }
    .subtitle {
        font-size:22px !important;
        color: #4A4A4A;
        text-align: center;
        margin-bottom: 30px;
    }
    .card {
        background-color: #FFF0F5;
        padding: 20px;
        border-radius: 15px;
        border: 2px dashed #FFB6C1;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Título Principal
st.markdown('<p class="big-title">✨ ¡Felices Dulces 16! ✨</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Un regalo especial de papá/mamá hecho con código 💖</p>', unsafe_allow_html=True)

# 1. CONTADOR DE TIEMPO INCREÍBLE
# Modifica el año, mes, día y hora exacta en la que nació para máxima precisión
fecha_nacimiento = datetime.datetime(2010, 12, 13, 8, 30) # Año, Mes, Día, Hora
ahora = datetime.datetime.now()
diferencia = ahora - fecha_nacimiento

st.subheader("⏰ El tiempo vuela...")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Días de pura alegría", value=f"{diferencia.days:,}")
with col2:
    st.metric(label="Horas iluminando vidas", value=f"{int(diferencia.total_seconds() // 3600):,}")
with col3:
    st.metric(label="Minutos siendo perfecta", value=f"{int(diferencia.total_seconds() // 60):,}")

st.write("---")

# 2. EL MENSAJE SECRETO ENCRIPTADO
st.subheader("🔐 Tu Mensaje Sorpresa")
st.write("Inserta la clave secreta (Tu fecha de cumpleaños en formato DDMMAAAA) para abrir tu regalo:")

# Clave de desbloqueo: 13122010
password = st.text_input("Introduce el código secreto:", type="password")

if password == "13122010":
     # Efecto espectacular de Lluvia de Confeti Profesional 🎉
    st.markdown("""
        <script src="https://jsdelivr.net"></script>
        <script>
            // Lanza una ráfaga inicial de confeti
            confetti({
                particleCount: 150,
                spread: 80,
                origin: { y: 0.6 }
            });
            // Lanza ráfagas continuas durante 3 segundos
            var duration = 3 * 1000;
            var end = Date.now() + duration;
            (function frame() {
                confetti({
                    particleCount: 5,
                    angle: 60,
                    spread: 55,
                    origin: { x: 0 }
                });
                confetti({
                    particleCount: 5,
                    angle: 120,
                    spread: 55,
                    origin: { x: 1 }
                });
                if (Date.now() < end) {
                    requestAnimationFrame(frame);
                }
            }());
        </script>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="card">
        <h3>🎉 ¡CÓDIGO CORRECTO, ABRIL! 🎉</h3>
        <p style="font-size: 18px; color: #333;">
            <b>Mi niña hermosa</b>, hoy cumples 16 años y no puedo creer lo rápido que pasa el tiempo. 
            Verte crecer, convertirte en una mujer inteligente, talentosa y de gran corazón 
            es el regalo más grande de mi vida.<br><br>
            Este pequeño espacio web lo programé pensando en ti, porque te mereces un mundo 
            lleno de magia, tecnología, música y muchísimo amor. ¡Nunca dejes de brillar ni de perseguir tus sueños!<br><br>
            <b>Te amo con todo mi corazón. 💕</b>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
# Canción de Billie Eilish en formato MP3 nativo
    st.subheader("🎵 Una canción para ti mi niña, espero te guste:")
    st.audio("musica.mp3", autoplay=True)

elif password != "":
    st.error("❌ Código incorrecto. ¡Pregúntale a tus papás si no te acuerdas de qué día naciste! 😉")

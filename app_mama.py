import streamlit as st
import datetime
import time

# Configuración de la página con estilo elegante para mamá
st.set_page_config(page_title="¡Feliz Cumpleaños Mamá!", page_icon="💝", layout="centered")

# Estilos CSS personalizados (Oro, elegancia y calidez)
st.markdown("""
    <style>
    .big-title {
        font-size:42px !important;
        font-weight: bold;
        color: #D4AF37; /* Oro Elegante */
        text-align: center;
        text-shadow: 1px 1px 3px #0000001a;
        font-family: 'Georgia', serif;
    }
    .subtitle {
        font-size:20px !important;
        color: #6D4C41;
        text-align: center;
        margin-bottom: 30px;
    }
    .card-mama {
        background-color: #FFFDE7; /* Amarillo/Crema muy suave y cálido */
        padding: 25px;
        border-radius: 20px;
        border: 2px dashed #D4AF37;
        text-align: center;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.05);
    }
    </style>
""", unsafe_allow_html=True)

# Título Principal
st.markdown('<p class="big-title">✨ Feliz Cumpleaños, Mami ✨</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Un detalle con todo mi amor para la reina de la casa</p>', unsafe_allow_html=True)

# 1. CONTADOR REGRESIVO PARA EL 1 DE ENERO
# Cambia el año a 2027 ya que hoy es diciembre de 2026
fecha_cumple = datetime.datetime(2027, 1, 1, 0, 0)
ahora = datetime.datetime.now()

if ahora < fecha_cumple:
    st.subheader("⏳ Cuenta regresiva para tu día especial, Mamá...")
    diferencia = fecha_cumple - ahora
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Días", value=f"{diferencia.days}")
    with col2:
        st.metric(label="Horas", value=f"{int(diferencia.seconds // 3600)}")
    with col3:
        st.metric(label="Minutos", value=f"{int((diferencia.seconds % 3600) // 60)}")
else:
    st.subheader("🎉 ¡FELIZ CUMPLE Y FELIZ AÑO NUEVO, MAMÁ! 🎉")

st.write("---")

# 2. LA CARTA SECRETA
st.subheader("🔐 Tu Mensaje Sorpresa")
st.write("Introduce tu clave secreta (Tu fecha de cumpleaños en formato DDMMAAAA) para abrir tu regalo:")

# Clave de desbloqueo (Ejemplo: 01011960. Cambia el año por el real de tu mamá)
password = st.text_input("Introduce el código secreto:", type="password")

if password == "01011960": # Recuerda cambiar 1960 por el año real de tu mamá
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
    
    # También dejamos los globos nativos para máxima fiesta
    st.balloons()
    
    st.markdown("""
    <div class="card-mama">
        <h3 style="color: #D4AF37;">💝 ¡TE AMO, MAMÁ CARMEN! 💝</h3>
        <p style="font-size: 18px; color: #4E342E; line-height: 1.6;">
            <b>Mamita linda</b>, hoy que comienza un nuevo año y que celebras una vuelta más al sol, 
            quiero darte las gracias por ser mi guía, mi apoyo incondicional y el pilar de mi vida.<br><br>
            Este espacio digital lo programé yo mismo pensando exclusivamente en ti. Es un pequeño 
            testimonio de lo mucho que te admiro y te amo. Te mereces toda la felicidad del mundo, 
            hoy y cada día de este año que comienza.<br><br>
            ¡Que Dios te llene de salud, bendiciones y muchas alegrías!<br><br>
            <b>¡Feliz Cumpleaños, Mamá! 🥂🎂</b>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Canción nativa local para Mamá Carmen
    st.write("")
    st.subheader("🎵 Una melodía especial para ti:")
    st.audio("cancion_mama.mp3", autoplay=True)

elif password != "":
    st.error("❌ Código incorrecto. 😉")
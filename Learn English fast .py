import streamlit as st
import time

st.set_page_config(page_title="Aprende Inglés", layout="centered")

st.title("📚 Aprende Inglés a tu manera")

# =========================
# ESTADOS INICIALES
# =========================
if "video_index" not in st.session_state:
    st.session_state.video_index = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

# =========================
# MENÚ PRINCIPAL
# =========================
menu = st.sidebar.selectbox(
    "Selecciona una sección:",
    ["Edutubers 🎥", "Libros 📖", "Quiz 🧠"]
)

# =========================
# 🎥 EDUTUBERS (PLAYLIST)
# =========================
if menu == "Edutubers 🎥":
    st.header("🎥 Playlist de Edutubers")

    playlist = [
        ("English Addict with Mr Steve", "https://www.youtube.com/watch?v=6WcG8nJz3mM"),
        ("BBC Learning English", "https://www.youtube.com/watch?v=G6n4c3p1H1E"),
        ("Speak English With Vanessa", "https://www.youtube.com/watch?v=8F0NYBBKczM"),
        ("Learn English with TV Series", "https://www.youtube.com/watch?v=Jz0zQZ8vZkM")
    ]

    nombre, url = playlist[st.session_state.video_index]

    st.subheader(f"Reproduciendo: {nombre}")
    st.video(url)

    # Botones
    col1, col2 = st.columns(2)

    with col1:
        if st.button("⏮ Anterior"):
            st.session_state.video_index = (st.session_state.video_index - 1) % len(playlist)
            st.rerun()

    with col2:
        if st.button("⏭ Siguiente"):
            st.session_state.video_index = (st.session_state.video_index + 1) % len(playlist)
            st.rerun()

    # Autoplay
    st.info("⏳ Reproducción automática activada (20 segundos por video)")
    time.sleep(20)
    st.session_state.video_index = (st.session_state.video_index + 1) % len(playlist)
    st.rerun()


# =========================
# 📖 LIBROS
# =========================
elif menu == "Libros 📖":
    st.header("📖 Libros para aprender inglés")

    libros = {
        "English Grammar in Use - Raymond Murphy": "Nivel intermedio, muy recomendado",
        "Essential Grammar in Use": "Nivel básico",
        "Oxford Practice Grammar": "Muy completo",
        "English Vocabulary in Use": "Ideal para vocabulario"
    }

    seleccion_libro = st.selectbox("Selecciona un libro:", list(libros.keys()))

    st.subheader(seleccion_libro)
    st.write(libros[seleccion_libro])


# =========================
# 🧠 QUIZ INTERACTIVO
# =========================
elif menu == "Quiz 🧠":
    st.header("🧠 Quiz de Inglés")

    quiz = [
        {
            "pregunta": "¿Qué significa 'apple'?",
            "opciones": ["Manzana", "Pera", "Plátano"],
            "respuesta": "Manzana"
        },
        {
            "pregunta": "¿Qué significa 'book'?",
            "opciones": ["Libro", "Mesa", "Silla"],
            "respuesta": "Libro"
        },
        {
            "pregunta": "¿Qué significa 'house'?",
            "opciones": ["Casa", "Carro", "Puerta"],
            "respuesta": "Casa"
        }
    ]

    # Si aún hay preguntas
    if st.session_state.current_question < len(quiz):

        q = quiz[st.session_state.current_question]

        st.subheader(f"Pregunta {st.session_state.current_question + 1}")
        st.write(q["pregunta"])

        respuesta_usuario = st.radio("Elige una opción:", q["opciones"])

        if st.button("Responder"):
            if respuesta_usuario == q["respuesta"]:
                st.success("¡Correcto! 🎉")
                st.session_state.score += 1
            else:
                st.error(f"Incorrecto 😢 La respuesta correcta es: {q['respuesta']}")

            st.session_state.current_question += 1
            time.sleep(1)
            st.rerun()

    else:
        # RESULTADO FINAL
        st.subheader("🏁 Resultado Final")
        st.write(f"Tu puntuación: {st.session_state.score} / {len(quiz)}")

        if st.session_state.score == len(quiz):
            st.success("🔥 ¡Perfecto! Nivel experto")
        elif st.session_state.score >= 2:
            st.info("👍 Buen trabajo")
        else:
            st.warning("💡 Sigue practicando")

        if st.button("🔄 Reiniciar Quiz"):
            st.session_state.score = 0
            st.session_state.current_question = 0
            st.rerun()
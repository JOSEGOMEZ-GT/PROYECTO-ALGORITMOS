# Proyecto Final – Juego en Python 
# Nombre: Jose Armando Gomez Jimenez
# Juego: Ahorcado
# Fecha: 25/10/2025 
# Carrera: Ingeniería en Sistemas

import streamlit as st
import random

def inicializar_juego():
    """Inicializa o reinicia el estado del juego"""
    palabras = ['algoritmos', 'ahorcado', 'arreglos', 'programacion', 'bucles','estructura','control']
    st.session_state.palabra = random.choice(palabras)
    st.session_state.adivinadas = set()
    st.session_state.intentos = 6                                                                                                   
    st.session_state.juego_activo = True
    st.session_state.pantalla_actual = "juego"

def mostrar_reglas():
    """Muestra las reglas del juego"""
    st.header(" Reglas del Ahorcado")
    st.write("""
    ### Cómo jugar:
    1. **Objetivo**: Adivinar la palabra secreta letra por letra
    2. **Intentos**: Tienes 6 intentos antes de perder
    3. **Aciertos**: Cada letra correcta se revela en la palabra
    4. **Errores**: Cada letra incorrecta reduce tus intentos
    5. **Victoria**: Adivina todas las letras antes de quedarte sin intentos
    
    ### Consejos:
    - Empieza con vocales comunes (A, E, I, O, U)
    - Piensa en palabras relacionadas con programación
    - ¡Cuidado con las letras que ya has intentado!
    """)
    
    if st.button(" Volver al Menú Principal"):
        st.session_state.pantalla_actual = "menu"

def mostrar_menu_principal():
    
    st.title(" Juego del Ahorcado")
    st.write("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Iniciar Partida", use_container_width=True):
            inicializar_juego()
    
    with col2:
        if st.button(" Ver Reglas", use_container_width=True):
            st.session_state.pantalla_actual = "reglas"
    
    with col3:
        if st.button(" Salir", use_container_width=True):
            st.stop()

def obtener_dibujos_ahorcado():

    return [
        """
          ------
          |    |
          |
          |
          |
          |
        -----
        """,
        """
          ------
          |    |
          |    O
          |
          |
          |
        -----
        """,
        """
          ------
          |    |
          |    O
          |    |
          |
          |
        -----
        """,
        """
          ------
          |    |
          |    O
          |   /|
          |
          |
        -----
        """,
        """
          ------
          |    |
          |    O
          |   /|\\
          |
          |
        -----
        """,
        """
          ------
          |    |
          |    O
          |   /|\\
          |   /
          |
        -----
        """,
        """
          ------
          |    |
          |    O
          |   /|\\
          |   / \\
          |
        -----
        """
    ]

def mostrar_estado_juego(palabra, adivinadas, intentos):
    
    col1, col2 = st.columns(2)
    
    
    with col1:
        dibujos = obtener_dibujos_ahorcado()
        intentos_restantes = intentos
        indice_dibujo = 6 - intentos_restantes
        indice_dibujo = min(max(indice_dibujo, 0), len(dibujos) - 1)
        st.code(dibujos[indice_dibujo], language=None)
    
    
    with col2:
        palabra_mostrada = ''.join([letra if letra in adivinadas else '_' for letra in palabra])
        st.header(f'Palabra: {" ".join(palabra_mostrada)}')
        st.write(f'**Intentos restantes:** {max(intentos, 0)}')
        st.write(f'**Letras adivinadas:** {", ".join(sorted(adivinadas)) if adivinadas else "ninguna"}')

def procesar_intento(letra, palabra, adivinadas):
    """Procesa un intento del usuario y retorna si fue correcto"""
    if letra in palabra and letra not in adivinadas:
        return True, f'✅ ¡Correcto! La letra "{letra}" está en la palabra'
    elif letra not in adivinadas:
        return False, f'❌ La letra "{letra}" no está en la palabra'
    else:
        return None, f'⚠️ La letra "{letra}" ya fue intentada'

def verificar_ganador(palabra, adivinadas):
    """Verifica si el jugador ha ganado"""
    return all(letra in adivinadas for letra in palabra)

def verificar_perdedor(intentos):
    """Verifica si el jugador ha perdido"""
    return intentos <= 0

def mostrar_resultado_final(palabra, adivinadas, intentos):
    """Muestra el resultado final del juego"""
    if verificar_ganador(palabra, adivinadas):
        st.balloons()
        st.success(f'🎉 ¡Ganaste! La palabra era: {palabra}')
    elif verificar_perdedor(intentos):
        st.error(f'💀 Perdiste. La palabra era: {palabra}')
    
    st.info("💡 El juego ha terminado. Presiona 'Volver al Menú' para jugar otra vez.")
    
    if st.button(" Volver al Menú Principal"):
        st.session_state.pantalla_actual = "menu"

def ejecutar_juego():
    
    st.title(' Juego del Ahorcado')
    
   
    palabra = st.session_state.palabra
    adivinadas = st.session_state.adivinadas
    intentos = st.session_state.intentos
    juego_activo = st.session_state.juego_activo
    
   
    mostrar_estado_juego(palabra, adivinadas, intentos)
    
    
    if juego_activo:
        letra = st.text_input('Ingresa una letra:', max_chars=1, key="input_letra").lower()
        
        if letra and letra.isalpha() and letra not in adivinadas:
            es_correcto, mensaje = procesar_intento(letra, palabra, adivinadas)
            
            if es_correcto is not None:  
                adivinadas.add(letra)
                st.session_state.adivinadas = adivinadas
                
                if not es_correcto:
                    st.session_state.intentos -= 1
                    st.error(mensaje)
                else:
                    st.success(mensaje)
        
        if verificar_ganador(palabra, adivinadas) or verificar_perdedor(intentos):
            st.session_state.juego_activo = False
    
    if not juego_activo:
        mostrar_resultado_final(palabra, adivinadas, intentos)


if 'pantalla_actual' not in st.session_state:
    st.session_state.pantalla_actual = "menu"

if st.session_state.pantalla_actual == "menu":
    mostrar_menu_principal()
elif st.session_state.pantalla_actual == "reglas":
    mostrar_reglas()
elif st.session_state.pantalla_actual == "juego":
    ejecutar_juego()
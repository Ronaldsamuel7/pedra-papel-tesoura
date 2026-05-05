import streamlit as st
import random
st.title('Pedra, Papel, Tesoura')
usuario = st.selectbox('Escolha sua jogada', ['Pedra', 'Papel', 'Tesoura'])
opcoes = ['Pedra', 'Papel', 'Tesoura']
computador = random.choice(opcoes)
if st.button('Jogar'):
    st.write(f'Computador escolheu: {computador}')
    if usuario == computador:
        st.write('Empate!')
    elif (usuario == 'Pedra' and computador == 'Tesoura') or (usuario == 'Papel' and computador == 'Pedra') or (usuario == 'Tesoura' and computador == 'Papel'):
        st.write('Você venceu!')
    else:
        st.write('Computador venceu!')
    

import streamlit as st

def Update(cursor, conexao):
    st.write("Atualizar o peso de um aluno:")

    aluno = st.text_input('Digite o nome do aluno:')

    peso = st.number_input('Informe o novo peso do aluno (kg):', min_value=0.0, step=0.01, format="%.2f")

    if st.button('Atualizar Aluno'):
        if aluno and peso > 0:
            comando = 'UPDATE alunos SET peso = %s WHERE nome = %s'
            cursor.execute(comando, (peso, aluno))
            conexao.commit()
            st.success(f'O peso do aluno {aluno} foi atualizado para {peso:.2f} kg.')
        else:
            st.error("Por favor, insira um nome de aluno válido e um peso maior que zero.")

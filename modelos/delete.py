import streamlit as st

from modelos.read import tabela_alunos

def Delete(cursor, conexao):
    ver_lista = st.radio('Você deseja ver a lista de alunos antes de apagar?', ('Sim', 'Não'))

    if ver_lista == 'Sim':
        df = tabela_alunos(cursor)

        if not df.empty:
            st.write("Lista de Alunos:")
            st.dataframe(df, hide_index=True)
        else:
            st.write("Nenhum aluno encontrado.")

    opcao = st.selectbox("Escolha um critério para exclusão:", ["Selecione", "ID", "Nome"])

    if opcao == "ID":
        id_aluno = st.text_input('Informe o ID que deseja apagar:')
        if st.button('Deletar por ID'):
            if id_aluno:
                comando = 'DELETE FROM alunos WHERE id = %s;'
                cursor.execute(comando, (id_aluno,))
                conexao.commit()
                st.success('Aluno com ID deletado com sucesso.')
            else:
                st.error('Por favor, insira um ID válido.')

    elif opcao == "Nome":
        nome_aluno = st.text_input('Informe o nome que deseja apagar:')
        if st.button('Deletar por Nome'):
            if nome_aluno:
                comando = 'DELETE FROM alunos WHERE nome = %s;'
                cursor.execute(comando, (nome_aluno,))
                conexao.commit()
                st.success('Aluno com nome deletado com sucesso.')
            else:
                st.error('Por favor, insira um nome válido.')
    else:
        st.warning('Por favor, selecione uma opção válida para exclusão.')

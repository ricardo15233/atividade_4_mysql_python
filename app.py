import streamlit as st
import mysql.connector

from modelos.create import Create
from modelos.read import Read
from modelos.update import Update
from modelos.delete import Delete

conexao = mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password='',
    database='cadastro'
)

cursor = conexao.cursor()

def main():
    st.title("Sistema de Cadastro de Alunos")
    
    menu = ['Cadastrar Novo Aluno', 'Consultar Alunos', 'Editar Cadastro', 'Remover Aluno', 'Sair']
    choice = st.sidebar.selectbox("Escolha uma opção", menu)
    
    if choice == 'Cadastrar Novo Aluno':
        st.subheader("Cadastrar Novo Aluno")
        Create(cursor, conexao)
        
    elif choice == 'Consultar Alunos':
        st.subheader("Consultar Alunos")
        Read(cursor, conexao)
        
    elif choice == 'Editar Cadastro':
        st.subheader("Editar Cadastro")
        opcao = st.radio("Deseja ver a lista antes de atualizar?", ('Sim', 'Não'))
        
        if opcao == 'Sim':
            Read(cursor, conexao)
            Update(cursor, conexao)
        else:
            Update(cursor, conexao)
    
    elif choice == 'Remover Aluno':
        st.subheader("Remover Aluno")
        Delete(cursor, conexao)
        
    elif choice == 'Sair':
        st.write("Programa encerrado.")
        st.stop()

if __name__ == '__main__':
    main()

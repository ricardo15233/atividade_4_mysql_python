import streamlit as st
import pandas as pd

COLUNAS = {
    'id': 'ID',
    'nome': 'Nome',
    'profissao': 'Profissão',
    'nascimento': 'Nascimento',
    'sexo': 'Sexo',
    'peso': 'Peso',
    'altura': 'Altura',
    'nacionalidade': 'Nacionalidade',
    'cursopreferido': 'Curso Preferido',
}


def tabela_alunos(cursor):
    """Busca os alunos e devolve um DataFrame com cabeçalhos legíveis e datas DD/MM/AAAA."""
    cursor.execute('SELECT * FROM alunos')
    colunas = [c[0] for c in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=colunas)
    df['nascimento'] = pd.to_datetime(df['nascimento']).dt.strftime('%d/%m/%Y')
    return df.rename(columns=COLUNAS)


def Read(cursor, conexao):
    st.write("Relatório de Alunos Matriculados")
    df = tabela_alunos(cursor)
    if df.empty:
        st.write("Nenhum aluno encontrado.")
    else:
        st.dataframe(df, hide_index=True)

# Relatório de Erros: Sistema de Cadastro de Alunos

**Data:** 02/12/2026
**Escopo:** `app.py`, `modelos/*.py`, `cursos_alunos.sql`

## Resumo

O código Python não tem erro de sintaxe (compila sem problemas). Ele não funciona por quatro motivos:

1. As bibliotecas `streamlit` e `mysql-connector-python` não estão instaladas no `venv`.
2. Os comandos SQL estão quebrados ou apontam para a tabela errada (`produto`, que não existe, em vez de `alunos`).
3. O script SQL depende de uma tabela `cursos` que não está no arquivo.
4. Os módulos foram copiados de um sistema de **produtos** e não correspondem às colunas da tabela `alunos`.

---

## 1. Ambiente / execução

| # | Problema | Onde | Correção |
|---|---|---|---|
| 1.1 | O `venv` só tem o `pip` instalado. Faltam `streamlit` e `mysql-connector-python`, então o app quebra no `import` (`ModuleNotFoundError`). | `venv/` | `venv\Scripts\pip install streamlit mysql-connector-python pandas` |
| 1.2 | Um app Streamlit não roda com `python app.py`. | execução | `streamlit run app.py` (abre no navegador) |
| 1.3 | A conexão usa o banco `cadastro`, mas o `.sql` não tem `CREATE DATABASE` nem `USE`. Se o banco não existir: `Unknown database 'cadastro'`. | `app.py:13` / `.sql` | Criar o banco `cadastro` e importar o `.sql` dentro dele |

## 2. Banco de dados (`cursos_alunos.sql`)

| # | Problema | Linha | Correção |
|---|---|---|---|
| 2.1 | O `ALTER TABLE ... FOREIGN KEY ... REFERENCES cursos(idcurso)` falha porque a tabela `cursos` não é criada no arquivo. Só há o comentário "Mantenha a criação da tabela cursos...". | 89–96 | Incluir o `CREATE TABLE cursos` e os `INSERT`s dela **antes** do `ALTER TABLE` |
| 2.2 | Os valores de `cursopreferido` vão de 1 a 29. Todos precisam existir em `cursos.idcurso`, senão a FK falha. | 25–85 | Conferir se a tabela `cursos` tem os IDs de 1 a 29 |
| 2.3 | O `CREATE TABLE cursos` precisa usar o mesmo engine/charset e o mesmo tipo `int` em `idcurso`. | — | Usar `ENGINE=InnoDB`, `idcurso int` como PK |

## 3. Erros no código Python

### `modelos/create.py`
| # | Problema | Linha |
|---|---|---|
| 3.1 | **SQL inválido:** `'INSERT INTO VALUES (%s, %s)'`. Falta o nome da tabela e das colunas, o que gera erro de sintaxe no MySQL. | 12 |
| 3.2 | Pede "nome do produto" e "preço", mas a tabela `alunos` não tem coluna de preço. Os campos precisam ser os de aluno (nome, profissão, nascimento, sexo, peso, altura, nacionalidade, curso preferido). | 4–8 |

Exemplo de correção:
```python
comando = ("INSERT INTO alunos (nome, profissao, nascimento, sexo, peso, altura, nacionalidade, cursopreferido) "
           "VALUES (%s, %s, %s, %s, %s, %s, %s, %s)")
cursor.execute(comando, (nome, profissao, nascimento, sexo, peso, altura, nacionalidade, curso))
```

### `modelos/read.py`
| # | Problema | Linha |
|---|---|---|
| 3.3 | Mostra "Listando todos os produtos" (texto errado, item 1 do PDF). | 4 |
| 3.4 | `st.write(resultado)` mostra tuplas cruas, sem cabeçalho. O PDF pede um `pandas.DataFrame` com `st.dataframe()` e as datas em DD/MM/AAAA. | 8 |
| 3.5 | Usa f-string sem necessidade (`f'SELECT * FROM alunos'`). | 5 |

Exemplo de correção:
```python
import pandas as pd
cursor.execute("SELECT * FROM alunos")
colunas = [c[0] for c in cursor.description]
df = pd.DataFrame(cursor.fetchall(), columns=colunas)
df["nascimento"] = pd.to_datetime(df["nascimento"]).dt.strftime("%d/%m/%Y")
st.dataframe(df)
```

### `modelos/update.py`
| # | Problema | Linha |
|---|---|---|
| 3.6 | **Tabela errada:** `UPDATE produto SET preco ...`. A tabela `produto` e a coluna `preco` não existem, então dá `Table 'cadastro.produto' doesn't exist`. | 12 |
| 3.7 | **SQL Injection:** o comando é montado com f-string usando o texto digitado pelo usuário. Use parâmetros `%s`. | 12 |
| 3.8 | `number_input(min_value=0, step=1)` só aceita inteiros, então não serve para peso/altura. | 8 |

### `modelos/delete.py`
| # | Problema | Linha |
|---|---|---|
| 3.9 | `SELECT * FROM produto` e `DELETE FROM produto`: a tabela `produto` não existe (o certo é `alunos`). | 7, 23 |
| 3.10 | **SQL inválido:** `'DELETE %s;'`. Faltam `FROM alunos WHERE nome = %s`. | 34 |
| 3.11 | A mensagem de sucesso aparece mesmo quando nenhuma linha foi apagada. Verifique `cursor.rowcount`. | 26, 37 |
| 3.12 | Os textos falam em "produto". | 4, 12, 26, 37 |

### `app.py`
| # | Problema | Linha |
|---|---|---|
| 3.13 | Os títulos do menu e dos subheaders estão em inglês ("Create", "Read"...). O PDF pede "Cadastrar Novo Aluno", "Consultar Alunos", "Editar Cadastro" e "Remover Aluno". | 21–44 |
| 3.14 | A conexão é aberta no topo do módulo, então o Streamlit cria uma conexão nova a cada interação. Recomendado usar `@st.cache_resource`. | 9–16 |
| 3.15 | Falta `modelos/__init__.py`. Funciona no Python 3 como namespace package, mas é boa prática incluir. | — |

---

## 4. Ordem recomendada de correção

1. Instalar as dependências no `venv` (1.1).
2. Corrigir o `.sql` (criar `cursos` antes da FK) e importar no banco `cadastro` (1.3, 2.1).
3. Corrigir o SQL de `create.py`, `update.py` e `delete.py`: trocar `produto` por `alunos` e completar as queries (3.1, 3.6, 3.9, 3.10).
4. Trocar as f-strings em SQL por parâmetros (3.7).
5. Aplicar as melhorias do PDF: textos, títulos, DataFrame e datas (3.3, 3.4, 3.13).
6. Rodar com `streamlit run app.py`.

## Não verificado

- Se o banco `cadastro` e a tabela `alunos` já existem no MySQL do XAMPP. O cliente `mysql` travou pedindo senha, então não foi possível consultar.
- O app não foi executado, porque as dependências não estão instaladas.

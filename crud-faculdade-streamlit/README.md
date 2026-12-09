# 🎓 Sistema de Cadastro de Alunos da Faculdade (CRUD com Streamlit)

Projeto da disciplina de Programação — CRUD com **dicionário**, **lista**, **arquivos** e interface web feita com a biblioteca **Streamlit**.

## 👥 Equipe

- Nome do integrante 1
- Nome do integrante 2
- (adicione os demais, de 2 a 5 alunos)

## 1. Tema escolhido

Escolhemos criar um **sistema de cadastro de alunos de uma faculdade**. A secretaria consegue matricular alunos, consultar, alterar dados, excluir cadastros e ver um relatório de quantos alunos existem em cada curso. Tudo fica salvo em arquivo, então os dados não se perdem ao fechar o programa. Para a interface, usamos o **Streamlit**, que transforma o código Python em uma página web.

## 2. O que o sistema faz (CRUD)

| Letra | Operação | Página no menu lateral | Função no código |
|-------|----------|------------------------|------------------|
| **C** | Create (criar) | Cadastrar aluno | `pagina_cadastrar()` |
| **R** | Read (ler) | Listar alunos / Buscar aluno | `pagina_listar()` e `pagina_buscar()` |
| **U** | Update (atualizar) | Atualizar aluno | `pagina_atualizar()` |
| **D** | Delete (excluir) | Excluir aluno | `pagina_excluir()` |

Extra: **Relatório por curso** (`pagina_relatorio()`), com gráfico de barras.

Dados de cada aluno: matrícula (gerada automaticamente), nome, curso, período e e-mail.

## 3. Como executar

Requisito: Python 3.8 ou superior.

```bash
pip install -r requirements.txt
streamlit run app.py
```

O navegador abre sozinho (normalmente em `http://localhost:8501`). O arquivo `alunos.json` é criado automaticamente no primeiro cadastro.

## 4. Explicação de todos os processos

### Estruturas de dados
- **Dicionário:** a chave é a **matrícula** e o valor é outro dicionário com os dados do aluno.

  ```python
  {
      "2026001": {"nome": "Maria Silva", "curso": "Administração", "periodo": 3, "email": "maria@email.com"}
  }
  ```
  Usamos dicionário porque buscar, alterar e excluir por matrícula é direto: `alunos[matricula]`.
- **Lista:** a constante `CURSOS` guarda os cursos oferecidos e alimenta a caixa de seleção (`st.selectbox`), o que evita erro de digitação.

### Arquivos (JSON)
- `carregar_dados()`: abre `alunos.json` com `json.load()`. Se o arquivo não existe ou está corrompido, começa com dicionário vazio.
- `salvar_dados()`: depois de cada cadastro, alteração ou exclusão, grava o dicionário com `json.dump()`.

### Como o Streamlit funciona
- A cada clique ou digitação, o Streamlit **executa o `app.py` de novo, do começo ao fim**. Por isso, os dados são lidos do arquivo a cada execução em `main()`.
- `st.sidebar.radio` cria o menu lateral. Um dicionário (`paginas`) liga o nome de cada opção à função da página.
- `st.form` e `st.form_submit_button` agrupam os campos e só enviam quando o usuário clica no botão.
- `st.text_input`, `st.selectbox` e `st.number_input` são os campos de entrada.
- `st.dataframe` mostra tabelas, `st.metric` mostra o total e `st.bar_chart` desenha o gráfico.
- `st.success`, `st.error`, `st.warning` e `st.info` mostram mensagens coloridas.
- `st.session_state` guarda a mensagem de sucesso entre um recarregamento e outro, e `st.rerun()` recarrega a página para a lista refletir a mudança.

### Matrícula automática
`gerar_matricula()` monta a matrícula com o **ano atual + número sequencial de 3 dígitos** (ex.: `2026001`). Ela pega a maior sequência do ano e soma 1, então nunca repete, mesmo depois de excluir alunos.

### Validação
A função `validar()` confere se:
- o nome não está vazio, tem **apenas letras** (aceita acentos, espaço, hífen, apóstrofo e ponto) e tem **nome e sobrenome** (`nome_so_tem_letras()`); espaços sobrando são removidos por `limpar_nome()`;
- o e-mail tem `@` e um ponto depois dele;
- o e-mail não pertence a outro aluno (ao atualizar, o próprio aluno é ignorado).

O período só aceita números de 1 a 12 (limite do `st.number_input`). Para excluir, é preciso marcar a caixa de confirmação.

### Listagem e relatório
- `montar_tabela()` converte o dicionário em linhas e ordena por nome com `sorted()`.
- O relatório usa um dicionário auxiliar como contador: `contagem[curso] = contagem.get(curso, 0) + 1`.

## 5. Dificuldades encontradas

> ✏️ **Equipe: troquem por suas dificuldades reais.** Exemplos do que costuma acontecer:

- Entender que o Streamlit roda o código inteiro a cada interação.
- Usar `st.session_state` para mostrar a mensagem depois do `st.rerun()`.
- Preencher o formulário de atualização com os dados do aluno escolhido.
- Gerar matrículas que não se repetem depois de excluir um aluno.
- Impedir que o campo de nome aceitasse números e símbolos.
- Usar o GitHub pela primeira vez (`git add`, `commit`, `push`).

## 6. Uso de Inteligência Artificial

> ✏️ **Equipe: preencham com honestidade o que realmente usaram.**

- **IA utilizada:** Claude (Anthropic)
- **No que ajudou:** gerar a estrutura inicial do código, sugerir validações, adaptar o sistema para o Streamlit e organizar este README.
- **O que nós fizemos:** testamos o programa, lemos e entendemos cada função, escolhemos o tema e os cursos e preparamos a apresentação.

## 7. Estrutura do repositório

```
crud-faculdade-streamlit/
├── app.py             # código do sistema
├── requirements.txt   # bibliotecas necessárias
├── alunos.json        # criado automaticamente (dados)
└── README.md          # este arquivo
```

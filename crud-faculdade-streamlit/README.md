# Sistema de Universidade: Cadastro de Alunos

**Disciplina:** Lógica e Algoritmos de Programação
**Equipe:** Rikelme, Lucas, Jovitor, Gabriel e João de Deus

## 1. Sobre o projeto
Sistema para **gerenciar o cadastro de alunos** de uma universidade. O tema foi escolhido por votação da equipe.

## 2. Objetivo
Aplicar na prática os conceitos de **CRUD, funções, dicionários e arquivos**.

## 3. Funcionalidades
- **Cadastrar:** registra um novo aluno.
- **Consultar:** exibe os alunos cadastrados.
- **Alterar:** atualiza os dados de um aluno.
- **Excluir:** remove um cadastro.

## 4. Tecnologias
- **Python:** linguagem do sistema.
- **Streamlit:** interface web.
- **json:** leitura e gravação dos dados em arquivo.
- **datetime:** tratamento de datas e horários.

## 5. Armazenamento
Durante a execução, os dados são organizados em **dicionários**. Para não se perderem ao fechar o sistema, são salvos em **arquivos JSON**.

## 6. Processo
1. O usuário escolhe a operação na interface.
2. Informa os dados do aluno.
3. O sistema atualiza o dicionário.
4. A alteração é gravada no arquivo JSON.

## 7. Como executar
```bash
pip install streamlit
streamlit run app.py
```

## 8. Uso de Inteligência Artificial
A equipe usou o **Claude**, que auxiliou na **montagem do código** e, em parte, no **planejamento do projeto**.

## 9. Dificuldades
- Enfrentamos dificuldade em relação a decisao do crud alem da modelagem de como seria ele 
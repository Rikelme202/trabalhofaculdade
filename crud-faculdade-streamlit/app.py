"""
Sistema de Cadastro de Alunos de uma Faculdade (CRUD) - versão Streamlit
------------------------------------------------------------------------
Conceitos usados: dicionário, lista, funções, condicionais, laços,
arquivos (JSON) e a biblioteca Streamlit (interface web).

Como executar:
    pip install streamlit
    streamlit run app.py

Estrutura dos dados (dicionário principal):
{
    "2026001": {
        "nome": "Maria Silva",
        "curso": "Administração",
        "periodo": 3,
        "email": "maria@email.com"
    }
}
A chave é a MATRÍCULA (texto) e o valor é outro dicionário com os dados do aluno.
"""

import json
import os
from datetime import date

import streamlit as st

ARQUIVO = "alunos.json"

# Lista de cursos oferecidos (aparece numa caixa de seleção)
CURSOS = [
    "Análise e Desenvolvimento de Sistemas",
    "Tecnologia em Inteligência Artificial",
    "Administração",
    "Enfermagem",
    "Direito",
]


# ---------------------------------------------------------------
# ARQUIVOS: carregar e salvar
# ---------------------------------------------------------------
def carregar_dados():
    """Lê o arquivo JSON e devolve um dicionário. Se não existir, devolve vazio."""
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as arq:
                return json.load(arq)
        except json.JSONDecodeError:
            st.warning("Arquivo corrompido. Começando com cadastro vazio.")
    return {}


def salvar_dados(alunos):
    """Grava o dicionário no arquivo JSON."""
    with open(ARQUIVO, "w", encoding="utf-8") as arq:
        json.dump(alunos, arq, ensure_ascii=False, indent=4)


# ---------------------------------------------------------------
# FUNÇÕES AUXILIARES
# ---------------------------------------------------------------
def email_valido(email):
    """Verificação simples: precisa ter @ e um ponto depois do @."""
    return "@" in email and "." in email.split("@")[-1] and " " not in email


def email_ja_existe(alunos, email, ignorar=None):
    """Confere se o e-mail já pertence a outro aluno."""
    for matricula, dados in alunos.items():
        if matricula != ignorar and dados["email"].lower() == email.lower():
            return True
    return False


def limpar_nome(nome):
    """Remove espaços sobrando (começo, fim e duplicados no meio)."""
    return " ".join(nome.split())


def nome_so_tem_letras(nome):
    """Aceita apenas letras (com acento), espaço, hífen, apóstrofo e ponto."""
    for caractere in nome:
        if not (caractere.isalpha() or caractere in " -'."):
            return False
    return True


def validar(alunos, nome, email, ignorar=None):
    """Devolve uma mensagem de erro (texto) ou None se estiver tudo certo."""
    nome = limpar_nome(nome)
    if not nome:
        return "O nome não pode ficar vazio."
    if not nome_so_tem_letras(nome):
        return "O nome deve ter apenas letras (sem números ou símbolos)."
    if len(nome.split()) < 2:
        return "Digite o nome completo (nome e sobrenome)."
    if not email_valido(email.strip()):
        return "E-mail inválido (exemplo: nome@email.com)."
    if email_ja_existe(alunos, email.strip(), ignorar):
        return "Já existe um aluno com esse e-mail."
    return None


def gerar_matricula(alunos):
    """Cria a matrícula no formato ANO + sequência de 3 dígitos (ex.: 2026001)."""
    ano = str(date.today().year)
    sequencias = [int(m[4:]) for m in alunos if m.startswith(ano)]
    proxima = max(sequencias) + 1 if sequencias else 1
    return f"{ano}{proxima:03d}"


def avisar_e_recarregar(texto):
    """Guarda uma mensagem de sucesso e recarrega a página para atualizar os dados."""
    st.session_state["mensagem"] = texto  # session_state guarda dados entre recarregamentos
    st.rerun()


def montar_tabela(alunos, matriculas=None):
    """Transforma o dicionário em uma lista de linhas para mostrar na tabela."""
    if matriculas is None:
        matriculas = list(alunos)
    linhas = []
    for matricula in matriculas:
        dados = alunos[matricula]
        linhas.append(
            {
                "Matrícula": matricula,
                "Nome": dados["nome"],
                "Curso": dados["curso"],
                "Período": dados["periodo"],
                "E-mail": dados["email"],
            }
        )
    return sorted(linhas, key=lambda linha: linha["Nome"].lower())


def rotulo_aluno(alunos, matricula):
    """Texto mostrado nas caixas de seleção de aluno."""
    return f"{matricula} - {alunos[matricula]['nome']}"


# ---------------------------------------------------------------
# CRUD (uma função para cada página)
# ---------------------------------------------------------------
def pagina_cadastrar(alunos):
    """CREATE: matricula um novo aluno."""
    st.subheader("➕ Cadastrar aluno")
    with st.form("form_cadastro"):
        nome = st.text_input("Nome completo")
        curso = st.selectbox("Curso", CURSOS)
        periodo = st.number_input("Período", min_value=1, max_value=12, value=1, step=1)
        email = st.text_input("E-mail")
        enviado = st.form_submit_button("Cadastrar")

    if enviado:
        erro = validar(alunos, nome, email)
        if erro:
            st.error(erro)
        else:
            matricula = gerar_matricula(alunos)
            alunos[matricula] = {
                "nome": limpar_nome(nome),
                "curso": curso,
                "periodo": int(periodo),
                "email": email.strip(),
            }
            salvar_dados(alunos)
            avisar_e_recarregar(f"Aluno cadastrado! Matrícula: {matricula}")


def pagina_listar(alunos):
    """READ: mostra todos os alunos em ordem alfabética."""
    st.subheader("📋 Alunos cadastrados")
    if not alunos:
        st.info("Nenhum aluno cadastrado ainda.")
        return
    st.metric("Total de alunos", len(alunos))
    st.dataframe(montar_tabela(alunos), hide_index=True)


def pagina_buscar(alunos):
    """READ: procura alunos por parte do nome ou pela matrícula."""
    st.subheader("🔍 Buscar aluno")
    termo = st.text_input("Digite o nome (ou parte) ou a matrícula").strip().lower()
    if not termo:
        return

    encontrados = [
        matricula
        for matricula, dados in alunos.items()
        if termo in dados["nome"].lower() or termo == matricula
    ]
    if encontrados:
        st.dataframe(montar_tabela(alunos, encontrados), hide_index=True)
    else:
        st.warning("Nenhum aluno encontrado.")


def pagina_atualizar(alunos):
    """UPDATE: altera os dados de um aluno existente."""
    st.subheader("✏️ Atualizar aluno")
    if not alunos:
        st.info("Nenhum aluno cadastrado ainda.")
        return

    matricula = st.selectbox(
        "Escolha o aluno",
        list(alunos),
        format_func=lambda m: rotulo_aluno(alunos, m),
    )
    aluno = alunos[matricula]
    indice_curso = CURSOS.index(aluno["curso"]) if aluno["curso"] in CURSOS else 0

    # A chave (key) inclui a matrícula para os campos mudarem quando troca de aluno
    with st.form(f"form_atualizar_{matricula}"):
        nome = st.text_input("Nome completo", value=aluno["nome"], key=f"nome_{matricula}")
        curso = st.selectbox("Curso", CURSOS, index=indice_curso, key=f"curso_{matricula}")
        periodo = st.number_input(
            "Período", min_value=1, max_value=12, value=int(aluno["periodo"]),
            step=1, key=f"periodo_{matricula}",
        )
        email = st.text_input("E-mail", value=aluno["email"], key=f"email_{matricula}")
        enviado = st.form_submit_button("Salvar alterações")

    if enviado:
        erro = validar(alunos, nome, email, ignorar=matricula)
        if erro:
            st.error(erro)
        else:
            alunos[matricula] = {
                "nome": limpar_nome(nome),
                "curso": curso,
                "periodo": int(periodo),
                "email": email.strip(),
            }
            salvar_dados(alunos)
            avisar_e_recarregar("Cadastro atualizado.")


def pagina_excluir(alunos):
    """DELETE: remove um aluno após confirmação."""
    st.subheader("🗑️ Excluir aluno")
    if not alunos:
        st.info("Nenhum aluno cadastrado ainda.")
        return

    matricula = st.selectbox(
        "Escolha o aluno",
        list(alunos),
        format_func=lambda m: rotulo_aluno(alunos, m),
    )
    st.warning(f"Você vai excluir: {alunos[matricula]['nome']}")
    confirmar = st.checkbox("Sim, tenho certeza")

    if st.button("Excluir"):
        if confirmar:
            nome = alunos[matricula]["nome"]
            del alunos[matricula]
            salvar_dados(alunos)
            avisar_e_recarregar(f"Aluno '{nome}' excluído.")
        else:
            st.error("Marque a caixa de confirmação antes de excluir.")


def pagina_relatorio(alunos):
    """Extra: conta quantos alunos existem em cada curso."""
    st.subheader("📊 Alunos por curso")
    if not alunos:
        st.info("Nenhum aluno cadastrado ainda.")
        return

    contagem = {}
    for dados in alunos.values():
        curso = dados["curso"]
        contagem[curso] = contagem.get(curso, 0) + 1

    st.bar_chart(contagem)
    for curso, quantidade in contagem.items():
        st.write(f"**{curso}:** {quantidade} aluno(s)")


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
def main():
    st.set_page_config(page_title="Cadastro da Faculdade", page_icon="🎓")
    st.title("🎓 Cadastro de Alunos da Faculdade")

    # Mostra a mensagem guardada antes do recarregamento (se houver)
    if "mensagem" in st.session_state:
        st.success(st.session_state.pop("mensagem"))

    paginas = {
        "Cadastrar aluno": pagina_cadastrar,
        "Listar alunos": pagina_listar,
        "Buscar aluno": pagina_buscar,
        "Atualizar aluno": pagina_atualizar,
        "Excluir aluno": pagina_excluir,
        "Relatório por curso": pagina_relatorio,
    }

    escolha = st.sidebar.radio("Menu", list(paginas))
    alunos = carregar_dados()
    paginas[escolha](alunos)


main()

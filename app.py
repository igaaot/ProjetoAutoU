import streamlit as st
import re

# NLP
import nltk
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer

# PDF
from pypdf import PdfReader

# ML
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Configuração da página
# -------------------------------------------------
st.set_page_config(
    page_title="Classificador de E-mails | AutoU",
    layout="wide"
)

# Setup NLTK (evita erros em ambientes limpos)
# ------------------------------------
try:
    stop_words = set(stopwords.words("portuguese"))
except LookupError:
    nltk.download("stopwords")
    nltk.download("rslp")
    stop_words = set(stopwords.words("portuguese"))

stemmer = RSLPStemmer()


# Funções de texto
# ------------------------------------
def tratar_texto(texto: str) -> str:
    texto = texto.lower()
    texto = re.sub(r"[^a-záéíóúàâêôãõç\s]", " ", texto)
    palavras = texto.split()

    palavras = [
        stemmer.stem(p)
        for p in palavras
        if p not in stop_words and len(p) > 2
    ]

    return " ".join(palavras)


# Modelo (treinado e simples)
# ----------------------------------
@st.cache_resource
def carregar_modelo():
    textos_produtivos = [
        "erro no sistema",
        "não consigo acessar a plataforma",
        "problema no pagamento",
        "me ajuda com login",
        "sistema fora do ar",
        "instabilidade hoje",
        "preciso de suporte",
        "meu acesso foi bloqueado",
        "erro ao enviar formulário",
        "dúvida sobre funcionamento",
        "chamado sem resposta",
        "falha no upload",
        "problema técnico recorrente",
        "não consigo gerar relatório",
    ]

    textos_improdutivos = [
        "bom dia",
        "boa tarde",
        "boa noite",
        "obrigado pela ajuda",
        "parabéns pelo trabalho",
        "feliz natal",
        "feliz ano novo",
        "mensagem informativa",
        "comunicado geral",
        "newsletter",
        "email automático",
        "apenas para conhecimento",
        "feedback positivo",
        "elogio à equipe",
    ]

    textos = textos_produtivos + textos_improdutivos
    labels = (
        ["Produtivo"] * len(textos_produtivos) +
        ["Improdutivo"] * len(textos_improdutivos)
    )

    textos_processados = [tratar_texto(t) for t in textos]

    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=1
    )

    X = vectorizer.fit_transform(textos_processados)

    modelo = MultinomialNB()
    modelo.fit(X, labels)

    return vectorizer, modelo

vectorizer, modelo = carregar_modelo()


# Classificação
# ----------------------------
def classificar_email(texto):
    texto_proc = tratar_texto(texto)
    X = vectorizer.transform([texto_proc])

    categoria = modelo.predict(X)[0]
    confianca = modelo.predict_proba(X)[0].max()

    return categoria, confianca


# Palavras-chave relevantes
# ------------------------------
def extrair_palavras_chave(texto, top=5):
    texto_proc = tratar_texto(texto)
    X = vectorizer.transform([texto_proc])

    nomes = vectorizer.get_feature_names_out()
    valores = X.toarray()[0]

    indices = valores.argsort()[-top:][::-1]
    return [nomes[i] for i in indices if valores[i] > 0]

# Resposta sugerida
# ------------------------------------
def gerar_resposta(categoria):
    if categoria == "Produtivo":
        return (
            "Olá,\n\n"
            "Recebemos sua mensagem e ela já foi encaminhada para análise. "
            "Assim que possível, retornamos com uma resposta.\n\n"
            "Equipe AutoU"
        )

    return (
        "Olá,\n\n"
        "Agradecemos o contato. No momento, esta mensagem não exige nenhuma ação.\n\n"
        "Equipe AutoU"
    )


# Leitura de PDF
# ----------------------------------
def ler_pdf(arquivo):
    reader = PdfReader(arquivo)
    texto = ""

    for pagina in reader.pages:
        texto += pagina.extract_text() or ""

    return texto.strip()


# Header
# -----------------------------------
col_logo, col_title = st.columns([1, 8])

with col_logo:
    st.image("logo.png", width=120)

with col_title:
    st.title("📧 Classificador de E-mails")
    st.caption("Leitura, classificação e sugestão de resposta — AutoU")

st.divider()

# Interface
# ------------------------------------
modo = st.radio(
    "Forma de entrada do e-mail",
    ["Texto manual", "Upload (.txt ou .pdf)"]
)

texto_email = ""

if modo == "Texto manual":
    texto_email = st.text_area(
        "Cole o conteúdo do e-mail abaixo",
        height=220
    )
else:
    arquivo = st.file_uploader(
        "Envie um arquivo",
        type=["txt", "pdf"]
    )

    if arquivo:
        if arquivo.name.endswith(".pdf"):
            texto_email = ler_pdf(arquivo)
        else:
            texto_email = arquivo.read().decode("utf-8")

        st.success("Arquivo carregado com sucesso.")

# Ação
# --------------------------------------
if st.button("⚡ Classificar e-mail"):
    if not texto_email.strip():
        st.warning("Insira um texto válido para análise.")
    else:
        categoria, confianca = classificar_email(texto_email)
        palavras = extrair_palavras_chave(texto_email)

        if categoria == "Produtivo":
            st.success(f"📌 Categoria: {categoria}")
        else:
            st.info(f"📌 Categoria: {categoria}")

        st.subheader("💬 Resposta sugerida")
        st.write(gerar_resposta(categoria))

        st.subheader("📊 Detalhes da análise")
        st.write(f"**Confiança do modelo:** {confianca:.2%}")
        st.write("**Palavras-chave:**", ", ".join(palavras))

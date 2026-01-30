import streamlit as st
import re

# =========================
# NLP
# =========================
import nltk
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer

nltk.download("stopwords")
nltk.download("rslp")

# =========================
# PDF
# =========================
from pypdf import PdfReader

# =========================
# ML
# =========================
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# =========================
# CONFIG STREAMLIT
# =========================
st.set_page_config(
    page_title="Classificador de E-mails | AutoU",
    layout="wide"
)

# =========================
# NLP SETUP
# =========================
stop_words = set(stopwords.words("portuguese"))
stemmer = RSLPStemmer()

def preprocessar(texto):
    texto = texto.lower()
    texto = re.sub(r"[^a-záéíóúàâêôãõç\s]", " ", texto)
    tokens = texto.split()
    tokens = [
        stemmer.stem(t)
        for t in tokens
        if t not in stop_words and len(t) > 2
    ]
    return " ".join(tokens)

# =========================
# MODELO
# =========================
@st.cache_resource
def carregar_modelo():

    textos_produtivos = [
        "preciso de ajuda com erro no sistema",
        "status da minha solicitação",
        "problema no pagamento",
        "pedido de suporte técnico",
        "erro ao acessar a plataforma",
        "dúvida sobre atualização do sistema",
        "meu acesso está bloqueado",
        "não consigo enviar o formulário",
        "sistema fora do ar",
        "instabilidade na aplicação",
        "solicito verificação do chamado",
        "quando meu problema será resolvido",
        "necessito suporte urgente",
        "erro ao realizar login",
        "falha no processamento",
        "problema técnico recorrente",
        "solicitação de ajuste no cadastro",
        "pedido de correção de dados",
        "necessário retorno sobre ticket",
        "chamado aberto sem resposta",
        "reclamação sobre funcionalidade",
        "erro crítico identificado",
        "falha na integração",
        "não recebi retorno do suporte",
        "problema ao gerar relatório",
        "dúvida sobre funcionalidade",
        "erro no upload de arquivo",
        "problema operacional",
        "solicitação de suporte"
    ]

    textos_improdutivos = [
        "bom dia",
        "boa tarde equipe",
        "boa noite a todos",
        "parabéns pelo excelente trabalho",
        "feliz natal",
        "feliz ano novo",
        "agradeço pela atenção",
        "muito obrigado",
        "mensagem automática",
        "email de confirmação",
        "aviso informativo",
        "apenas para conhecimento",
        "mensagem institucional",
        "comunicado geral",
        "newsletter mensal",
        "email de boas vindas",
        "feedback positivo",
        "elogio à equipe",
        "mensagem de cortesia",
        "cumprimentos",
        "saudações",
        "informação sem ação",
        "mensagem genérica",
        "comunicado interno",
        "aviso de feriado",
        "boas festas",
        "email promocional",
        "mensagem informativa"
    ]

    textos = textos_produtivos + textos_improdutivos
    labels = (
        ["Produtivo"] * len(textos_produtivos) +
        ["Improdutivo"] * len(textos_improdutivos)
    )

    textos_proc = [preprocessar(t) for t in textos]

    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=1
    )

    X = vectorizer.fit_transform(textos_proc)

    modelo = MultinomialNB()
    modelo.fit(X, labels)

    return vectorizer, modelo

vectorizer, modelo = carregar_modelo()

def classificar_email(texto):
    texto_proc = preprocessar(texto)
    X = vectorizer.transform([texto_proc])
    categoria = modelo.predict(X)[0]
    confianca = max(modelo.predict_proba(X)[0])
    return categoria, confianca

# =========================
# PALAVRAS-CHAVE
# =========================
def palavras_relevantes(texto, top=5):
    texto_proc = preprocessar(texto)
    X = vectorizer.transform([texto_proc])
    feature_names = vectorizer.get_feature_names_out()
    valores = X.toarray()[0]
    indices = valores.argsort()[-top:][::-1]
    return [feature_names[i] for i in indices if valores[i] > 0]

# =========================
# RESPOSTA AUTOMÁTICA
# =========================
def resposta(categoria):
    if categoria == "Produtivo":
        return (
            "Olá,\n\n"
            "Recebemos sua solicitação e ela foi encaminhada para a equipe responsável. "
            "Em breve retornaremos com um posicionamento.\n\n"
            "Atenciosamente,\nEquipe AutoU"
        )
    return (
        "Olá,\n\n"
        "Agradecemos o contato. Esta mensagem não requer ação no momento.\n\n"
        "Atenciosamente,\nEquipe AutoU"
    )

# =========================
# PDF
# =========================
def ler_pdf(arquivo):
    reader = PdfReader(arquivo)
    texto = ""
    for p in reader.pages:
        texto += p.extract_text() or ""
    return texto.strip()

# =========================
# HEADER
# =========================
col_logo, col_title = st.columns([1, 8])

with col_logo:
    st.image("logo.png", width=130)

with col_title:
    st.title("📧 Classificador Inteligente de E-mails")
    st.caption("Automação de leitura, classificação e resposta — AutoU")

st.divider()

# =========================
# UI
# =========================
modo = st.radio(
    "Entrada do e-mail",
    ["Texto manual", "Upload (.txt ou .pdf)"]
)

texto = ""

if modo == "Texto manual":
    texto = st.text_area("Cole o conteúdo do e-mail", height=220)
else:
    arq = st.file_uploader("Envie o arquivo", type=["txt", "pdf"])
    if arq:
        if arq.name.endswith(".pdf"):
            texto = ler_pdf(arq)
        else:
            texto = arq.read().decode("utf-8")
        st.success("Arquivo carregado com sucesso")

# =========================
# PROCESSAMENTO
# =========================
if st.button("⚡ Classificar"):
    if not texto.strip():
        st.warning("Insira um texto válido.")
    else:
        categoria, conf = classificar_email(texto)
        keywords = palavras_relevantes(texto)

        if categoria == "Produtivo":
            st.success(f"📌 Categoria: {categoria}")
        else:
            st.info(f"📌 Categoria: {categoria}")

        st.subheader("💬 Resposta Automática")
        st.write(resposta(categoria))

        st.subheader("📊 Detalhes")
        st.write(f"**Confiança do modelo:** {conf:.2%}")
        st.write("🔎 **Palavras-chave:**", ", ".join(keywords))

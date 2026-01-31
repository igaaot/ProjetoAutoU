# 📧 Classificador de E-mails com IA – AutoU

Este projeto foi desenvolvido como parte de um desafio técnico para a **AutoU**.  
O objetivo é automatizar a leitura e classificação de e-mails, separando mensagens que exigem ação daquelas que não exigem, além de sugerir respostas automáticas.

A aplicação busca reduzir o tempo gasto com a triagem manual de e-mails em ambientes corporativos que lidam com alto volume diário de mensagens.

---

## 🎯 Objetivo

- Classificar e-mails como **Produtivos** ou **Improdutivos**
- Sugerir automaticamente uma resposta adequada para cada tipo de e-mail
- Disponibilizar a solução através de uma interface web simples e intuitiva

---

## 📂 Categorias de Classificação

### 📌 Produtivo
E-mails que exigem alguma ação ou resposta, como:
- Solicitações de suporte
- Dúvidas sobre sistemas
- Relato de erros técnicos
- Acompanhamento de chamados

### 📌 Improdutivo
E-mails que não exigem ação imediata, como:
- Mensagens de agradecimento
- Felicitações
- Comunicados gerais
- Informações institucionais

---

## ⚙️ Tecnologias Utilizadas

- **Python**
- **Streamlit** – interface web
- **NLTK** – pré-processamento de texto
- **Scikit-learn** – TF-IDF e Naive Bayes
- **PyPDF** – leitura de arquivos PDF
- **Render** – hospedagem da aplicação

---

## 🧠 Como funciona a solução

1. O usuário insere o texto do e-mail manualmente ou faz upload de um arquivo `.txt` ou `.pdf`.
2. O texto passa por um pré-processamento utilizando técnicas de NLP:
   - Remoção de stopwords
   - Limpeza de caracteres especiais
   - Stemming das palavras
3. O conteúdo é transformado em vetores utilizando **TF-IDF**.
4. Um modelo **Naive Bayes** realiza a classificação do e-mail.
5. O sistema sugere automaticamente uma resposta baseada no resultado.
6. A interface exibe a classificação, a confiança do modelo e palavras-chave relevantes.

---

## 🌐 Aplicação Online

A aplicação está hospedada em um ambiente gratuito no **Render** e pode ser acessada pelo link abaixo:

🔗 **LINK DA APLICAÇÃO:**  
(https://projetoautou.onrender.com)

> Observação: em ambientes gratuitos, a aplicação pode levar alguns segundos para iniciar caso esteja off.

---

## ▶️ Executar o projeto localmente

```
git clone https://github.com/igaaot/ProjetoAutoU.git
cd ProjetoAutoU
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 Estrutura do Projeto

ProjetoAutoU/
│
├── app.py
├── requirements.txt
├── README.md
├── logo.png
├── utils.py
└── .gitignore

---

## 🎥 Vídeo Demonstrativo

Foi gravado um vídeo de **3 a 5 minutos** apresentando a solução, demonstrando o funcionamento da aplicação e explicando as decisões técnicas adotadas durante o desenvolvimento.

🔗 **LINK DO VÍDEO:**  
(cole aqui o link do YouTube)

---

## 📝 Considerações Finais

O projeto atende aos requisitos propostos no desafio, com foco em simplicidade, clareza e usabilidade.

A solução pode ser facilmente expandida no futuro para novas funcionalidades, melhorias no modelo de classificação ou integração com outras ferramentas.

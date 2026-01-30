# 📧 Classificador Inteligente de E-mails — AutoU

## 📌 Visão Geral

Este projeto apresenta uma **aplicação web para classificação automática de e-mails**, desenvolvida como solução para empresas que lidam com **alto volume de comunicações diárias**, especialmente no setor financeiro.

A aplicação utiliza **Inteligência Artificial e Processamento de Linguagem Natural (NLP)** para:

- Classificar e-mails como **Produtivos** ou **Improdutivos**
- Sugerir **respostas automáticas adequadas**
- Automatizar tarefas repetitivas, **otimizando o tempo da equipe operacional**

O contexto e a proposta da solução estão alinhados com a missão da **AutoU**, focada em automação inteligente de processos.

---

## 🎯 Objetivo do Projeto

Automatizar a leitura e triagem de e-mails corporativos, reduzindo esforço manual e permitindo que a equipe foque apenas em mensagens que realmente exigem ação humana.

### Categorias de Classificação

- **Produtivo**  
  E-mails que exigem ação, resposta ou acompanhamento  
  _Ex.: solicitações de suporte, problemas técnicos, dúvidas operacionais_

- **Improdutivo**  
  E-mails que não demandam ação imediata  
  _Ex.: agradecimentos, mensagens institucionais, felicitações_

---

## 🧠 Arquitetura da Solução

### Interface Web
- Desenvolvida com **Streamlit**
- Upload de arquivos `.txt` e `.pdf`
- Inserção manual de texto
- Exibição clara da classificação, resposta automática e métricas

### Backend e Inteligência Artificial
- Implementado em **Python**
- Pipeline completo de **NLP + Machine Learning**
- Modelo local, rápido e sem custo de API externa

---

## 🔍 Pipeline de Processamento de Texto (NLP)

1. **Normalização**
   - Conversão para lowercase
   - Remoção de caracteres especiais

2. **Remoção de Stopwords**
   - Utilizando lista em português do NLTK

3. **Stemming**
   - Aplicado com `RSLPStemmer` (português)

4. **Vetorização**
   - TF-IDF com unigramas e bigramas

---

## 🤖 Modelo de Inteligência Artificial

- **TF-IDF Vectorizer**
- **Naive Bayes Multinomial**
- Treinado com exemplos representativos de:
  - E-mails produtivos
  - E-mails improdutivos

### Justificativa Técnica

Este modelo foi escolhido por apresentar:
- Excelente desempenho para classificação de texto
- Baixa latência
- Execução totalmente local
- Facilidade de manutenção
- Zero custo com APIs externas

> 🔎 **Observação Importante:**  
> Apesar de não utilizar uma API externa de LLM (como OpenAI), o projeto **atende ao requisito de uso de IA**, aplicando técnicas consolidadas de **Machine Learning e NLP**.  
> A arquitetura foi pensada para permitir fácil integração futura com APIs de IA generativa, caso desejado.

---

## 🧩 Funcionalidades Implementadas

- ✅ Upload de arquivos `.txt` e `.pdf`
- ✅ Inserção manual de texto
- ✅ Classificação automática (Produtivo / Improdutivo)
- ✅ Geração de resposta automática
- ✅ Exibição de confiança do modelo
- ✅ Explicabilidade com palavras-chave relevantes
- ✅ Interface limpa, moderna e responsiva

---

## 🖥️ Interface da Aplicação

- Design corporativo
- Dark mode
- Feedback visual claro para o usuário
- Identidade visual alinhada ao contexto da AutoU

---

## 🚀 Como Executar o Projeto Localmente





# Validador de Currículos ATS com IA (LangGraph + Azure OpenAI)

Este projeto é um agente inteligente de processamento de documentos (IDP) focado em recrutamento técnico. Ele utiliza IA Generativa para extrair, estruturar e validar informações de currículos em PDF, transformando dados não estruturados em objetos JSON prontos para integração em sistemas de rastreamento de candidatos (ATS).

## 🚀 Funcionalidades

- **Extração Inteligente**: Conversão de PDF bruto para dados estruturados via Pydantic.
- **Arquitetura de Agentes**: Orquestração do fluxo de processamento utilizando **LangGraph** (Grafos de Estado).
- **Otimização ATS**: Geração de resumos profissionais focados em palavras-chave e métricas.
- **Validação de Qualidade**: Nó de validação que garante a integridade dos dados extraídos.
- **Nuvem Azure**: Integração com **Azure OpenAI Service** (GPT-4o-mini) para alta performance e segurança.

## 🛠️ Tecnologias Utilizadas

- **Linguagem**: Python 3.12
- **Orquestração**: LangGraph & LangChain
- **LLM**: Azure OpenAI (GPT-4o-mini)
- **Modelagem de Dados**: Pydantic
- **Processamento de PDF**: PyMuPDF (fitz)
- **Variáveis de Ambiente**: Python-dotenv

## 📋 Pré-requisitos

- Python 3.12+
- Conta na Azure com recurso OpenAI ativo.

## 🔧 Instalação e Configuração

1. Clone o repositório:
   ```bash
   git clone [https://github.com/seu-usuario/validador-curriculo-ats.git](https://github.com/seu-usuario/validador-curriculo-ats.git)
   cd validador-curriculo-ats

2. Crie e ative o ambiente virtual:

Bash
python -m venv venv
# No Windows:
.\venv\Scripts\activate


3. Instale as dependências:

Bash
pip install -r requirements.txt

4. Configure as variáveis de ambiente criando um arquivo .env:

Snippet de código (seu arquivo venv/.env)
AZURE_OPENAI_ENDPOINT=[https://seu-recurso.openai.azure.com/](https://seu-recurso.openai.azure.com/)
AZURE_OPENAI_API_KEY=sua_chave_aqui
AZURE_OPENAI_DEPLOYMENT_NAME=nome_do_seu_modelo  # Ex: gpt-4o-ats
AZURE_OPENAI_API_VERSION=2024-08-01-preview (recomento essa versão)


🖥️ Como Usar
Para testar o processamento do currículo, execute:

Bash
python testar_projeto.py


🏗️ Estrutura do Projeto
agents.py: Definição do grafo, estados e lógica dos nós (Extrator/Validador).

schemas.py: Contratos de dados utilizando Pydantic.

utils.py: Funções auxiliares para leitura de PDF.

testar_projeto.py: Script de entrada para execução do fluxo.

## 📈 Próximos Passos

1. Criação de um front-end simples para upload de currículos.
2. Integração com bancos de dados para armazenamento de currículos processados.
import os
from typing import TypedDict
from langgraph.graph import StateGraph, END
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from schemas import CurriculoPadronizado

load_dotenv()

# 1. Configuração do Modelo Azure
llm = AzureChatOpenAI(
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

# ESTA LINHA É A QUE ESTAVA FALTANDO OU FORA DE LUGAR:
structured_llm = llm.with_structured_output(CurriculoPadronizado)

# 2. Definição do Estado
class EstadoAgente(TypedDict):
    texto_bruto: str
    dados_estruturados: dict
    valido: bool

# 3. Definição dos Nós
def extrair_informacoes(state: EstadoAgente):
    print("--- NÓ: EXTRAINDO INFORMAÇÕES ---")
    
    prompt_sistema = (
        "Você é um especialista em recrutamento técnico e ATS. "
        "Extraia os dados do currículo fornecido e formate-os conforme o schema."
    )
    
    # Agora o structured_llm será encontrado aqui
    resultado = structured_llm.invoke([
        SystemMessage(content=prompt_sistema),
        HumanMessage(content=state["texto_bruto"])
    ])
    
    return {"dados_estruturados": resultado.model_dump()}

def validar_dados(state: EstadoAgente):
    print("--- NÓ: VALIDANDO PADRÃO ATS ---")
    dados = state["dados_estruturados"]
    
    # Exemplo simples de validação: checar se extraiu o nome
    is_valid = bool(dados.get("nome"))
    return {"valido": is_valid}

# 4. Montagem do Grafo
workflow = StateGraph(EstadoAgente)
workflow.add_node("extrator", extrair_informacoes)
workflow.add_node("validador", validar_dados)

workflow.set_entry_point("extrator")
workflow.add_edge("extrator", "validador")
workflow.add_edge("validador", END)

app_grafo = workflow.compile()
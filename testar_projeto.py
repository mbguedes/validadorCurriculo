from agents import app_grafo
from utils import ler_pdf

# 1. Extrai o texto de um PDF de teste que você tenha na pasta
caminho_cv = "marciocv.pdf" 
texto = ler_pdf(caminho_cv)

# 2. Roda o Agente (Grafo)
inputs = {"texto_bruto": texto}
for output in app_grafo.stream(inputs):
    for key, value in output.items():
        print(f"Saída do Nó '{key}':")
        print(value)
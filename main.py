from fastapi import FastAPI, UploadFile, File, HTTPException
from agents import app_grafo
from utils import ler_pdf
import os
import shutil

app = FastAPI(title="Validador de Currículos ATS")

@app.post("/validar-curriculo")
async def validar_curriculo(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="O arquivo deve ser um PDF.")

    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        texto = ler_pdf(temp_path)
        inputs = {"texto_bruto": texto}
        
        resultado_final = app_grafo.invoke(inputs)
        
        return resultado_final["dados_estruturados"]

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
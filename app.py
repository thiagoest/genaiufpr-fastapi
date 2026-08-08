import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer

# Inicializa o modelo de embeddings (será baixado na primeira vez que rodar)
try:
    model = SentenceTransformer('all-MiniLM-L6-v2')
except Exception as e:
    print(f"Erro ao carregar o modelo: {e}")

app = FastAPI(
    title="API de Embeddings Vetoriais",
    description="API que converte textos em representações matemáticas (vetores).",
    version="1.0"
)

# Definimos a estrutura esperada para a requisição
class TextoRequest(BaseModel):
    texto: str

@app.post("/vetorizar")
def gerar_embedding(request: TextoRequest):
    if not request.texto or len(request.texto.strip()) == 0:
        raise HTTPException(status_code=400, detail="O texto não pode ser vazio.")
    
    # Gera o vetor
    vetor = model.encode(request.texto)
    
    return {
        "texto_original": request.texto,
        "dimensoes": len(vetor),
        "embedding": vetor.tolist() # Converte o array numpy para lista nativa do Python
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
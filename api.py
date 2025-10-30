from llm import chain
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import os

#pip install fastapi
#pip install uvicorn

app = FastAPI(title="Assitencia Para Mecânicos", description="Auxilio para montagem de motor AP")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, coloque o endereço do seu front
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# SERVIR ARQUIVOS ESTÁTICOS (JS, CSS)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.mount("/static", StaticFiles(directory=BASE_DIR), name="static")

@app.get("/")
async def serve_index():
    return  FileResponse(os.path.join(BASE_DIR, "index.html"))

#Modelo de dados da requisição
class ChatRequest(BaseModel):
    texto: str

#Modelo de dados da resposta
class ChatResponse(BaseModel):
    resposta: str

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        resposta = chain.invoke({"texto": request.texto})
        return ChatResponse(resposta=resposta)
    except Exception as e:
        return ChatResponse(resposta=f"Erro: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)

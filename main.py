from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title = "API do refeitório")

app.add_middleware (
     CORSMiddleware,
     allow_origins=["*"],
     allow_methods=["*"],
     allow_headers=["*"],
     )

cardapio = []


@app.post("/cardapio/registrar")
def registrar(comida: str):
    if comida in cardapio:
            return {"mensagem" : "essa comida já existe"}
        
    cardapio.append(comida)
    return {"mensagem" : "comida registrada com sucesso!"}

@app.delete("/cardapio/remover")
def remover(comida: str):
    if comida in cardapio:
            cardapio.remove(comida)
            return {"mensagem" : f"comida ({comida}) removida com sucesso!"}      
    return {"mensagem" : "essa comida não existe"}
    

@app.get("/cardapio/buscar")
def buscar_comida(comida_e: str):
    if comida_e in cardapio:
            return {"mensagem" : f"comida encontrada com sucesso: {comida_e}"}
    return {"mensagem" : "comida não encontrada"}

@app.get("/cardapio")
def listar_comidas():
    return {"cardapio" : cardapio}
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"status": "API funcionando"}

@app.post("/agente")
def agente(dados: dict):
    return {
        "mensagem": "Agente recebeu os dados",
        "entrada": dados
    }

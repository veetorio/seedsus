from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware

from Service import ServiceUsuario , UserCreate , UserUpdate

app = FastAPI()
endpoint_common = "/seedsus"
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # libera qualquer site (DEV)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get(endpoint_common + "/amonguss")
def test():
    return "among usss"
service = ServiceUsuario()
@app.get(endpoint_common)
def pegar():
    return [ {
            "nome" : u.nome,
            "email" : u.email,
            "credenciado" : u.credencia,
            "datas" : u.participacao,
            "participacoes" : len(u.participacao)
            
        } for u in service.pegarUsuarios()]

@app.post(endpoint_common)
def criar(us : UserCreate):
    return service.criarUser(us)
    

@app.put(endpoint_common + "/{id}")
def atualizar(id : str,us : UserUpdate):
    return service.atualizar(id,us)

@app.patch(endpoint_common + "/credenciar/{id}")
def atualizar(id : str):
    return service.credenciarUsuario(id)

@app.delete(endpoint_common + "/{id}")
def deletar(id : str):
    return service.deletar(id)
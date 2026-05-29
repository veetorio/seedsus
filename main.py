from fastapi import FastAPI
from Usuario import UsuarioBuilder , Usuario
from DataBaseProvider import SqlLiteProvider

app = FastAPI()
db = SqlLiteProvider()

db.setTable("Usuarios")
db.setUrl("SeedsDBUser.db")

db.connect()
db.createTable()
endpoint_common = "/seedsus"
@app.get(endpoint_common + "/amonguss")
def test():
    return "among usss"

@app.get(endpoint_common)
def alpha():
    us = (UsuarioBuilder.setNome(nome="Ettore").setEmail(email="test@gmail.com").build())
    db.add(us)
    return db.get()
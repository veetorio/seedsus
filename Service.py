from ProvidersDB import SqlLite , Usuario
from pydantic import BaseModel , EmailStr , Field
import requests
from uuid import uuid4
from datetime import date
def tokenizer():
    return uuid4()

class UserCreate (BaseModel) :
    nome : str = Field(min_length=3,max_length=80) 
    email : EmailStr = Field(min_length=3,max_length=70)
class UserUpdate (BaseModel) :
    nome : str | None = Field(min_length=3,max_length=80,default=None) 
    email : EmailStr | None = Field(min_length=3,max_length=70,default=None)

     
    
class ServiceUsuario :
    db : SqlLite = SqlLite()
    def criarUser(self,us : UserCreate) :
        code : str = str(tokenizer())
        credenciado = False
        row = Usuario()
        row.code = code
        row.credencia = credenciado
        row.email = us.email
        row.nome = us.nome

        
        response = self.db.add(row)
        responseR = requests.post(
            "http://127.0.0.1:8003/seedsCredential",
            json={
                "code" : code,
                "email" : row.email
            }
        )
        if responseR.status_code != 200 :
            return "Erro"
        
        return {
            "nome" : us.nome,
            "email" : us.email,
            "status" :response
        }
    def pegarUsuarios(self) :
        return self.db.get()
    def deletar(self,id : str) :
        self.db.delete(id)
    def atualizar(self,id : str, dados : UserUpdate) : 
        us = Usuario()
        us.email = dados.email
        us.nome = dados.nome
        self.db.update(id,us)
    def credenciarUsuario(self,id : str) :
        us : Usuario = self.db.getById(id)
        if us :   
            if not us.credencia :
                us.crendenciar()
            # if us.credencia and validateDate(us) :
            if us.credencia :
                us.adicionarData()
            
            else :
                print("Já validado")
        self.db.update(id,us)       
    
def validateDate(us : Usuario) :
    return not date.today().isoformat() in us.participacao

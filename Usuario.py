import uuid
from pydantic import EmailStr , BaseModel , Field
def tokenizer() : 
    return str(uuid.uuid4())
class Usuario:
    nome : str
    email : EmailStr
    code : str = Field(default_factory=tokenizer)
    credencia : bool = Field(default_factory=False)
    def getNome(self):
        return self.nome
    def getEmail(self):
        return self.email
    def getCredencia(self):
        return self.credencia
    def getCode(self):
        return self.code

class UsuarioBuilder :
    def __init__(self):
        self.usuario : Usuario = Usuario()
    def setNome(self,nome : str) :
        self.usuario.nome = nome
        return self
    def setEmail(self,email : str) :
        self.usuario.email = email
        return self
    def setCrendencia(self,credencia : bool) :
        self.usuario.credencia = credencia
        return self
    def build(self) -> Usuario :
        return self.usuario


    

from sqlalchemy.orm import  declarative_base ,sessionmaker 
from sqlalchemy.orm.attributes import flag_modified
from sqlalchemy import Column, Integer, String , Boolean , create_engine , select  , JSON
from datetime import date
Base = declarative_base()

class Usuario(Base) :
    __tablename__ = "SeedsTableUser"
    id = Column(Integer, primary_key=True)
    nome = Column(String(80))
    email = Column(String(40),unique=True)
    credencia = Column(Boolean)
    code = Column(String)
    participacao = Column(JSON,default=[])
    
    def crendenciar(self) :
        self.credencia = True
    def adicionarData(self) :
        self.participacao.append(date.today().isoformat())
        flag_modified(self, "participacao")

        


class SqlLite :
    engine = create_engine("sqlite:///SeedsDbUser.db")
    def __init__(self):
        Base.metadata.create_all(bind=self.engine)
        Session = sessionmaker(self.engine)
        self.session = Session()
    def add(self,us : Usuario) :
        self.session.add(us)
        self.session.commit()
        return "usuario criado"
    def get(self) :
        stmt = select(Usuario)
        return self.session.execute(stmt).scalars().all()
    def getById(self,id : str) :
        stmt = select(Usuario).where(Usuario.code == id)
        return self.session.execute(stmt).scalar_one_or_none()
    def delete(self,id : str) : 
        stmt = select(Usuario).where(Usuario.code == id)
        us = self.session.execute(stmt).scalar_one_or_none()
        self.session.delete(us)
        self.session.commit()
    def update(self,id : str,dados : Usuario) :
        stmt = select(Usuario).where(Usuario.code == id)
        us : Usuario = self.session.execute(stmt)
        if us :
            us.nome = dados.nome if dados.nome != None else us.nome
            us.email = dados.email if dados.email != None else us.email
            us.crendencia = dados.credencia if dados.credencia != None else us.code
        self.session.commit()
        
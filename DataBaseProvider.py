import sqlite3
from sqlite3 import Cursor , Connection
from abc import ABC,abstractmethod
from Usuario import Usuario

class DataBaseProvider :
    def __init__(self):
        self.__url = ""
        self.__table = ""
        self._cursor : Cursor = None
        self._connection : Connection
    
    @abstractmethod
    def connect(self) :
        pass
    @abstractmethod
    def delete(self,us : Usuario) :
        pass
    @abstractmethod
    def add(self,us : Usuario) :
        pass
    @abstractmethod
    def get(self,us : Usuario) :
        pass
    @abstractmethod
    def update(self,us : Usuario) :
        pass
    @abstractmethod
    def createTable(self) :
        pass
    def setUrl(self,url) :
        self.url = url
    def setTable(self,table) :
        self.table = table
    def getUrl(self,url) :
        return self.url 
    def getTable(self,table) :
        return self.table


class SqlLiteProvider(DataBaseProvider) :
    def connect(self):
        conexao = sqlite3.connect(self.url)
        self._cursor = conexao.cursor()
        self._connection = conexao
    def createTable(self) :
        command = f""" CREATE TABLE IF NOT EXISTS {self.table} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome VARCHAR(70) NOT NULL,
                email TEXT UNIQUE NOT NULL,
                code TEXT UNIQUE NOT NULL,
                credencia TINYINT 
            )
        """
        self._cursor.execute(command)
    def delete(self,us : Usuario) :
        pass
    def add(self,us : Usuario) :
        command = f"""
            INSERT INTO {self.table} VALUE (nome,email)
            VALUES ({us.getNome()},{us.getEmail()})
        """
        self.cursor.execute(command)
        self.cursor.connection.commit()

    def update(self,us : Usuario) :
        pass
    def get(self) : 
        command = f"""
            SELECT nome , email , credencia , code FROM {self.table}
        """""
        self.cursor.execute(command)
        rows = self.cursor.fetchall()
        return dict(rows)

    
        
        

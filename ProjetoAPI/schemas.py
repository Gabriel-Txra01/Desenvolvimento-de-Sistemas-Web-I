from sqlalchemy import Column, Integer, String, Float
from database import Base

class Produto(Base):
    __tablename__ = "produtos"
    #Nome tabela
    
    id = Column(Integer, primary_key=True, index=True)
    #Define uma coluna na tabela, inteiro, chave primaria e indexada (agiliza as buscas), não existe dois registros com o mesmo ID
    nome = Column(String)
    preco = Column(Float)
    
    
    
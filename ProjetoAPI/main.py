from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from models import ProdutoCreate
from schemas import Produto
from database import SessionLocal,engine,Base

Base.metadata.create_all(bind=engine)
# Criação da tabela no BD

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
        # Se encontrar esse comando para por aqui, ele vai retornar o db
    finally:
        db.close()
        # Fecha a conexão com o BD
        
@app.post("/produtos", status_code=201)
def criar(prod: ProdutoCreate,db: Session = Depends(get_db)):
    novo_prod = Produto(nome=prod.nome, preco=prod.preco)
    db.add(novo_prod)
    db.commit()
    db.refresh(novo_prod)
    return novo_prod
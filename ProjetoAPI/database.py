from sqlalchemy import create_engine 
# Usada para criar conexão com o banco de dados (BD)

from sqlalchemy.orm import declarative_base, sessionmaker 
# Declarative -> é usada para criar a classe base para os modelos
# Sessionmaker -> Objeto para gerenciar a comunicação com o BD

DATABASE_URL = "sqlite:///./produtos.db"
# Definindo o arquivo do BD
# sqlite:// -> definição do driver SQLite

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
# Definir o motor que conecta ao banco de dados
# connect_args -> argumentos para conectar ao BD

SessionLocal = sessionmaker (bind=engine, autoflush=False)
# autoflush -> impede que mudanças sejam automaticamente escritas no banco antes de um commit explícito
Base = declarative_base()
# Criação de todos os modelos de dados no BD


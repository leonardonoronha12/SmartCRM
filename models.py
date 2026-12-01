from sqlalchemy import Column, ForeignKey, create_engine, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base


db = create_engine("sqlite:///mydatabase.db")
Session = sessionmaker(bind=db)
session = Session()


Base = declarative_base()


class Usuarios (Base):
    __tablename__ = "usuarios"

    id = Column("id",Integer, primary_key=True, autoincrement=True)
    nome = Column("nome",String)
    sobrenome = Column("sobrenome",String)
    email = Column("email",String)

    def __init__(self, nome, sobrenome, email):
        self.nome = nome
        self.sobrenome = sobrenome
        self.email = email


class Clientes (Base):
    __tablename__ = "clientes"

    id = Column("id",Integer, primary_key=True, autoincrement=True)
    nome = Column("nome",String)
    sobrenome = Column("sobrenome",String)
    email = Column("email",String)
    Empresa = Column("Empresa",String)
    Status = Column("Status",Boolean)
    Criado_por = Column("Criado_por",String)

    def __init__(self, nome, sobrenome, email, Empresa, Status=True, Criado_por=None):
        self.nome = nome
        self.sobrenome = sobrenome
        self.email = email
        self.Empresa = Empresa
        self.Status = Status
        self.Criado_por = Criado_por


Base.metadata.create_all(bind=db)

usuario = Usuarios(nome="Leo", sobrenome="teste", email="teste@teste.com")
session.add(usuario)
session.commit()

clientes = Clientes(nome="Cliente", sobrenome="teste",Empresa="Teste Ltda",email = "teste@teste.com", Criado_por="teste@teste.com")
session.add(clientes)
session.commit()

###### divisão codigo


from sqlmodel import Field, SQLModel, create_engine, Relationship
from typing import Optional, List
from datetime import date

class Estante(SQLModel, table=True):
    id: int = Field(primary_key=True)
    nome: str

    prateleiras: List['Prateleira'] = Relationship(back_populates='estante', sa_relationship_kwargs={'cascade': 'all, delete-orphan'})

class Prateleira(SQLModel, table=True):
    id: int = Field(primary_key=True)
    nome: str
    
    estante_id: int = Field(foreign_key='estante.id')
    estante: Estante = Relationship(back_populates='prateleiras')

    livros: List['Livro'] = Relationship(back_populates='prateleira')

class Livro(SQLModel, table=True):
    id: int = Field(primary_key=True)
    nome: str
    autor: str
    categoria: str
    codigo: Optional[str] = Field(default=None, index=True)

    prateleira_id: int = Field(foreign_key='prateleira.id')
    prateleira: Prateleira = Relationship(back_populates='livros')

    emprestimos: List['Emprestimo'] = Relationship(back_populates='livro')
    
class Emprestimo(SQLModel, table=True):
    id: int = Field(primary_key=True)
    data_emprestimo: date
    nome_pessoa: str

    livro_id: int = Field(foreign_key='livro.id')
    livro: 'Livro' = Relationship(back_populates='emprestimos')
    
    
engine = create_engine('sqlite:///meu_banco.db')
SQLModel.metadata.create_all(engine)

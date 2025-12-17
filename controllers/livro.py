from models.models import engine, Livro, Prateleira
from sqlalchemy.orm import selectinload
from sqlmodel import Session, select
import regex as re
import hashlib

class ControllerLivro:  
    def verifica_livro(self, codigo):
        with Session(engine) as session:
            query = select(Livro).where(Livro.codigo == codigo)
            resultado = session.exec(query).first()
        return resultado
    
    def gerar_codigo_unico(self, id_livro: int):
        h = hashlib.sha1(str(id_livro).encode()).hexdigest()
        return h[:4].upper()

    def verifica_dados(self, nome, autor, categoria):
        if len(nome) > 100:
            return 2
        
        if len(autor) > 200:
            return 3
        
        if len(categoria) > 20:
            return 4

        padrao = r'^[\p{L}\p{N}\s]+$'

        if not re.match(padrao, nome):
            return 5
        
        if not re.match(padrao, autor):
            return 6
        
        if not re.match(padrao, categoria):
            return 7
        
        return 1

    def cadastrar(self, nome, autor, categoria, prateleira_id):
        resultado = self.verifica_dados(nome, autor, categoria)

        if resultado != 1:
            return resultado
           
        livro = Livro(nome=nome, autor=autor, categoria=categoria, prateleira_id=prateleira_id)
        
        with Session(engine) as session:
            session.add(livro)
            session.commit()
            session.refresh(livro)

            livro.codigo = self.gerar_codigo_unico(livro.id)
            session.add(livro)
            session.commit()

        return 1

    def alterar(self, codigo, novo_nome, novo_autor, nova_categoria, prateleira_id):
        resultado = self.verifica_livro(codigo)

        if not codigo:
            return 8
    
        dados_verificados = self.verifica_dados(novo_nome, novo_autor, nova_categoria)

        if dados_verificados != 1:
            return dados_verificados
        
        with Session(engine) as session: 
            query = select(Livro).where(Livro.codigo == codigo)
            resultado = session.exec(query).first()

            resultado.nome = novo_nome
            resultado.autor = novo_autor
            resultado.categoria = nova_categoria
            resultado.prateleira_id = prateleira_id

            session.add(resultado)
            session.commit()
            session.refresh(resultado)
        
        return 1

    def remover(self, codigo):
        resultado = self.verifica_livro(codigo)

        if not resultado:
            return 2
        
        with Session(engine) as session:
            query = select(Livro).where(Livro.codigo == codigo)
            resultado = session.exec(query).first()

            session.delete(resultado)
            session.commit()
        
        return 1
    
    def listar(self):
        with Session(engine) as session:
            query = select(Livro).options(selectinload(Livro.prateleira).selectinload(Prateleira.estante))
            resultado = session.exec(query).all()
        
        return resultado
    
    def listar_autor(self, autor):
        with Session(engine) as session:
            query = select(Livro).where(Livro.autor == autor).options(selectinload(Livro.prateleira).selectinload(Prateleira.estante))
            resultado = session.exec(query).all()
        
        return resultado
    
    def listar_categoria(self, categoria):
        with Session(engine) as session:
            query = select(Livro).where(Livro.categoria == categoria).options(selectinload(Livro.prateleira).selectinload(Prateleira.estante))
            resultado = session.exec(query).all()

        return resultado
    
    def listar_livro(self, livro):
        with Session(engine) as session:
            query = select(Livro).where(Livro.nome.ilike(f'%{livro}%')).options(selectinload(Livro.prateleira).selectinload(Prateleira.estante))
            resultado = session.exec(query).all()

        return resultado
    
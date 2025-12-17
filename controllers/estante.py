from models.models import engine, Estante, Prateleira
from sqlmodel import Session, select
import regex as re

class ControllerEstante:
    def verifica_estante(self, nome):
        with Session(engine) as session:
            query = select(Estante).where(Estante.nome == nome)
            resultado = session.exec(query).first()
        return resultado
        
    def verifica_dados(self, nome, qtd_prateleira):
        resultado = self.verifica_estante(nome)

        if resultado:
            return 2
        
        if len(nome) > 100:
            return 3
        
        if qtd_prateleira > 50:
            return 4
        
        padrao = r'^[\p{L}\p{N}\s]+$'
        if not re.match(padrao, nome):
            return 5
        
        return 1
    
    def cadastrar(self, nome, qtd_prateleira):
        resultado = self.verifica_dados(nome, qtd_prateleira)

        if resultado != 1:
            return resultado
        
        estante = Estante(nome=nome)
        
        with Session(engine) as session:
            session.add(estante)
            session.commit()
            session.refresh(estante)

            for i in range(1, qtd_prateleira + 1):
                prateleira = Prateleira(nome=f'Prateleira {i}', estante_id=estante.id)        
                session.add(prateleira)

            session.commit()
        
        return 1
    
    def alterar(self, nome, novo_nome, qtd_prateleira):
        verifica_nome = self.verifica_estante(nome)

        if not verifica_nome:
            return 6
        
        resultado = self.verifica_dados(novo_nome, qtd_prateleira)

        if resultado != 1:
            return resultado
        
        with Session(engine) as session:
            query = select(Estante).where(Estante.nome == nome)
            estante = session.exec(query).first()

            estante.nome = novo_nome

            query_prateleira = select(Prateleira).where(Prateleira.estante_id == estante.id).order_by(Prateleira.id)
            prateleiras = session.exec(query_prateleira).all()

            qtd_atual = len(prateleiras)

            # aumentou a quantidade de prateleira
            if qtd_prateleira > qtd_atual:
                for i in range(qtd_atual + 1, qtd_prateleira + 1):
                    session.add(Prateleira(nome=f'Prateleira {i}', estante_id=estante.id))
                
            # diminuiu a quantidade de prateleira
            elif qtd_prateleira < qtd_atual:
                prateleiras_excedentes = prateleiras[qtd_prateleira:]

                for prateleira in prateleiras_excedentes:
                    # verifica se tem livro
                    if prateleira.livros:
                        return 7 # não pode remover, há livros
                    session.delete(prateleira)

            session.add(estante)
            session.commit()
            session.refresh(estante)
        
        return 1

    def remover(self, nome):
        resultado = self.verifica_estante(nome)

        if not resultado:
            return 2
        
        with Session(engine) as session:
            query = select(Estante).where(Estante.nome == nome)
            estante = session.exec(query).first()
            
            for prateleira in estante.prateleiras:
                if prateleira.livros:
                    return 3 # estante contém livros

            session.delete(estante)
            session.commit()
        
        return 1
    
    def listar_estante(self):
        with Session(engine) as session:
            query = select(Estante)
            estantes = session.exec(query).all()

        return estantes

    def listar_prateleira(self, nome_estante):
        with Session(engine) as session:
            query_estante = select(Estante).where(Estante.nome == nome_estante)
            estante = session.exec(query_estante).all()

            if not estante:
                return estante
            
            query = select(Prateleira).where(Prateleira.estante_id == estante[0].id)
            prateleiras = session.exec(query).all()

        return prateleiras
    
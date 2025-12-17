from models.models import engine, Livro, Emprestimo
from sqlmodel import Session, select
from datetime import date

class ControllerEmprestimo:
    def emprestar_livro(self, livro_id, nome_pessoa):
        with Session(engine) as session:
            query = select(Emprestimo).where(Emprestimo.livro_id == livro_id)
            emprestimo_ativo = session.exec(query).first()

            if emprestimo_ativo:
                return 2

            emprestimo = Emprestimo(data_emprestimo=date.today(), nome_pessoa=nome_pessoa, livro_id=livro_id)

            session.add(emprestimo)
            session.commit()
            session.refresh(emprestimo)
        
        return 1
    
    def devolver_livro(self, livro_id):
        with Session(engine) as session:
            query = select(Emprestimo).where(Emprestimo.livro_id == livro_id)
            emprestimo = session.exec(query).first()

            if not emprestimo:
                return 2
            
            session.delete(emprestimo)
            session.commit()
        
        return 1
    
    def listar(self):
        with Session(engine) as session:
            query = select(Emprestimo, Livro).join(Livro, Emprestimo.livro_id == Livro.id).order_by(Emprestimo.data_emprestimo.desc())
            emprestimo = session.exec(query).all()

        return emprestimo
    
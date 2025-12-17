
from controllers.livro import ControllerLivro
from controllers.estante import ControllerEstante
from controllers.emprestimo import ControllerEmprestimo

def menu_relatorio():
    menu_relatorio = '''
        1 - Todos os livros
        2 - Por autor
        3 - Por categoria
        4 - Por Livro
        5 - Por empréstimo
        6 - Sair
    '''

    while True:
        print(menu_relatorio)

        try:
            opcao = int(input('Informe a opção desejada: '))
        except ValueError:
            print('Opção inválida.')
        
        livro = ControllerLivro()

        if opcao == 1:
            livros = livro.listar()

            print('#' * 20)
            for livro in livros:
                print(f'{livro.codigo} -> {livro.nome} - {livro.autor} - {livro.categoria} - {livro.prateleira.nome} - {livro.prateleira.estante.nome}')
            print('#' * 20)

        elif opcao == 2:

            autor = input('Informe o nome do autor que deseja listar: ')
            livros = livro.listar_autor(autor)

            if len(livros) > 0:
                print('#' * 20)
                print(autor.upper())
                for livro in livros:
                    print(f'{livro.codigo} -> {livro.nome} - {livro.categoria} - {livro.prateleira.nome} - {livro.prateleira.estante.nome}')
                print('#' * 20)
            else:
                print(f'Não existe o autor {autor} cadastrado no sistema')
        elif opcao == 3:
            categoria = input('Informe o nome da categoria que deseja listar: ')
            livros = livro.listar_categoria(categoria)

            if len(livros) > 0:
                print('#' * 20)
                print(categoria.upper())
                for livro in livros:
                    print(f'{livro.codigo} -> {livro.nome} - {livro.autor} - {livro.prateleira.nome} - {livro.prateleira.estante.nome}')
                print('#' * 20)
            else:
                print(f'Não existe a categoria {categoria} cadastrada no sistema')
        elif opcao == 4:
            nome_livro = input('Informe o livro que deseja buscar: ')
            livros = livro.listar_livro(nome_livro)

            if len(livros) > 0:
                print('#' * 20)
                for livro in livros:
                    print(f'{livro.codigo} - {livro.nome} - {livro.autor} - {livro.prateleira.nome} - {livro.prateleira.estante.nome}')
                print('#' * 20)
            else:
                print(f'Não existe livro {nome_livro} cadastrado no sistema')

        elif opcao == 5:
            emprestimo = ControllerEmprestimo()
            resultado = emprestimo.listar()

            if len(resultado) > 0:
                print('#' * 20)
                for r, l in resultado:
                    print(f'{l.nome} - {r.data_emprestimo} - foi emprestado para {r.nome_pessoa}')
                print('#' * 20)
            else:
                print('Não tem nenhum livro emprestado.')

        elif opcao == 6:
            break

def menu_livro():
    menu = '''
        1 - Cadastrar
        2 - Alterar
        3 - Remover
        4 - Sair
    '''

    while True:
        print(menu)

        try:
            opcao = int(input('Informe a opção desejada: '))
        except ValueError:
            print('Opção inválida.')

        livro = ControllerLivro()
        estante = ControllerEstante()

        if opcao == 1:            
            nome = input('Informe o nome do livro: ')
            autor = input('Informe o autor do livro: ')
            categoria = input('Informe a categoria do livro: ')

            estantes = estante.listar_estante()

            if not estantes:
                print('Você deve cadastrar uma estante antes de cadastrar um livro.')
                continue

            for i, e in enumerate(estantes):
                print(f'{i+1} - {e.nome}')

            nome_estante = input('Informe o nome da estante que ficará o livro: ')

            verifica_estante = estante.verifica_estante(nome_estante)
            
            if not verifica_estante:
                print('Estante informada inexistente.')
                continue

            prateleiras = estante.listar_prateleira(nome_estante)             
            
            for i, p in enumerate(prateleiras):
                print(f'{i+1} - {p.nome}')

            nome_prateleira = input('Informe o nome da prateleira que ficará o livro: ')
            
            for p in prateleiras: 
                if p.nome == nome_prateleira:   
                    prateleira_id = p.id
                    break
            
            resultado = livro.cadastrar(nome, autor, categoria, prateleira_id)
            
            if resultado == 1:
                print('Cadastro realizado com sucesso!')
            elif resultado == 2:
                print('Nome do livro deve ser menor que 100 caracteres')
            elif resultado == 3:
                print('Nome do autor deve ser menor que 200 caracteres')
            elif resultado == 4:
                print('Nome da categoria deve ser menor que 20 caracteres.')
            elif resultado == 5:
                print('Não é permitido caracteres especiais no campo nome.')
            elif resultado == 6:
                print('Não é permitido caracteres especiais no campo autor.')
            elif resultado == 7:
                print('Não é permitido caracteres especiais no campo categoria.')                
                
        elif opcao == 2:
            livros = livro.listar()

            for l in livros:
                print(f'{l.codigo} - {l.nome}')

            codigo = input('Informe o código do livro que deseja alterar: ')

            novo_nome = input('Informe o novo nome do livro: ')
            novo_autor = input('Informe o novo autor do livro: ')
            nova_categoria = input('Informe a nova categoria do livro: ')

            estantes = estante.listar_estante()

            if not estantes:
                print('Você deve cadastrar uma estante antes de cadastrar um livro.')
                continue

            for i, e in enumerate(estantes):
                print(f'{i+1} - {e.nome}')

            nome_estante = input('Informe o nome da estante que ficará o livro: ')

            verifica_estante = estante.verifica_estante(nome_estante)
            
            if not verifica_estante:
                print('Estante informada inexistente.')
                continue

            prateleiras = estante.listar_prateleira(nome_estante)             
            
            for i, p in enumerate(prateleiras):
                print(f'{i+1} - {p.nome}')

            nome_prateleira = input('Informe o nome da prateleira que ficará o livro: ')
            
            for p in prateleiras: 
                if p.nome == nome_prateleira:   
                    prateleira_id = p.id
                    break

            resultado = livro.alterar(codigo, novo_nome, novo_autor, nova_categoria, prateleira_id)

            if resultado == 1:
                print('Livro alterado com sucesso!')
            elif resultado == 2:
                print('Nome do livro deve ser menor que 100 caracteres')
            elif resultado == 3:
                print('Nome do autor deve ser menor que 200 caracteres')
            elif resultado == 4:
                print('Nome da categoria deve ser menor que 20 caracteres.')
            elif resultado == 5:
                print('Não é permitido caracteres especiais no campo nome.')
            elif resultado == 6:
                print('Não é permitido caracteres especiais no campo autor.')
            elif resultado == 7:
                print('Não é permitido caracteres especiais no campo categoria.')
            elif resultado == 8:
                print('Código informado é inexistente.')
                
        elif opcao == 3:
            livros = livro.listar()

            for l in livros:
                print(f'{l.codigo} - {l.nome}')

            codigo = input('Informe o código do livro que deseja remover: ')

            resultado = livro.remover(codigo)

            if resultado == 1:
                print('Livro removido com sucesso!')
            elif resultado == 2:
                print('Código informado é inexistente.')

        elif opcao == 4:
            break

def menu_estante():
    menu = '''
        1 - Cadastrar
        2 - Alterar
        3 - Remover
        4 - Sair
    '''

    while True:
        print(menu)

        try:
            opcao = int(input('Informe a opção desejada: '))
        except ValueError:
            print('Opção inválida.')

        estante = ControllerEstante()

        if opcao == 1:
            nome = input('Informe o nome da estante: ')
            
            try:
                qtd_prateleira = int(input('Informe a quantidade de prateleiras: '))
            except ValueError:
                print('Opção inválida.')

            resultado = estante.cadastrar(nome, qtd_prateleira)

            if resultado == 1:
                print('Cadastro concluído com sucesso!')
            elif resultado == 2:
                print('Nome de estante já existe. Não pode ter duplicidade')
            elif resultado == 3:
                print('Nome está maior que 100 caracteres')
            elif resultado == 4:
                print('Não é permitido quantidade de prateleiras maior que 50.')
            elif resultado == 5:
                print('Não é permitido caracteres especiais no nome.')

        elif opcao == 2:
            nome = input('Informe o nome da estante que deseja alterar: ')
            novo_nome = input('Informe o novo nome da estante: ')
            
            try:
                qtd_prateleira = int(input('Informe a quantidade de prateleiras: '))
            except ValueError:
                print('Opção inválida.')

            resultado = estante.alterar(nome, novo_nome, qtd_prateleira)

            if resultado == 1:
                print('Alteração concluído com sucesso!')
            elif resultado == 2:
                print('Nome de estante já existe. Não pode ter duplicidade')
            elif resultado == 3:
                print('Nome está maior que 100 caracteres')
            elif resultado == 4:
                print('Não é permitido quantidade de prateleiras maior que 50.')
            elif resultado == 5:
                print('Não é permitido caracteres especiais no nome.')
            elif resultado == 6:
                print('Nome informado não existe no sistema.')
            elif resultado == 7:
                print('Não pode diminuir a quantidade de estantes, pois já existem livros cadastrados nele.')
            
        elif opcao == 3:
            nome = input('Informe o nome da estante que deseja remover: ')

            resultado = estante.remover(nome)

            if resultado == 1:
                print('Estante removida com sucesso!')
            elif resultado == 2:
                print('Nome de estante não existe no sistema.')
            elif resultado == 3:
                print('Não pode excluir uma estante que contenha livros.')

        elif opcao == 4:
            break

def menu_emprestimo():
    menu = '''
        1 - Emprestar
        2 - Devolver
        3 - Sair para o menu principal
    '''

    while True:
        print(menu)

        try:
            opcao = int(input('Informe a opção desejada: '))
        except ValueError:
            print('Opção inválida.')
        
        livro = ControllerLivro()
        emprestimo = ControllerEmprestimo()
        
        if opcao == 1:
            livros = livro.listar()

            print('#' * 20)
            for l in livros:
                print(f'{l.codigo} - {l.nome}')
            print('#' * 20)

            codigo = input('Informe o código do livro que será emprestado: ')
            nome_pessoa = input('Informe o nome da pessoa para quem emprestou o livro: ')

            livro_verificado = livro.verifica_livro(codigo)

            if not livro_verificado:
                print('Código informado inválido.')
                continue

            resultado = emprestimo.emprestar_livro(livro_verificado.id, nome_pessoa)

            if resultado == 1:
                print(f'Livro {livro_verificado.nome} emprestado para {nome_pessoa}!')
            else:
                print('Livro já foi emprestado.')

        elif opcao == 2:
            resultado = emprestimo.listar()

            print('#' * 20)
            for r, l in resultado:
                print(f'{l.codigo} - {l.nome}')
            print('#' * 20)

            codigo = input('Informe o código do livro que será devolvido: ')

            livro_verificado = livro.verifica_livro(codigo)

            if not livro_verificado:
                print('Código informado inválido.')
                continue

            resultado = emprestimo.devolver_livro(livro_verificado.id)

            if resultado == 1:
                print('Livro removido de empréstimo com sucesso.')
            elif resultado == 2:
                print('Livro informado não foi emprestado.')

        elif opcao == 3:
            break

def menu_principal():
    menu = '''
        1 - Cadastro > Estantes
        2 - Cadastro > Livros
        3 - Emprestar/Devolver Livro
        4 - Relatórios
        5 - Sair
    '''

    while True:
        print(menu)

        try:
            opcao = int(input('Informe a opção desejada: '))
        except ValueError:
            print('Opção inválida.')

        if opcao == 1:
            menu_estante()
        elif opcao == 2:
            menu_livro()
        elif opcao == 3:
            menu_emprestimo()
        elif opcao == 4:
            menu_relatorio()
        elif opcao == 5:
            break

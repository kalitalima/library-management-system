# Sistema de Gerenciamento de Biblioteca

## 🇧🇷 Versão PT-BR

---

## Introdução

Este projeto surgiu a partir de um problema simples, porém muito comum: **não saber onde estão os livros dentro de casa**.

Com o tempo, os livros passaram a ficar espalhados por diferentes estantes e prateleiras, tornando difícil localizar um exemplar específico sem precisar procurar fisicamente em vários lugares. Na prática, os livros existiam, mas não havia controle sobre sua localização.

Além disso, surgiu um segundo problema: **o empréstimo de livros**. Ao emprestar um livro para outra pessoa, não havia um registro confiável informando:

- qual livro foi emprestado;
- para quem;
- e em qual data.

Isso gerava dúvidas recorrentes, como não saber se um livro estava na estante ou se havia sido emprestado.

---

## Objetivo do Projeto

O objetivo deste projeto é criar um **sistema simples de biblioteca doméstica** que permita:

- saber exatamente em qual estante e prateleira um livro está localizado;
- registrar empréstimos de livros, informando data e pessoa;
- identificar facilmente se um livro está disponível ou emprestado.

O foco do projeto não é ser um sistema profissional de biblioteca, mas sim resolver um problema real de organização pessoal e aplicar conceitos de modelagem de dados e orientação a objetos.

---
    
## Abordagem Adotada

A solução foi modelada de forma próxima ao mundo real, considerando:

- **Estantes** como os móveis físicos;
- **Prateleiras** como posições específicas dentro das estantes;
- **Livros** associados a prateleiras quando disponíveis;
- **Empréstimos** como eventos separados, que representam a saída temporária de um livro.

Quando um livro é emprestado, ele deixa de estar associado a uma prateleira.  
Quando é devolvido, ele volta a ser associado a uma prateleira.

Essa separação permite manter o controle do estado do livro de forma clara e consistente.

---

## Regras de Negócio
    - Um livro só pode ser emprestado se estiver disponível;
    - Livros emprestados não ficam associados a prateleiras;
    - Livros devolvidos devem ser reassociados a uma prateleira;
    - Ao remover uma estante, suas prateleiras são removidas automaticamente.

---

## Visão Geral Técnica

O sistema foi desenvolvido em Python utilizando **SQLModel** e **SQLite**, com uma arquitetura simples baseada em:

- models (estrutura de dados);
- controllers (regras de negócio);
- views (interação com o usuário).

---

## Tecnologias Utilizadas

- Python 3.10+
- SQLModel
- SQLAlchemy
- SQLite
- Programação Orientada a Objetos

---

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/kalitalima/library-management-system.git
```

2. Crie e ative um ambiente virtual:
```bash
# cria o ambiente virtual
python -m venv venv        

# Ativa o ambiente no Windows
venv\Scripts\activate

# Ativa o ambiente no Mac/Linux
source venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Inicialize o banco de dados SQLite:

```bash
python models/models.py
```

---

## Uso

1. Inicie a aplicação:

```bash
python main.py
```

2. Utilize o menu para:
    - cadastrar estantes e prateleiras;
    - cadastrar, buscar e listar livros;
    - emprestar e devolver livros;
    - consultar relatórios de empréstimos.

---

## Modelagem de Dados

### Estante

Representa o móvel físico onde os livros estão organizados.

### Prateleira

Representa uma posição física dentro de uma estante.

### Livro

Representa o livro físico.
    - Possui um código único gerado via SHA-1;
    - Pode ou não estar associado a uma prateleira, dependendo do seu estado.

### Empréstimo

Representa o evento de empréstimo de um livro.
    - Registra data, pessoa e livro emprestado.

---

## Camada de Controle (Controllers)

### ControllerLivro
    - verifica_livro(self, codigo): Verifica se existe um livro com o código informado.
    - gerar_codigo_unico(self, id_livro): Gera um código único para o livro.
    - verifica_dados(self, nome, autor, categoria): Valida os dados informados para o cadastro do livro.
    - cadastrar(self, nome, autor, categoria, prateleira_id): Cadastra um novo livro.
    - alterar(self, codigo, novo_nome, novo_autor, nova_categoria, prateleira_id): Atualiza os dados de um livro existente.
    - remover(self, codigo): Remove um livro do sistema.
    - listar(self): Lista todos os livros cadastrados.
    - listar_autor(self, autor): Lista os livros de um autor específico.
    - listar_categoria(self, categoria): Lista os livros de uma categoria específica.
    - listar_livro(self, livro): Busca livros pelo nome.

### ControllerEstante
    - verifica_estante(self, nome): Verifica se existe uma estante com o nome informado.
    - verifica_dados(self, nome, qtd_prateleira): Valida os dados informados para o cadastro da estante.
    - cadastrar(self, nome, qtd_prateleira): Cadastra uma nova estante.
    - alterar(self, nome, novo_nome, qtd_prateleira): Atualiza os dados de uma estante existente.
    - remover(self, nome): Remove uma estante do sistema.
    - listar_estante(self): Lista todas as estantes cadastradas.
    - listar_prateleira(self, nome_estante): Lista todas as prateleiras de uma estante específica.

### ControllerEmprestimo
    - emprestar_livro(self, livro_id, nome_pessoa): Registra o empréstimo de um livro.
    - devolver_livro(self, livro_id): Registra a devolução de um livro emprestado.
    - listar(self): Lista todos os empréstimos registrados

---

## Próximos Passos

Algumas melhorias e evoluções que podem ser exploradas futuramente neste projeto:

- Implementação de testes unitários para os controllers e regras de negócio;
- Criação de novos tipos de relatórios (ex.: livros mais emprestados, histórico por pessoa);
- Melhoria e otimização dos processos já existentes;
- Migração do projeto para o framework Django;
- Criação de uma camada de API REST.

---

## Contribuição

1. Faça um fork do repositório.
2. Crie uma nova branch para sua funcionalidade ou correção de bug.
3. Implemente suas alterações.
4. Teste suas alterações.

------------------------------------------------------------------------------------------------------------------
# Library Management System

## 🇺🇸 Version EN-US

---

## Introduction

This project was created to solve a simple but common problem: not knowing where books are located at home.

Over time, books were placed on different shelves and compartments, making it difficult to find a specific book without physically searching multiple places. In practice, the books existed, but their locations were not controlled.

A second problem also emerged: book lending. When a book was lent to someone, there was no reliable record indicating:

- which book was borrowed;
- by whom;
- and when.

This often led to uncertainty about whether a book was on the shelf or had been lent.

---

## Project Goal

The goal of this project is to build a simple home library system that:
    - clearly shows where each book is located;
    - keeps track of borrowed books, including date and person;
    - indicates whether a book is available or borrowed.

This project is not intended to be a professional library system, but a practical solution to a real organizational problem.

---

## Approach

The solution was modeled close to the real world:
    - Shelves (Estante) represent physical furniture;
    - Compartments (Prateleira) represent specific positions within shelves;
    - Books (Livro) are associated with compartments when available;
    - Loans (Empréstimo) represent borrowing events.

When a book is borrowed, it is removed from its compartment.
When returned, it must be reassigned to a compartment.

### Naming Convention Note

Although this README uses English terms such as *Shelf* and *Compartment* for better readability, the source code preserves the original Portuguese names (`Estante` and `Prateleira`).  
This was a deliberate decision to maintain consistency with the original domain context during the initial development phase.

---

## Business Rules

- A book can only be borrowed if it is available;
- Borrowed books are not associated with any shelf compartment;
- Returned books must be reassigned to a shelf compartment;
- When a shelf is removed, its compartments are automatically removed.

---

## Technical Overview

The system was developed in Python using SQLModel and SQLite, following a simple architecture based on:
    - data models;
    - business logic (controllers);
    - user interaction (views).
    - Technologies Used
    - Python 3.10+
    - SQLModel
    - SQLAlchemy
    - SQLite
    - Object-Oriented Programming

---

## Installation
1. Clone the repository:

```bash
git clone https://github.com/kalitalima/library-management-system.git
```

2. Create and activate a virtual environment:

```bash
# Creates the virtual environment
python -m venv venv        

# Activates the environment on Windows
venv\Scripts\activate

# Activates the environment on Mac/Linux
source venv/bin/activate

```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```
4. Initialize the SQLite database:

```bash
python models/models.py
```

---

## Usage

1. Start the application:
```bash
python main.py
```

2. Follow the on-screen instructions to navigate the menu and perform various operations such as managing books, shelves, and borrowing/returning books.

---

## Data Modeling

### Shelf (Estante)

Represents the physical piece of furniture where books are organized.

### Compartment (Prateleira)

Represents a physical position within a shelf.

### Book (Livro)

Represents the physical book.
    - Has a unique code generated via SHA-1;
    - May or may not be associated with a compartment, depending on its current state.

### Loan (Emprestimo)

Represents the event of lending a book.
    - Records the date, the person, and the borrowed book.

---

## Controller

### ControllerLivro
    - verifica_livro(self, codigo): Checks if a book with the given code exists.
    - gerar_codigo_unico(self, id_livro): Generates a unique code for a book.
    - verifica_dados(self, nome, autor, categoria): Validates the input data for a book.
    - cadastrar(self, nome, autor, categoria, prateleira_id): Registers a new book.
    - alterar(self, codigo, novo_nome, novo_autor, nova_categoria, prateleira_id): Updates an existing book.
    - remover(self, codigo): Removes a book.
    - listar(self): Lists all books.
    - listar_autor(self, autor): Lists books by a specific author.
    - listar_categoria(self, categoria): Lists books by a specific category.
    - listar_livro(self, livro): Searches for books by name.

### ControllerEstante
    - verifica_estante(self, nome): Checks if a shelf with the given name exists.
    - verifica_dados(self, nome, qtd_prateleira): Validates the input data for a shelf.
    - cadastrar(self, nome, qtd_prateleira): Registers a new shelf.
    - alterar(self, nome, novo_nome, qtd_prateleira): Updates an existing shelf.
    - remover(self, nome): Removes a shelf.
    - listar_estante(self): Lists all shelves.
    - listar_prateleira(self, nome_estante): Lists all shelves within a specific shelf.

### ControllerEmprestimo
    - emprestar_livro(self, livro_id, nome_pessoa): Borrows a book.
    - devolver_livro(self, livro_id): Returns a borrowed book.
    - listar(self): Lists all borrowed books.

---

## Future Improvements

Some improvements and evolutions that could be explored in future iterations of this project:

- Implementation of unit tests for controllers and business rules;
- Creation of new types of reports (e.g., most borrowed books, loan history by person);
- Improvements and optimizations to existing processes;
- Migration of the project to the Django framework;
- Creation of a REST API layer.

---

## Contributing
    1. Fork the repository.
    2. Create a new branch for your feature or bug fix.
    3. Implement your changes.
    4. Test your changes.
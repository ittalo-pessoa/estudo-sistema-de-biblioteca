🧾 Tema do Projeto



Sistema de Gerenciamento de Biblioteca Escolar



📌 Resumo do Projeto



O projeto consiste no desenvolvimento de um sistema de gerenciamento de biblioteca utilizando a linguagem Python integrada ao banco de dados SQLite. A aplicação tem como finalidade auxiliar no controle e organização de livros em uma biblioteca escolar, permitindo o cadastro, consulta, atualização e exclusão de registros.



O sistema é executado em ambiente de terminal (console), oferecendo uma interface simples e interativa baseada em menu. Os dados dos livros são armazenados em um banco de dados local, garantindo persistência das informações.



Além disso, o projeto utiliza modularização do código, separando a lógica de acesso ao banco de dados (módulo bibDM) da interface principal, o que contribui para uma melhor organização e manutenção do sistema.



⚙️ Funcionalidades do Sistema

🟢 1. Cadastro de Livros



Permite registrar novos livros com os seguintes dados:



Autor

Editora

Título

Ano

Edição

Código (identificador único)

🔵 2. Listagem de Todos os Livros



Exibe todos os livros cadastrados no banco de dados, permitindo uma visão geral do acervo.



🟡 3. Busca por Autor



Permite localizar livros com base no nome do autor.



🟠 4. Busca por Ano



Permite consultar livros publicados em um determinado ano.



Caso não existam registros, o sistema informa que nenhum livro foi encontrado.

🟣 5. Busca por Código



Permite buscar um livro específico utilizando seu código único.



Retorna o título do livro

Caso não exista, informa que o livro não foi encontrado

🔴 6. Atualização de Cadastro



Permite atualizar informações do livro (no caso, a editora), utilizando o código como referência.



⚫ 7. Exclusão de Livro



Permite remover um livro do banco de dados com base no seu código.



⚙️ 8. Interface Interativa



O sistema possui um menu em loop que:



Apresenta opções ao usuário

Recebe dados via teclado

Permite múltiplas operações

Pergunta se o usuário deseja continuar após cada ação

🧠 Tecnologias Utilizadas

Python → desenvolvimento da aplicação

SQLite (sqlite3) → banco de dados local

SQL:

INSERT → cadastro de livros

SELECT → consultas

UPDATE → atualização

DELETE → remoção

🎯 Objetivo do Projeto



Desenvolver uma aplicação simples e funcional para gerenciamento de uma biblioteca escolar, aplicando conceitos fundamentais de:



Programação em Python

Manipulação de banco de dados

Modularização de código

Operações CRUD (Create, Read, Update, Delete)


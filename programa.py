import bibDM

print("Bem - vindo ao Sistema de Biblioteca da ECIT DOM MARCELO")
print("Escolha o que você quer fazer:")

continua = "sim"

while(continua == "sim"):
    print('1 - CADASTRAR LIVRO')
    print('2 - BUSCAR TODOS OS LIVROS')
    print('3 - BUSCAR POR AUTOR')
    print('4 - BUSCAR POR ANO')
    print('5 - BUSCAR POR CÓDIGO')
    print('6 - ATUALIZAR CADASTRO')
    print('7 - EXCLUIR LIVRO')
    escolha = int(input("Digite sua escolha: "))
    if(escolha == 1):
        autor = input("AUTOR DO LIVRO: ")
        editora = input("EDITORA DO LIVRO: ")
        titulo = input("TÍTULO DO LIVRO: ")
        ano = int(input("ANO DO LIVRO: "))
        edicao = input("EDIÇÃO DO LIVRO: ")
        codigo = int(input("CÓDIGO DO LIVRO: "))
        bibDM.cadastrarLivro(autor,editora,titulo,ano,edicao,codigo)
    elif(escolha == 2):
        livros = bibDM.buscarTodosOsLivros()
        print(livros)
    elif(escolha == 3):
        autor = input("Digite o autor que você buscar: ")
        livros = bibDM.buscarPorAutor(autor)
        print(livros)
    elif(escolha == 4):
        ano = int(input("Digite o ano do que você buscar: "))
        livros = bibDM.buscarPorAno(ano)
        print(livros)
    elif(escolha == 5):
        codigo = int(input("Informe o código que você quer buscar: "))
        livro = bibDM.buscarLivroPorCodigo(codigo)
        print(livro)
    elif(escolha == 6):
        codigo = int(input("Informe o código que você quer atualizar: "))
        editora = input("Digite a nova editora do livro : ")
        bibDM.atualizarLivro(codigo,editora)
    elif(escolha == 7):
        codigo = int(input("Informe o código que você quer deletar: "))
        bibDM.deletarLivros(codigo)
    continua = input("Você deseja escolher mais alguma opção? ")
    
print("Obrigado por usar nosso lindo sistema maravilhoso")



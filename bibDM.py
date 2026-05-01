import sqlite3

bd = sqlite3.connect("C:/Users/Ittalo Pessoa/Desktop/Sistema de Biblioteca/Biblioteca")
cursor = bd.cursor()

def cadastrarLivro(autor,editora,titulo,ano,edicao,codigo):
    cursor.execute("""INSERT INTO Livros(autor,editora,titulo,ano,edicao,codigo)
                    VALUES(?,?,?,?,?,?)""",(autor,editora,titulo,ano,edicao,codigo))
    bd.commit()
    print("Livro cadastrado com sucesso!")
    
    
def buscarTodosOsLivros():
    cursor.execute("SELECT * FROM Livros;")
    livros = cursor.fetchall()
    return livros

def buscarPorAno(ano):
    cursor.execute("SELECT * FROM Livros WHERE ano = ?;", (ano,))
    livros = cursor.fetchall()
    quantidade = len(livros)
    if(quantidade == 0):
        return "Nenhum Livro encontrado"
    return livros

def buscarPorAutor(autor):
    cursor.execute("SELECT * FROM Livros WHERE autor = ?;", (autor,))
    livros = cursor.fetchall()
    return livros

def buscarLivroPorCodigo(codigo):
    cursor.execute("""SELECT titulo FROM Livros
                            WHERE codigo = ?""",(codigo,))
    livro = cursor.fetchone()
    if(livro == None):
        return "Livro não encontrado"
    else:
        return livro

def atualizarLivro(codigo, novaEditora):
    cursor.execute("""UPDATE Livros SET editora = ?
                            WHERE codigo = ?""", (novaEditora,codigo))
    bd.commit()
    print("Livro atualizado com sucesso!")

def deletarLivros(codigo):
    cursor.execute("""DELETE FROM Livros
                            WHERE codigo = ?""", (codigo,))
    bd.commit()
    print("Livro apagado com sucesso!")
 













    
                     

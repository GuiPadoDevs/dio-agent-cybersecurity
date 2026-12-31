import sqlite3

def fazer_login(usuario, senha):
    with sqlite3.connect("banco_de_dados.db") as conexao:
        cursor = conexao.cursor()
        query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
        cursor.execute(query, (usuario, senha))
        resultado = cursor.fetchone()

    if resultado:
        return "Acesso permitido!"
    else:
        return "Acesso negado!"

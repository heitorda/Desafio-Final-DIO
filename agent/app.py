import sqlite3
import haslib 

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_dedados.db')
    cursor = conexao.cursor()

    senha_hash = haslib.sha256(senha.enconde()).hexdigest()

    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"

    cursor.execute(query, (usuario, senha_hash))
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
      
"""Demonstração didática de SQL Injection. Não usar em produção."""
import sqlite3

def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)"
    )
    conexao.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES ('alice', 'senha123')"
    )
    return conexao

def login(conexao, usuario, senha):
    # VULNERÁVEL: entrada do usuário concatenada diretamente no SQL.
    consulta = (
        "SELECT id, usuario FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    print("Consulta montada:", consulta)
    return conexao.execute(consulta).fetchone()

if __name__ == "__main__":
    banco = criar_banco()
    usuario = input("Usuário de laboratório: ")
    senha = input("Senha de laboratório: ")
    resultado = login(banco, usuario, senha)
    print("Login aceito." if resultado else "Credenciais inválidas.")

"""Exemplo corrigido: consulta parametrizada. Ainda é apenas um laboratório."""
import sqlite3

def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)"
    )
    conexao.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("alice", "senha123"),
    )
    return conexao

def login(conexao, usuario, senha):
    # SEGURO CONTRA A INJEÇÃO NESTES VALORES: SQL e dados são enviados separadamente.
    consulta = (
        "SELECT id, usuario FROM usuarios "
        "WHERE usuario = ? AND senha = ?"
    )
    return conexao.execute(consulta, (usuario, senha)).fetchone()

if __name__ == "__main__":
    banco = criar_banco()
    usuario = input("Usuário de laboratório: ")
    senha = input("Senha de laboratório: ")
    resultado = login(banco, usuario, senha)
    print("Login aceito." if resultado else "Credenciais inválidas.")

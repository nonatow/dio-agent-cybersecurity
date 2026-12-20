import sqlite3

usuario = input("Usuario: ")
senha = input("Senha: ")

conn = sqlite3.connect("usuarios.db")
cursor = conn.cursor()

query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"

cursor.execute(query, (usuario, senha))
resultado = cursor.fetchone()

if resultado:
    print("Login autorizado")
else:
    print("Login negado")

conn.close()

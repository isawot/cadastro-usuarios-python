from database import conectar, criar_tabela

criar_tabela()

def cadastrar_usuario():
    nome = input("Nome: ")
    email = input("Email: ")

    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO usuarios (nome, email) VALUES (?, ?)",
        (nome, email)
    )
    conn.commit()
    conn.close()
    print("Usuário cadastrado com sucesso!")

def listar_usuarios():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    conn.close()

    for u in usuarios:
        print(f"ID: {u[0]} | Nome: {u[1]} | Email: {u[2]}")

def atualizar_usuario():
    id_usuario = input("ID do usuário: ")
    novo_nome = input("Novo nome: ")
    novo_email = input("Novo email: ")

    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE usuarios SET nome=?, email=? WHERE id=?",
        (novo_nome, novo_email, id_usuario)
    )
    conn.commit()
    conn.close()
    print("Usuário atualizado!")

def deletar_usuario():
    id_usuario = input("ID do usuário: ")

    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id=?", (id_usuario,))
    conn.commit()
    conn.close()
    print("Usuário removido!")

while True:
    print("\n1 - Cadastrar")
    print("2 - Listar")
    print("3 - Atualizar")
    print("4 - Deletar")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar_usuario()
    elif opcao == "2":
        listar_usuarios()
    elif opcao == "3":
        atualizar_usuario()
    elif opcao == "4":
        deletar_usuario()
    elif opcao == "5":
        break
    else:
        print("Opção inválida")

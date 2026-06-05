import json # importa o módulo json para trabalhar com arquivos JSON

def listar_contatos():
    # with garante que o arquivo será fechado após a leitura. O arquivo 'contatos.json' é aberto no modo de leitura ('r') e 
    # com codificação UTF-8 para que caracteres especiais sejam lidos corretamente.
    with open('contatos.json', 'r', encoding='utf-8') as arquivo:
        contatos = json.load(arquivo)
    
    # Lê os contatos do arquivo JSON e imprime cada contato formatado com ID, nome, email e telefone.
    for contato in contatos:
        print(f"ID: {contato['id']} - Nome: {contato['nome']} - Email: {contato['email']} - Telefone: {contato['telefone']} ")

def criar_contato(nome, email, telefone):
    with open('contatos.json', 'r', encoding='utf-8') as arquivo:
        contatos = json.load(arquivo)
        
    novo_id = contatos[-1]['id'] + 1
    
    if email_existe(email):
        print(f"Email {email} já existente. Não é possivel prosseguir com o novo cadastro.")
        return
    
    novo_contato = {
        "id": novo_id,
        "nome": nome,
        "email": email,
        "telefone": telefone
    }
    
    contatos.append(novo_contato)
    
    with open('contatos.json', 'w', encoding='utf-8') as arquivo:
        json.dump(contatos, arquivo, indent=2)
        
    print(f"Contato {novo_contato['nome']} criado com sucesso!")

def atualizar_contato(id, novo_nome, novo_email, novo_telefone):
    with open('contatos.json', 'r', encoding='utf-8') as arquivo:
        contatos = json.load(arquivo)
        
    encontrado = False
        
    for contato in contatos:
        if contato["id"] == id:
            encontrado = True
            contato['nome'] = novo_nome
            contato['email'] = novo_email
            contato['telefone'] = novo_telefone
            break
    
    if not encontrado:
        print(f"ID {id} não foi encontrado.")
        return
        
    with open('contatos.json', 'w', encoding='utf-8') as arquivo:
        json.dump(contatos, arquivo, indent=2)

def excluir_contato(id):
    with open('contatos.json', 'r', encoding='utf-8') as arquivo:
        contatos = json.load(arquivo)
        
    nova_lista = []
    
    for contato in contatos:
        if contato['id'] == id:
            print(f"Contato ID {id} - {contato['nome']} deletado com sucesso!")
        else:
            nova_lista.append(contato)
            
    contatos = nova_lista
    
    with open('contatos.json', 'w', encoding='utf-8') as arquivo:
        json.dump(contatos, arquivo, indent=2)

def buscar_contato(nome):
    with open("contatos.json", "r", encoding='utf-8') as arquivo:
        contatos = json.load(arquivo)
        
    encontrados = []
    
    for contato in contatos:
        nome_digitado = nome.lower()
        nome_contato = contato['nome'].lower()
        
        if nome_digitado in nome_contato:
            encontrados.append(contato)
            
    if encontrados:
        for contato in encontrados:
            print(f"ID: {contato['id']} | Nome: {contato['nome']}")
    else:
        print("Nenhum nome encontrado.")

def id_existe(id):
    with open('contatos.json', 'r', encoding='utf-8') as arquivo:
        contatos = json.load(arquivo)
        
    for contato in contatos:
        if contato['id'] == id:
            return True
        
    return False

def email_existe(email):
    with open('contatos.json', 'r', encoding='utf-8') as arquivo:
        contatos = json.load(arquivo)
        
    for contato in contatos:
        if contato['email'] == email:
            return True
    
    return False

def menu():
    while True:
        print("\n=== MENU ===")
        print("1 - Listar contatos")
        print("2 - Criar contato")
        print("3 - Atualizar contato")
        print("4 - Excluir contato")
        print("5 - Buscar contato")
        print("0 - Sair")
        
        opcao = int(input("\nEscolha uma opção: "))
        
        if opcao == 1:
            listar_contatos()
        elif opcao == 2:
            nome = input("Nome: ")
            email = input("Email: ")
            telefone = input("Telefone: ")
            criar_contato(nome, email, telefone)
        elif opcao == 3:
            id = int(input("ID de Contato: "))
            
            if not id_existe(id):
                print(f"ID {id} não encontrado.")
            else:
                nome = input("Nome: ")
                email = input("Email: ")
                telefone = input("Telefone: ")
                atualizar_contato(id, nome, email, telefone)
        elif opcao == 4:
            id = int(input("ID do contato para deletar: "))
            
            if not id_existe(id):
                print(f"ID {id} não encontrado.")
            else:
                excluir_contato(id)
        elif opcao == 5:
            nome = input("Qual contato que você deseja buscar: ")
            buscar_contato(nome)
        elif opcao == 0:
            print("Até logo")
            break

menu()
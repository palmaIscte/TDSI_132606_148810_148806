import os
import json
import segurancaHelper as seg
from gestorThreads import TemporizadorBloqueio as temporizador, limpar_ecra as clear 
from nota import Nota
from utilizador import Utilizador



def carregar_json(nome):
    try:
        with open(nome, "r") as ficheiro:
            return json.load(ficheiro)
    except FileNotFoundError:
        return {"utilizadores": {}}
    except ValueError:
        return {"utilizadores": {}}

def guardar_json(nome, dados):
    os.makedirs("data", exist_ok=True)
    with open(nome, "w") as ficheiro:
        json.dump(dados, ficheiro, indent=4)

def adicionarNota(dados, username, password):
    utilizador = dados["utilizadores"][username]
    print("\n--- Criar Nova Nota ---")
    titulo = input("Título da nota: ")
    conteudo = input("Conteúdo da nota: ")
    titulo_cifrado = seg.cifrar_para_utilizador(titulo, password, utilizador)
    conteudo_cifrado = seg.cifrar_para_utilizador(conteudo, password, utilizador)
    nota = Nota(titulo_cifrado, conteudo_cifrado)
    utilizador["notas"].append(nota.to_dict())
    guardar_json("data/cofre.json", dados)
    print("Nota criada e cifrada com sucesso!")
    input("\nPressione ENTER para voltar ao menu do cofre...")

def listarNotas(dados, username, password):
    utilizador = dados["utilizadores"][username]
    print("\n--- As minhas notas ---")
    if len(utilizador["notas"]) > 0:
        for nota in utilizador["notas"]:
            titulo = seg.decifrar_para_utilizador(nota["titulo_cifrado"], password, utilizador)
            conteudo = seg.decifrar_para_utilizador(nota["conteudo_cifrado"], password, utilizador)
            print(f"Título: {titulo}\nConteúdo: {conteudo}\n")
    else:
        print("Não existem notas secretas.")
    input("\nPressione ENTER para voltar ao menu do cofre...")

def menu_cofre(input_username, input_palavra_passe, dados):
    utilizador = dados["utilizadores"][input_username]
    while True:   
        try:
            selecao2 = int(input(f"""
========================================
       PYVAULT: COFRE DIGITAL CLI
========================================
--- Área autenticada {input_username} ---
 1. Criar Nova Nota Secreta
 2. Listar e Decifrar Notas
 3. Terminar Sessão (Logout)
========================================
-> Escolha uma opção: """))
        except ValueError:
            print("\nOpção inválida! Por favor escreva um número.")
            continue
    
        if selecao2 == 1:
            adicionarNota(dados, input_username, input_palavra_passe)

        elif selecao2 == 2:
            listarNotas(dados, input_username, input_palavra_passe)

        elif selecao2 == 3:
            print("\nA terminar sessão...")
            return
        
        else:
            (print("\nOpção inválida! Tente novamente."))

def registarUtilizador(dados):
    utilizadores = dados["utilizadores"]
    print("\n--- Registo de Utilizador ---")
    username = input("Digite o seu username: ")
    palavra_passe = seg.pedir_password_com_asteriscos("Digite a sua password: ")

    if username in utilizadores:
        print("O username já existe. Por favor, escolha outro.")
    else:
        passwordHash = seg.criar_hash_password(palavra_passe)
        novo = Utilizador(username, passwordHash[0], passwordHash[1])
        utilizadores[username] = novo.to_dict()
        guardar_json("data/cofre.json", dados)
        print(f"Utilizador {username} registado com sucesso!")
    input("\nPressione ENTER para voltar ao menu principal...")

def autenticarUtilizador(dados, bloqueio):
    utilizadores = dados["utilizadores"]
    while True:
        if bloqueio.esta_bloqueado():
            print("\nLogin bloqueado. Aguarde.")
            break

        print("\n--- Iniciar Sessão ---")
        input_username = input("Username: ")
        input_palavra_passe = seg.pedir_password_com_asteriscos("Password: ")
        if input_username in utilizadores and seg.verificar_password(input_palavra_passe, utilizadores[input_username]["hash_password"], utilizadores[input_username]["salt"]):
            print(f"\nBem-vindo, {input_username}!")
            bloqueio.contErradas = 0
            menu_cofre(input_username, input_palavra_passe, dados)
            break
        else:
            print("\nUsername ou palavra-passe incorretos.")
            bloqueio.contErradas += 1
            if bloqueio.contErradas >= 3:
                bloqueio.iniciar_bloqueio(30)
                bloqueio.contErradas = 0
                break
            try:
                nova_tentativa = int(input("\nPressione 1 para efetuar nova tentativa ou 0 para sair: "))
                if nova_tentativa == 0:
                    break
            except ValueError:
                print("\nOpção inválida! Por favor escreva um número")

def main():
    dados = carregar_json("data/cofre.json")
    bloqueio = temporizador()
    bloqueio.contErradas = 0

    while True:
        try:
            selecao = int(input("""
    ========================================
            PYVAULT: COFRE DIGITAL CLI           
    ======================================== 
    --- MENU PRINCIPAL --- 
    1. Registo de Utilizador 
    2. Iniciar Sessão (Login) 
    0. Sair do Programa
    -> Escolha uma opção: """))
        except ValueError:
            print("\nOpção inválida! Por favor escreva um número.")
            continue

        if selecao == 1:
            registarUtilizador(dados)

        elif selecao == 2:
            autenticarUtilizador(dados, bloqueio)

        elif selecao == 0:
            print("\nSaindo do programa...")
            bloqueio.parar_forcado()
            break
            
        else:
            print("\nOpção inválida! Tente novamente.")
if __name__ == "__main__":
    main()

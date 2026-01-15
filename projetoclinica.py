from collections import deque

def exibir_menu():
    print("\n=== MENU PRINCIPAL ===")
    print("1. Cadastrar paciente")
    print("2. Exibir estatísticas")
    print("3. Buscar paciente por nome")
    print("4. Listar todos os pacientes")
    print("5. Verificar atendimento de um paciente")
    print("6. Gerenciar fila de atendimento (ordem de chegada)")
    print("7. Sair")

# ---------------------------
# CADASTRO DE PACIENTES
# ---------------------------
def cadastrar_paciente(pacientes):
    print("\n--- Cadastro de Paciente ---")
    nome = input("Nome: ").strip()
    if not nome:
        print("⚠ Nome não pode ser vazio.")
        return
    try:
        idade = int(input("Idade: "))
    except ValueError:
        print("⚠ Idade inválida! Digite um número inteiro.")
        return
    telefone = input("Telefone: ").strip()

    paciente = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone,
        "atendimento": None
    }
    pacientes.append(paciente)
    print(f"✅ Paciente '{nome}' cadastrado com sucesso!")

# ---------------------------
# ESTATÍSTICAS
# ---------------------------
def exibir_estatisticas(pacientes):
    print("\n--- Estatísticas ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    total = len(pacientes)
    idades = [p["idade"] for p in pacientes]
    media = sum(idades) / total
    mais_novo = min(pacientes, key=lambda p: p["idade"])
    mais_velho = max(pacientes, key=lambda p: p["idade"])

    print(f"Número total de pacientes: {total}")
    print(f"Idade média dos pacientes: {media:.1f} anos")
    print(f"Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")

# ---------------------------
# BUSCA
# ---------------------------
def buscar_paciente(pacientes):
    print("\n--- Buscar Paciente ---")
    nome_busca = input("Digite o nome do paciente: ").strip().lower()
    encontrados = [p for p in pacientes if nome_busca in p["nome"].lower()]

    if encontrados:
        print(f"\n{len(encontrados)} paciente(s) encontrado(s):")
        for p in encontrados:
            status = p["atendimento"] if p["atendimento"] else "Não verificado"
            print(f"- Nome: {p['nome']} | Idade: {p['idade']} | Telefone: {p['telefone']} | Atendimento: {status}")
    else:
        print("⚠ Nenhum paciente encontrado com esse nome.")

# ---------------------------
# LISTAR PACIENTES
# ---------------------------
def listar_pacientes(pacientes):
    print("\n--- Lista de Pacientes ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    for i, p in enumerate(pacientes, start=1):
        status = p["atendimento"] if p["atendimento"] else "Não verificado"
        print(f"{i}. Nome: {p['nome']} | Idade: {p['idade']} | Telefone: {p['telefone']} | Atendimento: {status}")

# ---------------------------
# CONTROLE DE ACESSO AUTOMÁTICO
# ---------------------------
def verificar_atendimento(pacientes):
    print("\n--- Verificação de Atendimento ---")
    if not pacientes:
        print("⚠ Nenhum paciente cadastrado!")
        return

    listar_pacientes(pacientes)

    try:
        indice = int(input("\nDigite o número do paciente que deseja verificar: ")) - 1
        if indice < 0 or indice >= len(pacientes):
            print("⚠ Número inválido!")
            return
    except ValueError:
        print("⚠ Entrada inválida! Digite um número.")
        return

    paciente = pacientes[indice]
    print(f"\n🔎 Verificando atendimento para: {paciente['nome']}")

    print("\nResponda com V (verdadeiro) ou F (falso):")
    A = input("Paciente tem agendamento? (V/F): ").strip().upper() == "V"
    B = input("Documentos em dia (RG/CPF válidos)? (V/F): ").strip().upper() == "V"
    C = input("Há médico disponível no horário? (V/F): ").strip().upper() == "V"
    D = input("Pagamentos anteriores em dia? (V/F): ").strip().upper() == "V"

    consulta_normal = (A and B and C) or (B and C and D)
    emergencia = C and (B or D)

    print("\n--- Resultado ---")
    print(f"Consulta Normal: {'✅ Pode ser atendido' if consulta_normal else '❌ Não pode ser atendido'}")
    print(f"Emergência: {'✅ Pode ser atendido' if emergencia else '❌ Não pode ser atendido'}")

    if not consulta_normal and not emergencia:
        status = "❌ Nenhum atendimento permitido"
    elif consulta_normal and not emergencia:
        status = "🟦 Consulta Normal"
    elif emergencia and not consulta_normal:
        status = "🟨 Emergência"
    else:
        status = "🟩 Ambas modalidades"

    paciente["atendimento"] = status
    print(f"\n Registro atualizado para o paciente '{paciente['nome']}'.")

# ---------------------------
# FILA DE ATENDIMENTO (CONTÍNUA)
# ---------------------------
def gerenciar_fila(fila):
    while True:
        print("\n=== GERENCIAMENTO DE FILA ===")
        print("1. Adicionar paciente à fila")
        print("2. Chamar próximo paciente (atender)")
        print("3. Mostrar fila atual")
        print("4. Voltar ao menu principal")
        opc = input("Escolha uma opção: ").strip()

        if opc == "1":
            nome = input("Nome do paciente: ").strip()
            cpf = input("CPF do paciente: ").strip()
            fila.append({"nome": nome, "cpf": cpf})
            print(f"✅ Paciente '{nome}' adicionado à fila.")
        elif opc == "2":
            if fila:
                prox = fila.popleft()
                print(f" Próximo paciente chamado: {prox['nome']} | CPF: {prox['cpf']}")
            else:
                print("⚠ Nenhum paciente na fila.")
        elif opc == "3":
            if fila:
                print("\n🕒 Pacientes na fila:")
                for i, p in enumerate(fila, start=1):
                    print(f"{i}. {p['nome']} | CPF: {p['cpf']}")
            else:
                print("⚠ Fila vazia.")
        elif opc == "4":
            print("↩ Retornando ao menu principal...")
            break
        else:
            print("⚠ Opção inválida. Tente novamente.")

# ---------------------------
# PROGRAMA PRINCIPAL
# ---------------------------
def main():
    pacientes = []
    fila = deque()  # fila persistente durante a execução

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_paciente(pacientes)
        elif opcao == "2":
            exibir_estatisticas(pacientes)
        elif opcao == "3":
            buscar_paciente(pacientes)
        elif opcao == "4":
            listar_pacientes(pacientes)
        elif opcao == "5":
            verificar_atendimento(pacientes)
        elif opcao == "6":
            gerenciar_fila(fila)
        elif opcao == "7":
            print("Encerrando o programa...")
            break
        else:
            print("⚠ Opção inválida! Tente novamente.")

# Execução principal
if __name__ == "__main__":
    main()

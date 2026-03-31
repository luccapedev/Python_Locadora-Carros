from datetime import datetime


# Classes base
class Carro:
    def __init__(self, categoria, transmissao, combustivel, marca, modelo):
        self.categoria = categoria
        self.transmissao = transmissao
        self.combustivel = combustivel
        self.marca = marca
        self.modelo = modelo


class CarroLocadora(Carro):
    def __init__(self, categoria, transmissao, combustivel, marca, modelo, ano, placa):
        super().__init__(categoria, transmissao, combustivel, marca, modelo)
        self.ano = ano
        self.placa = placa
        self.disponivel = True

    def __str__(self):
        status = "Disponível" if self.disponivel else "Alugado"
        return (f"{self.marca} {self.modelo} | Categoria: {self.categoria}, "
                f"Transmissão: {self.transmissao}, Combustível: {self.combustivel}, "
                f"Ano: {self.ano}, Placa: {self.placa}, Status: {status}")


class Cliente:
    def __init__(self, nome, cpf, rg):
        self.nome = nome
        self.cpf = cpf
        self.rg = rg

    def __str__(self):
        return f"Cliente: {self.nome}, CPF: {self.cpf}, RG: {self.rg}"


class Locacao:
    def __init__(self, cliente, carro, data_inicio, data_fim):
        self.cliente = cliente
        self.carro = carro
        self.data_inicio = data_inicio
        self.data_fim = data_fim
        carro.disponivel = False  # Marca o carro como alugado

    def __str__(self):
        return (f"Carro Alugado\n{self.carro}\n{self.cliente}\n"
                f"Período: {self.data_inicio.strftime('%d/%m/%Y')} a {self.data_fim.strftime('%d/%m/%Y')}")


# Listas de armazenamento
carros = []
clientes = []
locacoes = []


# Funções auxiliares
def cadastrar_veiculo():
    categoria = input("Entre com o nome da categoria: ")
    transmissao = input("Informe a Transmissão: ")
    combustivel = input("Informe o tipo de Combustível: ")
    marca = input("Informe a Marca: ")
    modelo = input("Informe o Modelo: ")
    ano = int(input("Ano: "))
    placa = input("Placa: ")
    carro = CarroLocadora(categoria, transmissao, combustivel, marca, modelo, ano, placa)
    carros.append(carro)
    print("Carro cadastrado com sucesso!\n")


def cadastrar_cliente():
    nome = input("Nome: ")
    cpf = input("CPF: ")
    rg = input("RG: ")
    cliente = Cliente(nome, cpf, rg)
    clientes.append(cliente)
    print("Cliente cadastrado com sucesso!\n")


def realizar_locacao():
    # Filtra carros disponíveis no momento
    disponiveis = [carro for carro in carros if carro.disponivel]
    if not disponiveis:
        print("Não há carros disponíveis no momento para locação.\n")
        return

    print("Carros disponíveis:")
    for i, carro in enumerate(disponiveis, start=1):
        print(f"{i}) {carro}")

    try:
        carro_escolhido = int(input("Escolha o número do carro: ")) - 1
        carro = disponiveis[carro_escolhido]
    except (ValueError, IndexError):
        print("Escolha inválida!\n")
        return

    cpf_cliente = input("Qual o CPF do cliente: ")
    cliente = next((c for c in clientes if c.cpf == cpf_cliente), None)
    if not cliente:
        print("Cliente não encontrado!\n")
        return

    try:
        data_inicio = datetime.strptime(input("Qual o início da locação (dd/mm/aaaa): "), "%d/%m/%Y")
        data_fim = datetime.strptime(input("Qual o fim da locação (dd/mm/aaaa): "), "%d/%m/%Y")
    except ValueError:
        print("Formato de data inválido!\n")
        return

    # Verifica conflitos com locações já existentes do mesmo carro
    for loc in locacoes:
        if loc.carro == carro:
            if not (data_fim < loc.data_inicio or data_inicio > loc.data_fim):
                print(f"Erro: Este carro já está alugado no período "
                      f"{loc.data_inicio.strftime('%d/%m/%Y')} a {loc.data_fim.strftime('%d/%m/%Y')}\n")
                return

    # Cria a locação se não houver conflito
    locacao = Locacao(cliente, carro, data_inicio, data_fim)
    locacoes.append(locacao)
    print("Locação realizada com sucesso!\n")


def relatorio_locacao():
    if not locacoes:
        print("Nenhuma locação registrada.\n")
        return
    for loc in locacoes:
        print(loc)
        print("-" * 30)


# Menu principal
def menu():
    while True:
        print("Bem-vindo a Locadora Boa Viagem, escolha uma das opções abaixo:")
        print("1) Cadastrar um Novo Veiculo")
        print("2) Cadastrar um Novo Cliente")
        print("3) Realizar a locação de um Veículo")
        print("4) Relatório de locação")
        print("5) Sair")
        opcao = input("Escolha uma das opções: ")

        if opcao == "1":
            cadastrar_veiculo()
        elif opcao == "2":
            cadastrar_cliente()
        elif opcao == "3":
            realizar_locacao()
        elif opcao == "4":
            relatorio_locacao()
        elif opcao == "5":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!\n")


# Executa o menu
menu()
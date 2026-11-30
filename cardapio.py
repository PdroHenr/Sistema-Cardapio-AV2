from auth import ler_opcao_numerica, ler_texto_obrigatorio, limpar_linha, pausar

CATEGORIAS_ACOMPANHAMENTO = [
    "arroz",
    "feijao",
    "macarrao",
    "salada",
    "farofa",
]


def criar_cardapio_inicial():
    """Retorna as listas em memória com o cardápio padrão da Casa Sertaneja."""
    proteinas = [
        "Picanha na brasa",
        "Frango grelhado",
        "Carne de sol acebolada",
        "Costelinha suína",
        "Filé de tilápia",
    ]

    acompanhamentos = {
        "arroz": [
            "Arroz branco soltinho",
            "Arroz de leite",
            "Arroz à grega",
            "Baião de dois",
        ],
        "feijao": [
            "Feijão carioca",
            "Feijão preto",
            "Feijão tropeiro",
            "Feijão verde cremoso",
        ],
        "macarrao": [
            "Macarrão espaguete ao alho e óleo",
            "Macarrão parafuso ao molho vermelho",
            "Macarrão penne ao molho branco",
            "Macarrão à bolonhesa",
        ],
        "salada": [
            "Alface, tomate e cebola",
            "Salada de repolho com cenoura",
            "Vinagrete tradicional",
            "Salada de batata com maionese",
        ],
        "farofa": [
            "Farofa de manteiga da terra",
            "Farofa de calabresa",
            "Farofa de bacon e ovo",
            "Farofa d'água",
        ],
    }

    sucos = [
        "Suco de laranja",
        "Suco de limão",
        "Suco de maracujá",
        "Suco de goiaba",
        "Suco de abacaxi",
    ]

    refrigerantes = [
        "Coca-Cola lata",
        "Coca-Cola KS",
        "Coca-Cola 1 litro",
    ]

    return {
        "proteinas": proteinas,
        "acompanhamentos": acompanhamentos,
        "sucos": sucos,
        "refrigerantes": refrigerantes,
    }


def _selecionar_grupo_cardapio(cardapio):
    """Permite escolher qual lista do cardápio será consultada ou alterada."""
    print("\nEscolha a seção do cardápio:")
    print("1 - Proteínas")
    print("2 - Acompanhamentos")
    print("3 - Sucos (fixos)")
    print("4 - Refrigerantes (fixos)")
    opcao = ler_opcao_numerica("Opção: ", 1, 4)

    if opcao == 1:
        return "proteinas", None, cardapio["proteinas"]
    if opcao == 2:
        print("\nQual acompanhamento?")
        for idx, nome in enumerate(CATEGORIAS_ACOMPANHAMENTO, start=1):
            print(f"{idx} - {nome.capitalize()}")
        sub = ler_opcao_numerica("Categoria: ", 1, len(CATEGORIAS_ACOMPANHAMENTO))
        cat = CATEGORIAS_ACOMPANHAMENTO[sub - 1]
        return "acompanhamentos", cat, cardapio["acompanhamentos"][cat]
    if opcao == 3:
        return "sucos", None, cardapio["sucos"]
    return "refrigerantes", None, cardapio["refrigerantes"]


def consultar_cardapio(cardapio):
    """Exibe todo o cardápio atual armazenado em memória."""
    limpar_linha()
    print("CARDÁPIO DO DIA — CASA SERTANEJA")
    limpar_linha()

    print("\n[PROTEÍNAS]")
    if not cardapio["proteinas"]:
        print("  Nenhuma proteína cadastrada.")
    else:
        for i, item in enumerate(cardapio["proteinas"], start=1):
            print(f"  {i}. {item}")

    print("\n[ACOMPANHAMENTOS]")
    for cat in CATEGORIAS_ACOMPANHAMENTO:
        itens = cardapio["acompanhamentos"][cat]
        print(f"  * {cat.capitalize()}:")
        if not itens:
            print("    (sem opções cadastradas)")
        else:
            for i, item in enumerate(itens, start=1):
                print(f"    {i}. {item}")

    print("\n[SUCOS]")
    for i, item in enumerate(cardapio["sucos"], start=1):
        print(f"  {i}. {item}")

    print("\n[REFRIGERANTES]")
    for i, item in enumerate(cardapio["refrigerantes"], start=1):
        print(f"  {i}. {item}")

    pausar()


def cadastrar_item_cardapio(cardapio):
    """Cadastra um novo item na lista escolhida (Create)."""
    _, _, lista_alvo = _selecionar_grupo_cardapio(cardapio)
    novo_item = ler_texto_obrigatorio("Digite o nome do novo item: ")

    if any(item.lower() == novo_item.lower() for item in lista_alvo):
        print("Esse item já está cadastrado nessa seção.")
    else:
        lista_alvo.append(novo_item)
        print(f"Item '{novo_item}' cadastrado com sucesso!")

    pausar()


def alterar_item_cardapio(cardapio):
    """Altera o nome de um item existente na lista escolhida (Update)."""
    _, _, lista_alvo = _selecionar_grupo_cardapio(cardapio)
    if not lista_alvo:
        print("Não há itens nessa seção para alterar.")
        pausar()
        return

    print("\nItens disponíveis para alterar:")
    for i, item in enumerate(lista_alvo, start=1):
        print(f"  {i}. {item}")

    indice = ler_opcao_numerica("Número do item a alterar: ", 1, len(lista_alvo))
    novo_nome = ler_texto_obrigatorio("Digite o novo nome do item: ")
    antigo = lista_alvo[indice - 1]
    lista_alvo[indice - 1] = novo_nome
    print(f"Item alterado de '{antigo}' para '{novo_nome}'!")
    pausar()


def excluir_item_cardapio(cardapio):
    """Exclui um item da lista escolhida (Delete)."""
    _, _, lista_alvo = _selecionar_grupo_cardapio(cardapio)
    if not lista_alvo:
        print("Não há itens nessa seção para excluir.")
        pausar()
        return

    print("\nItens disponíveis para excluir:")
    for i, item in enumerate(lista_alvo, start=1):
        print(f"  {i}. {item}")

    indice = ler_opcao_numerica("Número do item a excluir: ", 1, len(lista_alvo))
    removido = lista_alvo.pop(indice - 1)
    print(f"Item '{removido}' removido do cardápio!")
    pausar()


def gerenciar_cardapio(cardapio):
    """Submenu CRUD do cardápio do dia."""
    while True:
        limpar_linha()
        print("GERENCIAR CARDÁPIO DO DIA (CRUD)")
        limpar_linha()
        print("1 - Consultar cardápio completo")
        print("2 - Cadastrar novo item")
        print("3 - Alterar item existente")
        print("4 - Excluir item")
        print("0 - Voltar ao menu principal")

        opcao = ler_opcao_numerica("Escolha uma opção: ", 0, 4)
        if opcao == 1:
            consultar_cardapio(cardapio)
        elif opcao == 2:
            cadastrar_item_cardapio(cardapio)
        elif opcao == 3:
            alterar_item_cardapio(cardapio)
        elif opcao == 4:
            excluir_item_cardapio(cardapio)
        elif opcao == 0:
            breakS
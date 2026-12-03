from datetime import datetime

from auth import ler_opcao_numerica, ler_texto_obrigatorio, limpar_linha, pausar
from cardapio import CATEGORIAS_ACOMPANHAMENTO
from comanda import imprimir_comanda
from cores import AMARELO, CIANO, NEGRITO, VERDE, VERMELHO, estilizar


def _escolher_proteinas(lista_proteinas):
    """Permite escolher até 2 proteínas do cardápio do dia."""
    escolhidas = []
    if not lista_proteinas:
        print(estilizar("\nNenhuma proteína disponível no cardápio hoje.", VERMELHO))
        return escolhidas

    for passo in range(1, 3):
        limpar_linha()
        print(estilizar(f"ESCOLHA DE PROTEÍNA ({passo}/2)", AMARELO, NEGRITO))
        limpar_linha()
        for idx, item in enumerate(lista_proteinas, start=1):
            print(f"  {estilizar(str(idx), CIANO)} - {item}")
        zero_texto = "Não quero mais proteína" if passo == 2 else "Sem proteína"
        print(f"  {estilizar('0', CIANO)} - {zero_texto}")

        opcao = ler_opcao_numerica("Opção: ", 0, len(lista_proteinas))
        if opcao == 0:
            break
        escolhidas.append(lista_proteinas[opcao - 1])
        print(estilizar(f"-> Adicionado: {lista_proteinas[opcao - 1]}", VERDE))

    return escolhidas


def _escolher_acompanhamentos(acompanhamentos_dia):
    """Permite escolher até 1 opção de cada categoria de acompanhamento."""
    selecionados = {}
    for categoria in CATEGORIAS_ACOMPANHAMENTO:
        opcoes = acompanhamentos_dia.get(categoria, [])
        if not opcoes:
            continue

        limpar_linha()
        print(estilizar(f"ACOMPANHAMENTO — {categoria.upper()} (máx. 1)", AMARELO, NEGRITO))
        limpar_linha()
        for idx, item in enumerate(opcoes, start=1):
            print(f"  {estilizar(str(idx), CIANO)} - {item}")
        print(f"  {estilizar('0', CIANO)} - Sem {categoria}")

        escolha = ler_opcao_numerica("Opção: ", 0, len(opcoes))
        if escolha > 0:
            selecionados[categoria] = opcoes[escolha - 1]
            print(estilizar(f"-> Adicionado: {opcoes[escolha - 1]}", VERDE))

    return selecionados


def _escolher_bebidas(lista_bebidas, titulo, opcao_zero):
    """Permite escolher até 1 bebida de uma lista fixa."""
    if not lista_bebidas:
        return []

    limpar_linha()
    print(estilizar(f"ESCOLHA DE {titulo.upper()} (máx. 1)", AMARELO, NEGRITO))
    limpar_linha()
    for idx, item in enumerate(lista_bebidas, start=1):
        print(f"  {estilizar(str(idx), CIANO)} - {item}")
    print(f"  {estilizar('0', CIANO)} - {opcao_zero}")

    opcao = ler_opcao_numerica("Opção: ", 0, len(lista_bebidas))
    if opcao == 0:
        return []

    escolhida = lista_bebidas[opcao - 1]
    print(estilizar(f"-> Adicionado: {escolhida}", VERDE))
    return [escolhida]


def registrar_pedido(pedidos, cardapio, modalidade):
    """Conduz o fluxo completo de criação de um pedido e imprime a comanda."""
    limpar_linha()
    print(estilizar(f"NOVO PEDIDO — {modalidade.upper()}", AMARELO, NEGRITO))
    limpar_linha()

    cliente = ler_texto_obrigatorio("Nome do cliente: ")
    if modalidade == "Comer Aqui":
        detalhe_local = ler_texto_obrigatorio("Número da mesa: ")
    elif modalidade == "Entrega":
        detalhe_local = ler_texto_obrigatorio("Endereço completo para entrega: ")
    else:
        detalhe_local = "Balcão (Retirada)"

    proteinas = _escolher_proteinas(cardapio["proteinas"])
    acompanhamentos = _escolher_acompanhamentos(cardapio["acompanhamentos"])
    sucos = _escolher_bebidas(cardapio["sucos"], "Sucos", "Sem suco")
    refrigerantes = _escolher_bebidas(cardapio["refrigerantes"], "Refrigerantes", "Sem refrigerante")

    limpar_linha()
    observacao = input(estilizar("Observação do pedido (ou ENTER para nenhuma): ", CIANO)).strip()

    numero_pedido = 1 if not pedidos else pedidos[-1]["numero"] + 1
    data_hora_atual = datetime.now().strftime("%d/%m/%Y às %H:%M")

    novo_pedido = {
        "numero": numero_pedido,
        "data_hora": data_hora_atual,
        "modalidade": modalidade,
        "cliente": cliente,
        "detalhe_local": detalhe_local,
        "proteinas": proteinas,
        "acompanhamentos": acompanhamentos,
        "sucos": sucos,
        "refrigerantes": refrigerantes,
        "observacao": observacao,
        "status": "Em preparo",
    }

    pedidos.append(novo_pedido)
    print(estilizar("\nPedido registrado com sucesso! Gerando comanda...", VERDE, NEGRITO))
    imprimir_comanda(novo_pedido)
    pausar()


def reimprimir_ultima_comanda(pedidos):
    """Reimprime a última comanda registrada na memória."""
    if not pedidos:
        print(estilizar("\nNenhum pedido registrado ainda nesta sessão.", VERMELHO))
        pausar()
        return

    imprimir_comanda(pedidos[-1])
    pausar()


def _buscar_pedido_por_numero(pedidos):
    """Localiza um pedido na lista em memória pelo seu número."""
    if not pedidos:
        print(estilizar("\nNenhum pedido registrado no momento.", VERMELHO))
        return None

    print(estilizar("\nPedidos registrados:", CIANO, NEGRITO))
    for p in pedidos:
        print(
            f"  #{p['numero']:03d} | {p['modalidade']} | {p['cliente']} | "
            f"Status: {estilizar(p['status'], VERDE)}"
        )

    num = ler_opcao_numerica("\nDigite o número do pedido: ", 1, 99999)
    for p in pedidos:
        if p["numero"] == num:
            return p

    print(estilizar("Pedido não encontrado.", VERMELHO))
    return None


def gerenciar_pedidos(pedidos):
    """Submenu CRUD dos pedidos/comandas registrados na sessão."""
    while True:
        limpar_linha()
        print(estilizar("GERENCIAR PEDIDOS / COMANDAS (CRUD)", AMARELO, NEGRITO))
        limpar_linha()
        print(f"{estilizar('1', CIANO)} - Listar todos os pedidos")
        print(f"{estilizar('2', CIANO)} - Consultar / imprimir comanda específica")
        print(f"{estilizar('3', CIANO)} - Alterar status ou observação de um pedido")
        print(f"{estilizar('4', CIANO)} - Cancelar / excluir pedido")
        print(f"{estilizar('0', CIANO)} - Voltar ao menu principal")

        opcao = ler_opcao_numerica("Escolha uma opção: ", 0, 4)

        if opcao == 1:
            if not pedidos:
                print(estilizar("\nNenhum pedido registrado.", VERMELHO))
            else:
                print(estilizar("\n--- LISTA DE PEDIDOS ---", AMARELO, NEGRITO))
                for p in pedidos:
                    print(
                        f"#{p['numero']:03d} | {p['modalidade']} | Cliente: {p['cliente']} "
                        f"({p['detalhe_local']}) | Status: {estilizar(p['status'], VERDE)}"
                    )
            pausar()

        elif opcao == 2:
            pedido = _buscar_pedido_por_numero(pedidos)
            if pedido:
                imprimir_comanda(pedido)
            pausar()

        elif opcao == 3:
            pedido = _buscar_pedido_por_numero(pedidos)
            if pedido:
                print(estilizar("\nO que deseja alterar?", CIANO, NEGRITO))
                print("1 - Status (Em preparo / Pronto / Entregue)")
                print("2 - Observação")
                sub = ler_opcao_numerica("Opção: ", 1, 2)
                if sub == 1:
                    print("1 - Em preparo | 2 - Pronto | 3 - Entregue")
                    st = ler_opcao_numerica("Novo status: ", 1, 3)
                    status_map = {1: "Em preparo", 2: "Pronto", 3: "Entregue"}
                    pedido["status"] = status_map[st]
                    print(estilizar("Status atualizado com sucesso!", VERDE))
                else:
                    pedido["observacao"] = input(estilizar("Nova observação: ", CIANO)).strip()
                    print(estilizar("Observação atualizada com sucesso!", VERDE))
            pausar()

        elif opcao == 4:
            pedido = _buscar_pedido_por_numero(pedidos)
            if pedido:
                pedidos.remove(pedido)
                print(estilizar(f"Pedido #{pedido['numero']:03d} removido com sucesso!", VERDE))
            pausar()

        elif opcao == 0:
            break


def exibir_resumo_dia(pedidos):
    """Exibe métricas resumidas dos pedidos registrados na sessão."""
    limpar_linha()
    print(estilizar("RESUMO DO DIA — CASA SERTANEJA", AMARELO, NEGRITO))
    limpar_linha()

    total = len(pedidos)
    print(f"{estilizar('Total de pedidos registrados:', CIANO)} {estilizar(str(total), VERDE, NEGRITO)}")

    if total == 0:
        pausar()
        return

    contagem_modalidade = {"Comer Aqui": 0, "Retirada": 0, "Entrega": 0}
    contagem_proteinas = {}

    for p in pedidos:
        mod = p["modalidade"]
        contagem_modalidade[mod] = contagem_modalidade.get(mod, 0) + 1
        for prot in p["proteinas"]:
            contagem_proteinas[prot] = contagem_proteinas.get(prot, 0) + 1

    print(estilizar("\nPor modalidade:", CIANO, NEGRITO))
    for mod, qtd in contagem_modalidade.items():
        print(f"  - {mod}: {qtd}")

    print(estilizar("\nProteínas mais pedidas:", CIANO, NEGRITO))
    if not contagem_proteinas:
        print("  - Nenhuma proteína pedida ainda.")
    else:
        ranking = sorted(contagem_proteinas.items(), key=lambda x: x[1], reverse=True)
        for prot, qtd in ranking:
            print(f"  - {prot}: {qtd}x")

    pausar()
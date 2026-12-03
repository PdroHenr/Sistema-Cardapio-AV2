from datetime import datetime


def imprimir_comanda(pedido):
    """Exibe a comanda formatada do pedido diretamente no terminal."""
    data_hora = pedido.get("data_hora") or datetime.now().strftime("%d/%m/%Y às %H:%M")

    print("\n" + "=" * 48)
    print("        CASA SERTANEJA — COMANDA DE PEDIDO")
    print("=" * 48)
    print(f"Pedido Nº : #{pedido['numero']:03d}")
    print(f"Data/Hora : {data_hora}")
    print(f"Modalidade: {pedido['modalidade']}")
    print(f"Cliente   : {pedido['cliente']}")

    if pedido["modalidade"] == "Comer Aqui":
        print(f"Mesa      : {pedido['detalhe_local']}")
    elif pedido["modalidade"] == "Entrega":
        print(f"Endereço  : {pedido['detalhe_local']}")
    else:
        print(f"Local     : {pedido['detalhe_local']}")

    print(f"Status    : {pedido['status']}")
    print("-" * 48)

    print("PROTEÍNAS ESCOLHIDAS:")
    if not pedido["proteinas"]:
        print("  - Nenhuma proteína selecionada")
    else:
        for prot in pedido["proteinas"]:
            print(f"  - {prot}")

    print("\nACOMPANHAMENTOS:")
    if not pedido["acompanhamentos"]:
        print("  - Nenhum acompanhamento selecionado")
    else:
        for categoria, item in pedido["acompanhamentos"].items():
            print(f"  - {categoria.capitalize()}: {item}")

    print("\nBEBIDAS:")
    if not pedido["sucos"] and not pedido["refrigerantes"]:
        print("  - Nenhuma bebida selecionada")
    else:
        for suco in pedido["sucos"]:
            print(f"  - {suco}")
        for refri in pedido["refrigerantes"]:
            print(f"  - {refri}")

    print("-" * 48)
    obs = pedido["observacao"] if pedido["observacao"] else "Sem observações."
    print(f"OBSERVAÇÃO: {obs}")
    print("=" * 48 + "\n")
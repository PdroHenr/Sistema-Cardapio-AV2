from datetime import datetime

from cores import AMARELO, CIANO, NEGRITO, VERDE, estilizar


def imprimir_comanda(pedido):
    """Exibe a comanda formatada do pedido diretamente no terminal."""
    data_hora = pedido.get("data_hora") or datetime.now().strftime("%d/%m/%Y às %H:%M")
    borda = estilizar("=" * 48, AMARELO)
    divisor = estilizar("-" * 48, AMARELO)

    print("\n" + borda)
    print(estilizar("        CASA SERTANEJA — COMANDA DE PEDIDO", AMARELO, NEGRITO))
    print(borda)
    print(f"{estilizar('Pedido Nº :', CIANO)} #{pedido['numero']:03d}")
    print(f"{estilizar('Data/Hora :', CIANO)} {data_hora}")
    print(f"{estilizar('Modalidade:', CIANO)} {pedido['modalidade']}")
    print(f"{estilizar('Cliente   :', CIANO)} {pedido['cliente']}")

    if pedido["modalidade"] == "Comer Aqui":
        print(f"{estilizar('Mesa      :', CIANO)} {pedido['detalhe_local']}")
    elif pedido["modalidade"] == "Entrega":
        print(f"{estilizar('Endereço  :', CIANO)} {pedido['detalhe_local']}")
    else:
        print(f"{estilizar('Local     :', CIANO)} {pedido['detalhe_local']}")

    print(f"{estilizar('Status    :', CIANO)} {estilizar(pedido['status'], VERDE, NEGRITO)}")
    print(divisor)

    print(estilizar("PROTEÍNAS ESCOLHIDAS:", CIANO, NEGRITO))
    if not pedido["proteinas"]:
        print("  - Nenhuma proteína selecionada")
    else:
        for prot in pedido["proteinas"]:
            print(f"  - {prot}")

    print(estilizar("\nACOMPANHAMENTOS:", CIANO, NEGRITO))
    if not pedido["acompanhamentos"]:
        print("  - Nenhum acompanhamento selecionado")
    else:
        for categoria, item in pedido["acompanhamentos"].items():
            print(f"  - {categoria.capitalize()}: {item}")

    print(estilizar("\nBEBIDAS:", CIANO, NEGRITO))
    if not pedido["sucos"] and not pedido["refrigerantes"]:
        print("  - Nenhuma bebida selecionada")
    else:
        for suco in pedido["sucos"]:
            print(f"  - {suco}")
        for refri in pedido["refrigerantes"]:
            print(f"  - {refri}")

    print(divisor)
    obs = pedido["observacao"] if pedido["observacao"] else "Sem observações."
    print(f"{estilizar('OBSERVAÇÃO:', CIANO, NEGRITO)} {obs}")
    print(borda + "\n")
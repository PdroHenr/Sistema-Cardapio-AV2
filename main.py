from auth import ler_opcao_numerica, limpar_linha, pausar, verificar_senha_admin
from cardapio import criar_cardapio_inicial, gerenciar_cardapio
from cores import AMARELO, CIANO, NEGRITO, VERDE, estilizar
from pedidos import (
    exibir_resumo_dia,
    gerenciar_pedidos,
    registrar_pedido,
    reimprimir_ultima_comanda,
)


def _menu_administrativo(cardapio, pedidos):
    """Submenu protegido por senha administrativa (12345)."""
    while True:
        limpar_linha()
        print(estilizar("ÁREA ADMINISTRATIVA — CASA SERTANEJA", AMARELO, NEGRITO))
        limpar_linha()
        print(f"{estilizar('1', CIANO)} - Gerenciar cardápio do dia (CRUD)")
        print(f"{estilizar('2', CIANO)} - Gerenciar pedidos / comandas (CRUD)")
        print(f"{estilizar('3', CIANO)} - Ver resumo do dia")
        print(f"{estilizar('0', CIANO)} - Voltar ao menu principal")

        opcao = ler_opcao_numerica("Escolha uma opção: ", 0, 3)
        if opcao == 1:
            gerenciar_cardapio(cardapio)
        elif opcao == 2:
            gerenciar_pedidos(pedidos)
        elif opcao == 3:
            exibir_resumo_dia(pedidos)
        elif opcao == 0:
            break


def main():
    cardapio = criar_cardapio_inicial()
    pedidos = []

    while True:
        limpar_linha()
        print(estilizar("     RESTAURANTE CASA SERTANEJA — TERMINAL", AMARELO, NEGRITO))
        limpar_linha()
        print(f"{estilizar('1', CIANO)} - Novo pedido: Comer Aqui")
        print(f"{estilizar('2', CIANO)} - Novo pedido: Retirada")
        print(f"{estilizar('3', CIANO)} - Novo pedido: Entrega")
        print(f"{estilizar('4', CIANO)} - Reimprimir última comanda")
        print(f"{estilizar('5', CIANO)} - Área administrativa (senha)")
        print(f"{estilizar('0', CIANO)} - Sair do sistema")

        opcao = ler_opcao_numerica("Escolha uma opção: ", 0, 5)

        if opcao == 1:
            registrar_pedido(pedidos, cardapio, "Comer Aqui")
        elif opcao == 2:
            registrar_pedido(pedidos, cardapio, "Retirada")
        elif opcao == 3:
            registrar_pedido(pedidos, cardapio, "Entrega")
        elif opcao == 4:
            reimprimir_ultima_comanda(pedidos)
        elif opcao == 5:
            if verificar_senha_admin():
                _menu_administrativo(cardapio, pedidos)
            else:
                pausar()
        elif opcao == 0:
            limpar_linha()
            print(estilizar("Encerrando o sistema Casa Sertaneja. Até logo!", VERDE, NEGRITO))
            limpar_linha()
            break


if __name__ == "__main__":
    main()
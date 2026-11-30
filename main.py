from auth import ler_opcao_numerica, limpar_linha, pausar, verificar_senha_admin
from cardapio import criar_cardapio_inicial, gerenciar_cardapio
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
        print("ÁREA ADMINISTRATIVA — CASA SERTANEJA")
        limpar_linha()
        print("1 - Gerenciar cardápio do dia (CRUD)")
        print("2 - Gerenciar pedidos / comandas (CRUD)")
        print("3 - Ver resumo do dia")
        print("0 - Voltar ao menu principal")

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
        print("     RESTAURANTE CASA SERTANEJA — TERMINAL")
        limpar_linha()
        print("1 - Novo pedido: Comer Aqui")
        print("2 - Novo pedido: Retirada")
        print("3 - Novo pedido: Entrega")
        print("4 - Reimprimir última comanda")
        print("5 - Área administrativa (senha)")
        print("0 - Sair do sistema")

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
            print("Encerrando o sistema Casa Sertaneja. Até logo!")
            limpar_linha()
            break


if __name__ == "__main__":
    main()
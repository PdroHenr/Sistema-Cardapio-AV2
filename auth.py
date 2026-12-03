from cores import AMARELO, CIANO, DIM, NEGRITO, VERDE, VERMELHO, estilizar

SENHA_ADMIN = "12345"


def limpar_linha():
    print(estilizar("=" * 45, AMARELO))


def pausar():
    input(estilizar("\nPressione ENTER para continuar...", DIM))


def ler_opcao_numerica(mensagem, minimo, maximo):
    """Lê um número inteiro dentro de um intervalo válido sem quebrar o terminal."""
    while True:
        valor = input(estilizar(mensagem, CIANO)).strip()
        if valor.isdigit():
            numero = int(valor)
            if minimo <= numero <= maximo:
                return numero
        print(
            estilizar(
                f"Opção inválida! Digite um número entre {minimo} e {maximo}.",
                VERMELHO,
            )
        )


def ler_texto_obrigatorio(mensagem):
    """Garante que o usuário não deixe campos obrigatórios em branco."""
    while True:
        texto = input(estilizar(mensagem, CIANO)).strip()
        if texto:
            return texto
        print(
            estilizar(
                "Este campo é obrigatório. Por favor, preencha.",
                VERMELHO,
            )
        )


def verificar_senha_admin():
    """Solicita e valida a senha administrativa (12345) com até 3 tentativas."""
    limpar_linha()
    print(estilizar("ÁREA RESTRITA — ACESSO ADMINISTRATIVO", AMARELO, NEGRITO))
    limpar_linha()

    for tentativa in range(1, 4):
        senha = input(estilizar("Digite a senha de administrador: ", CIANO)).strip()
        if senha == SENHA_ADMIN:
            print(estilizar("Acesso liberado!", VERDE, NEGRITO))
            return True
        restantes = 3 - tentativa
        if restantes > 0:
            print(
                estilizar(
                    f"Senha incorreta! Você ainda tem {restantes} tentativa(s).",
                    VERMELHO,
                )
            )

    print(
        estilizar(
            "Número máximo de tentativas excedido. Retornando ao menu principal...",
            VERMELHO,
        )
    )
    return False
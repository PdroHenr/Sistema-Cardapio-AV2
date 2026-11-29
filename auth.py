SENHA_ADMIN = "12345"


def limpar_linha():
    print("=" * 45)


def pausar():
    input("\nPressione ENTER para continuar...")


def ler_opcao_numerica(mensagem, minimo, maximo):
    """Lê um número inteiro dentro de um intervalo válido sem quebrar o terminal."""
    while True:
        valor = input(mensagem).strip()
        if valor.isdigit():
            numero = int(valor)
            if minimo <= numero <= maximo:
                return numero
        print(f"Opção inválida! Digite um número entre {minimo} e {maximo}.")


def ler_texto_obrigatorio(mensagem):
    """Garante que o usuário não deixe campos obrigatórios em branco."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo é obrigatório. Por favor, preencha.")


def verificar_senha_admin():
    """Solicita e valida a senha administrativa (12345) com até 3 tentativas."""
    limpar_linha()
    print("ÁREA RESTRITA — ACESSO ADMINISTRATIVO")
    limpar_linha()

    for tentativa in range(1, 4):
        senha = input("Digite a senha de administrador: ").strip()
        if senha == SENHA_ADMIN:
            print("Acesso liberado!")
            return True
        restantes = 3 - tentativa
        if restantes > 0:
            print(f"Senha incorreta! Você ainda tem {restantes} tentativa(s).")

    print("Número máximo de tentativas excedido. Retornando ao menu principal...")
    return False
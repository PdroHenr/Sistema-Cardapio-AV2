import os
import sys

RESET = "\033[0m"
NEGRITO = "\033[1m"
DIM = "\033[2m"

VERMELHO = "\033[91m"
VERDE = "\033[92m"
AMARELO = "\033[93m"
AZUL = "\033[94m"
CIANO = "\033[96m"
BRANCO = "\033[97m"


def _habilitar_ansi_windows():
    """Ativa sequências de escape ANSI no terminal do Windows quando suportado."""
    if os.name != "nt":
        return
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
        mode = ctypes.c_ulong()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            # ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
            kernel32.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:
        pass


_habilitar_ansi_windows()


def estilizar(texto, *estilos):
    """Aplica códigos ANSI a um texto mantendo a saída limpa se stdout não for TTY."""
    if not estilos:
        return texto
    if not sys.stdout.isatty():
        return texto
    prefixo = "".join(estilos)
    return f"{prefixo}{texto}{RESET}"
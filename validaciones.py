import re

PATRON_PLACA = re.compile(r"^[A-Z]{3}[0-9]{2}[A-Z]$")

MENSAJE_PLACA = "La placa debe tener 3 letras, 2 números y 1 letra, por ejemplo ABC12D."


def normalizar_placa(texto):
    return texto.strip().upper()


def placa_valida(texto):
    return bool(PATRON_PLACA.match(normalizar_placa(texto)))


def texto_no_vacio(texto):
    return bool(texto and texto.strip())


def solo_numeros(texto):
    texto = texto.strip()
    return texto.isdigit()


def cedula_valida(texto):
    texto = texto.strip()
    return solo_numeros(texto) and 5 <= len(texto) <= 10


def celular_valido(texto):
    texto = texto.strip()
    return solo_numeros(texto) and len(texto) == 10 and texto.startswith("3")


def kilometraje_valido(texto):
    return solo_numeros(texto)

from Modules.validaciones import (
    MENSAJE_PLACA,
    celular_valido,
    cedula_valida,
    kilometraje_valido,
    normalizar_placa,
    placa_valida,
    texto_no_vacio,
)


def buscar_cliente(datos, cedula):
    cedula = cedula.strip()
    for cliente in datos["clientes"]:
        if cliente["cedula"] == cedula:
            return cliente
    return None


def buscar_moto(datos, placa):
    placa = normalizar_placa(placa)
    for moto in datos["motos"]:
        if moto["placa"] == placa:
            return moto
    return None


def registrar_cliente(datos, nombre, cedula, celular):
    if not texto_no_vacio(nombre):
        return False, "El nombre no puede estar vacío."
    if not texto_no_vacio(cedula):
        return False, "La cédula no puede estar vacía."
    if not texto_no_vacio(celular):
        return False, "El celular no puede estar vacío."
    if not cedula_valida(cedula):
        return False, "La cédula solo puede tener números (entre 5 y 10 dígitos)."
    if not celular_valido(celular):
        return False, "El celular debe tener 10 números y empezar por 3, por ejemplo 3001234567."
    if buscar_cliente(datos, cedula):
        return False, "Ya existe un cliente con esa cédula."

    datos["clientes"].append({
        "cedula": cedula.strip(),
        "nombre": " ".join(nombre.split()),
        "celular": celular.strip(),
    })
    return True, "Cliente registrado correctamente."


def registrar_moto(datos, cedula_cliente, placa, marca, modelo, kilometraje):
    if not buscar_cliente(datos, cedula_cliente):
        return False, "No existe un cliente con esa cédula. Regístrelo primero (opción 1)."
    if not placa_valida(placa):
        return False, MENSAJE_PLACA
    placa = normalizar_placa(placa)
    if buscar_moto(datos, placa):
        return False, "Esa placa ya está registrada."
    if not texto_no_vacio(marca):
        return False, "La marca no puede estar vacía."
    if not texto_no_vacio(modelo):
        return False, "El modelo no puede estar vacío."
    if not kilometraje_valido(kilometraje):
        return False, "El kilometraje debe ser un número entero mayor o igual a 0."

    datos["motos"].append({
        "placa": placa,
        "marca": marca.strip(),
        "modelo": modelo.strip(),
        "kilometraje": int(kilometraje.strip()),
        "cedula_cliente": cedula_cliente.strip(),
    })
    return True, f"Moto {placa} registrada correctamente."

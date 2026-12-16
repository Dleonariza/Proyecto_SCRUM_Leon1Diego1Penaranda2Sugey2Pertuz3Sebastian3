from datetime import datetime

from Modules.registros import buscar_cliente, buscar_moto
from Modules.validaciones import MENSAJE_PLACA, normalizar_placa, placa_valida, texto_no_vacio

ESTADOS = ["Recibida", "Diagnóstico", "Reparación", "Lista", "Entregada"]


def _ahora():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def buscar_mecanico(datos, mecanico_id):
    for mecanico in datos["mecanicos"]:
        if mecanico["id"] == mecanico_id:
            return mecanico
    return None


def orden_abierta(datos, placa):
    placa = normalizar_placa(placa)
    for orden in reversed(datos["ordenes"]):
        if orden["placa"] == placa and orden["estado"] != "Entregada":
            return orden
    return None


def abrir_orden(datos, placa, falla, mecanico_id):
    if not placa_valida(placa):
        return False, MENSAJE_PLACA
    placa = normalizar_placa(placa)
    if not buscar_moto(datos, placa):
        return False, "No hay una moto con esa placa. Regístrela primero (opción 2)."
    if orden_abierta(datos, placa):
        return False, "Esta moto ya tiene una orden abierta en el taller."
    if not texto_no_vacio(falla):
        return False, "La descripción de la falla no puede estar vacía."
    mecanico = buscar_mecanico(datos, mecanico_id)
    if not mecanico:
        return False, "Elija uno de los mecánicos de la lista."

    fecha_hora = _ahora()
    nuevo_id = max((o["id"] for o in datos["ordenes"]), default=0) + 1
    datos["ordenes"].append({
        "id": nuevo_id,
        "placa": placa,
        "falla": falla.strip(),
        "mecanico_id": mecanico["id"],
        "estado": ESTADOS[0],
        "fecha_ingreso": fecha_hora[:10],
        "historial_estados": [{"estado": ESTADOS[0], "fecha_hora": fecha_hora}],
    })
    return True, f"Orden #{nuevo_id} abierta para la moto {placa}, asignada a {mecanico['nombre']}."


def consultar_estado(datos, placa):
    if not placa_valida(placa):
        return False, MENSAJE_PLACA, None
    placa = normalizar_placa(placa)
    moto = buscar_moto(datos, placa)
    if not moto:
        return False, "No se encontró ninguna moto con esa placa.", None
    orden = orden_abierta(datos, placa)
    if not orden:
        return False, "Esta moto no tiene una orden en el taller.", None

    cliente = buscar_cliente(datos, moto["cedula_cliente"])
    mecanico = buscar_mecanico(datos, orden["mecanico_id"])
    info = {
        "placa": placa,
        "cliente": cliente["nombre"] if cliente else "(cliente no encontrado)",
        "estado": orden["estado"],
        "mecanico": mecanico["nombre"] if mecanico else "(sin mecánico)",
        "fecha_ingreso": orden["fecha_ingreso"],
        "falla": orden["falla"],
    }
    return True, "Orden encontrada.", info


def siguiente_estado(estado_actual):
    indice = ESTADOS.index(estado_actual)
    if indice + 1 < len(ESTADOS):
        return ESTADOS[indice + 1]
    return None


def cambiar_estado(datos, placa, nuevo_estado):
    if not placa_valida(placa):
        return False, MENSAJE_PLACA
    placa = normalizar_placa(placa)
    if not buscar_moto(datos, placa):
        return False, "No se encontró ninguna moto con esa placa."
    orden = orden_abierta(datos, placa)
    if not orden:
        return False, "Esta moto no tiene una orden en el taller."
    if nuevo_estado not in ESTADOS:
        return False, "Ese estado no existe. Los estados son: " + ", ".join(ESTADOS) + "."

    actual = orden["estado"]
    esperado = siguiente_estado(actual)
    if nuevo_estado != esperado:
        return False, (f"No se puede pasar de {actual} a {nuevo_estado}. "
                       f"El siguiente estado es {esperado}.")

    orden["estado"] = nuevo_estado
    orden["historial_estados"].append({"estado": nuevo_estado, "fecha_hora": _ahora()})
    return True, f"La moto {placa} ahora está en {nuevo_estado}."

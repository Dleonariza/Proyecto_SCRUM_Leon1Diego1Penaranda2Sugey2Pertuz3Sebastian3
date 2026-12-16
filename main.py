import sys

from Modules import almacenamiento
from Modules import ordenes
from Modules import registros
from Modules import validaciones


def pedir(texto):
    try:
        return input(texto)
    except (KeyboardInterrupt, EOFError):
        print("\nHasta luego.")
        sys.exit(0)


def guardar_y_avisar(datos, exito, mensaje):
    if exito:
        try:
            almacenamiento.guardar(datos)
        except OSError:
            print("✘ No se pudo guardar en datos.json. Revise que el archivo no esté abierto en otro programa.")
            return
        print("✔ " + mensaje)
    else:
        print("✘ " + mensaje)


def opcion_registrar_cliente(datos):
    print("\n--- Registrar cliente ---")
    nombre = pedir("Nombre completo: ")
    cedula = pedir("Cédula: ")
    celular = pedir("Celular: ")
    exito, mensaje = registros.registrar_cliente(datos, nombre, cedula, celular)
    guardar_y_avisar(datos, exito, mensaje)


def opcion_registrar_moto(datos):
    print("\n--- Registrar moto ---")
    cedula = pedir("Cédula del dueño: ")
    if not registros.buscar_cliente(datos, cedula):
        print("✘ No existe un cliente con esa cédula.")
        if pedir("¿Desea registrarlo ahora? (s/n): ").strip().lower() == "s":
            opcion_registrar_cliente(datos)
        if not registros.buscar_cliente(datos, cedula):
            return
    placa = pedir("Placa (ej. ABC12D): ")
    marca = pedir("Marca: ")
    modelo = pedir("Modelo: ")
    kilometraje = pedir("Kilometraje: ")
    exito, mensaje = registros.registrar_moto(datos, cedula, placa, marca, modelo, kilometraje)
    guardar_y_avisar(datos, exito, mensaje)


def elegir_mecanico(datos):
    print("Mecánicos disponibles:")
    for mecanico in datos["mecanicos"]:
        print(f"  {mecanico['id']}. {mecanico['nombre']}")
    while True:
        texto = pedir("Número del mecánico: ").strip()
        if texto.isdigit() and ordenes.buscar_mecanico(datos, int(texto)):
            return int(texto)
        print("✘ Escriba el número de uno de los mecánicos de la lista.")


def opcion_abrir_orden(datos):
    print("\n--- Abrir orden de servicio ---")
    placa = pedir("Placa: ")
    if not validaciones.placa_valida(placa):
        print("✘ " + validaciones.MENSAJE_PLACA)
        return
    if not registros.buscar_moto(datos, placa):
        print("✘ No hay una moto con esa placa. Regístrela primero (opción 2).")
        return
    if ordenes.orden_abierta(datos, placa):
        print("✘ Esta moto ya tiene una orden abierta en el taller. Consulte su estado (opción 5).")
        return
    falla = pedir("Falla que reporta el cliente: ")
    if not validaciones.texto_no_vacio(falla):
        print("✘ La descripción de la falla no puede estar vacía.")
        return
    mecanico_id = elegir_mecanico(datos)
    exito, mensaje = ordenes.abrir_orden(datos, placa, falla, mecanico_id)
    guardar_y_avisar(datos, exito, mensaje)


def opcion_cambiar_estado(datos):
    print("\n--- Cambiar estado de una orden ---")
    placa = pedir("Placa: ")
    exito, mensaje, info = ordenes.consultar_estado(datos, placa)
    if not exito:
        print("✘ " + mensaje)
        return
    print(f"Estado actual: {info['estado']}")
    print("Estados:")
    for numero, estado in enumerate(ordenes.ESTADOS, start=1):
        print(f"  {numero}. {estado}")
    while True:
        texto = pedir("Número del nuevo estado: ").strip()
        if texto.isdigit() and 1 <= int(texto) <= len(ordenes.ESTADOS):
            break
        print(f"✘ Escriba un número del 1 al {len(ordenes.ESTADOS)}.")
    nuevo = ordenes.ESTADOS[int(texto) - 1]
    exito, mensaje = ordenes.cambiar_estado(datos, placa, nuevo)
    guardar_y_avisar(datos, exito, mensaje)


def opcion_consultar(datos):
    print("\n--- Consultar estado por placa ---")
    placa = pedir("Placa: ")
    exito, mensaje, info = ordenes.consultar_estado(datos, placa)
    if not exito:
        print("✘ " + mensaje)
        return
    print(f"Placa:          {info['placa']}")
    print(f"Cliente:        {info['cliente']}")
    print(f"Estado:         {info['estado']}")
    print(f"Mecánico:       {info['mecanico']}")
    print(f"Fecha ingreso:  {info['fecha_ingreso']}")
    print(f"Falla:          {info['falla']}")


OPCIONES = {
    "1": ("Registrar cliente", opcion_registrar_cliente),
    "2": ("Registrar moto", opcion_registrar_moto),
    "3": ("Abrir orden de servicio", opcion_abrir_orden),
    "4": ("Cambiar estado de una orden", opcion_cambiar_estado),
    "5": ("Consultar estado por placa", opcion_consultar),
}


def main():
    try:
        datos = almacenamiento.cargar()
    except almacenamiento.ErrorDatos as error:
        print("✘ " + str(error))
        sys.exit(1)

    while True:
        print("\n=== MotoRápido ===")
        for clave, (texto, _) in OPCIONES.items():
            print(f"{clave}. {texto}")
        print("0. Salir")
        eleccion = pedir("Elija una opción: ").strip()
        if eleccion == "0":
            print("Hasta luego. La información quedó guardada.")
            break
        if eleccion in OPCIONES:
            OPCIONES[eleccion][1](datos)
        else:
            print("✘ Opción no válida. Escriba un número del 0 al 5.")


if __name__ == "__main__":
    main()

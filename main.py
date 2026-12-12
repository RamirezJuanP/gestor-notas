estudiantes = []


def menu():
    print("\n===== GESTOR DE NOTAS =====")
    print("1. Registrar ingreso")
    print("2. Registrar nota")
    print("3. Ver promedio")
    print("4. Salir")


def buscar_estudiante(nombre):
    for estudiante in estudiantes:
        if estudiante["nombre"].lower() == nombre.lower():
            return estudiante
    return None


def registrar_ingreso():
    nombre = input("Nombre del estudiante: ").strip()

    if nombre == "":
        print("El nombre no puede estar vacío.")
        return
    if buscar_estudiante(nombre) is not None:
        print("Ese estudiante ya está registrado.")
        return

    estudiantes.append({"nombre": nombre, "notas": []})
    print(f"Estudiante {nombre} registrado correctamente.")


while True:
    menu()
    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":
            print("\nRegistrar ingreso\n")
            registrar_ingreso()
        case "4":
            print("\nSaliendo del programa...")
            break
        case _:
            print("\nOpción no válida, intente nuevamente.\n")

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


def registrar_nota():
    nombre = input("Nombre del estudiante: ").strip()
    estudiante = buscar_estudiante(nombre)

    if estudiante is None:
        print("El estudiante no está registrado.")
        return

    try:
        nota = float(input("Nota (0 a 5): "))
    except ValueError:
        print("Debe ingresar un número válido.")
        return

    if nota < 0 or nota > 5:
        print("La nota debe estar entre 0 y 5.")
        return

    estudiante["notas"].append(nota)
    print("Nota registrada correctamente.")


def ver_promedio():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
        return

    for estudiante in estudiantes:
        notas = estudiante["notas"]
        print(f"Estudiante: {estudiante['nombre']}")
        print(f"Notas: {notas}")

        if len(notas) == 0:
            print("Promedio: sin notas")
        else:
            promedio = sum(notas) / len(notas)
            if promedio >= 3:
                estado = "Aprueba"
            else:
                estado = "No aprueba"
            print(f"Promedio: {promedio:.2f} - {estado}")

        print("----------------------------")


while True:
    menu()
    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":
            print("\nRegistrar ingreso\n")
            registrar_ingreso()
        case "2":
            print("\nRegistrar nota\n")
            registrar_nota()
        case "3":
            print("\nVer promedio\n")
            ver_promedio()
        case "4":
            print("\nSaliendo del programa...")
            break
        case _:
            print("\nOpción no válida, intente nuevamente.\n")

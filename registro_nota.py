# Códigos de color ANSI
MORADO = "\033[95m"
CYAN = "\033[96m"
VERDE = "\033[92m"
AMARILLO = "\033[93m"
ROJO = "\033[91m"
RESET = "\033[0m"

# Registro de estudiantes
registro = {}

def agregar_estudiante():
    nombre = input("Nombre del estudiante: ")
    if nombre in registro:
        print(ROJO + "El estudiante ya existe en el registro." + RESET)
    else:
        registro[nombre] = []
        print(VERDE + f"Estudiante {nombre} agregado correctamente." + RESET)

def agregar_nota():
    nombre = input("Nombre del estudiante: ")
    if nombre not in registro:
        print(ROJO + "El estudiante no está registrado." + RESET)
        return
    
    if len(registro[nombre]) >= 5:
        print(ROJO + "Este estudiante ya tiene 5 notas registradas." + RESET)
        return

    try:
        nota = float(input("Ingrese la nota: "))
        registro[nombre].append(nota)
        print(VERDE + f"Nota {nota} agregada a {nombre}." + RESET)
    except ValueError:
        print(ROJO + "Debe ingresar un número válido." + RESET)

def mostrar_registro():
    if not registro:
        print(ROJO + "No hay estudiantes registrados." + RESET)
        return
    
    for estudiante, notas in registro.items():
        print(f"{estudiante}: {notas}")

def mostrar_promedio():
    nombre = input("Nombre del estudiante: ")
    if nombre not in registro:
        print(ROJO + "El estudiante no está registrado." + RESET)
        return
    
    notas = registro[nombre]
    if not notas:
        print(AMARILLO + f"{nombre} no tiene notas registradas." + RESET)
        return
    
    promedio = sum(notas) / len(notas)
    print(f"Promedio de {nombre}: {promedio}")

# -------- MENÚ PRINCIPAL --------

while True:
    print(MORADO + "\n--- MENÚ ---" + RESET)
    print(MORADO + "1. Agregar estudiante" + RESET)
    print(MORADO + "2. Agregar nota a estudiante" + RESET)1
    print(MORADO + "3. Mostrar registro completo" + RESET)
    print(MORADO + "4. Mostrar promedio de un estudiante" + RESET)
    print(MORADO + "5. Salir" + RESET)
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        agregar_estudiante()
    elif opcion == "2":
        agregar_nota()
    elif opcion == "3":
        mostrar_registro()
    elif opcion == "4":
        mostrar_promedio()
    elif opcion == "5":
        print(AMARILLO + "Saliendo del programa..." + RESET)
        break
    else:
        print(ROJO + "Opción no válida. Intente nuevamente." + RESET)

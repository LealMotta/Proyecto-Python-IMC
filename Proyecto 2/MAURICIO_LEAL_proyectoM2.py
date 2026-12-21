# SECCIÓN 1: VALIDACIÓN DE LONGITUD DE PALABRA
def validar_palabra():
    historial = []

    while True:
        palabra = input("Ingresa una palabra (4 a 8 letras): ").strip()
        historial.append(palabra)
        longitud = len(palabra)

        if 4 <= longitud <= 8:
            print("Palabra correcta.")
            break
        if longitud < 4:
            print(f"Hacen falta letras ({longitud}/4 mínimo).")
        else:
            print(f"Sobran letras ({longitud}/8 máximo).")

    print(f"Intentos registrados: {historial}")


# SECCIÓN 2: CUADRANTES EN EL PLANO CARTESIANO
def solicitar_coordenada(eje):
    while True:
        try:
            valor = float(input(f"Coordenada {eje} (distinta de 0): "))
            if valor == 0:
                print(f"Error: {eje} no puede ser 0.")
            else:
                return valor
        except ValueError:
            print("Error: Ingresa un número válido.")


def determinar_cuadrante():
    cuadrantes = ("Cuadrante I", "Cuadrante II", "Cuadrante III", "Cuadrante IV")
    x = solicitar_coordenada("X")
    y = solicitar_coordenada("Y")

    if x > 0 and y > 0:
        cuadrante = cuadrantes[0]
    elif x < 0 and y > 0:
        cuadrante = cuadrantes[1]
    elif x < 0 and y < 0:
        cuadrante = cuadrantes[2]
    else:
        cuadrante = cuadrantes[3]

    print(f"El punto ({x}, {y}) está en el {cuadrante}.")


# SECCIÓN 3: MENÚ PRINCIPAL
def mostrar_menu():
    while True:
        print("\n1. Validar palabra | 2. Calcular cuadrante | 3. Ambos | 4. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            validar_palabra()
        elif opcion == "2":
            determinar_cuadrante()
        elif opcion == "3":
            validar_palabra()
            determinar_cuadrante()
        elif opcion == "4":
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    mostrar_menu()
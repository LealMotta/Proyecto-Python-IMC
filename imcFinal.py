def pedir_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor.title()
        print("Error: Este campo no puede quedar vacío. Inténtalo de nuevo.")


def pedir_numero(mensaje, tipo_dato=float):
    while True:
        entrada = input(mensaje).strip()
        if not entrada:
            print("Error: Este campo no puede quedar vacío. Inténtalo de nuevo.")
            continue
        try:
            numero = tipo_dato(entrada)
            if numero <= 0:
                print("Error: El valor debe ser mayor a cero.")
                continue
            return numero
        except ValueError:
            print("Error: Debes ingresar un valor numérico válido (no letras).")

nombre_formateado = pedir_texto("Nombre(s): ")
apellido_formateado = pedir_texto("Apellido(s): ")
edad = pedir_numero("Edad: ", int)
peso = pedir_numero("Peso (kg): ", float)
estatura = pedir_numero("Estatura (m): ", float)

imc = peso / (estatura ** 2)

print("\n--- Resultados ---")
print(f"Nombre completo : {nombre_formateado} {apellido_formateado}")
print(f"Edad            : {edad} años")
print(f"Peso            : {peso:.2f} kg")
print(f"Estatura        : {estatura:.2f} m")
print(f"IMC calculado   : {imc:.2f}")
